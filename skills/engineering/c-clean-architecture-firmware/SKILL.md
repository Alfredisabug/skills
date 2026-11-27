---
name: c-clean-architecture-firmware
description: 當使用者要求設計、撰寫、重構或審查 C 語言韌體 (MCU 裸機或 RTOS) 的分層架構、將業務邏輯與 HAL/RTOS 解耦、設計 VTABLE / port 介面，或讓韌體邏輯可在 PC 上單元測試時使用。
---

# Core Architecture & Clean Code Principles

Write MCU firmware (bare-metal or RTOS) so the Domain Layer compiles and unit-tests on a host PC while keeping **zero heap usage, minimal RAM, and lean execution paths**.

# Execution Steps
1. **Read current state**: Locate where logic and hardware are mixed — grep for HAL/RTOS includes and calls (`HAL_`, `x*`/`v*` RTOS APIs, register access) in logic files.
2. **Define ports**: For each external dependency, pick an injection mechanism from §2. When the trade-off is unclear (e.g., VTABLE vs. link seam), list the options and ask the user — do not decide silently.
3. **Extract Domain**: Write the header first (ports, public API, `/* Context: */` per API), then move the logic in, applying §3–§4.
4. **Write Adapters & Composition Root**: Adapters implement ports with HAL/RTOS; the Composition Root statically allocates and wires everything and checks every `Init`.
5. **Verify**: Run all steps in the **Verification** section below.

## 1. Pure Domain Layer (Hardware & RTOS Isolation)
- Domain code (logic, state machines, algorithms) **MUST NOT** include vendor HAL (`stm32g4xx_hal.h`) or RTOS (`FreeRTOS.h`) headers.
- Depend only on standard C headers (`<stdint.h>`, `<stdbool.h>`, `<stddef.h>`, `<assert.h>`).
- **Zero Dynamic Allocation**: Never call `malloc`/`free` in Domain code; the caller/Composition Root statically allocates all structs.

## 2. Dependency Inversion — Pick the Cheapest Seam
| Situation | Mechanism | Call cost |
|---|---|---|
| Multiple instances, or implementation chosen at runtime | `static const` VTABLE + `void* ctx` | Indirect call |
| Single instance, swapped only for tests | **Link-time seam**: Domain header declares `Port_Xxx()`; target links the adapter, tests link a fake | Direct call (LTO-inlinable) |
| Hot path (high-rate ISR, control loop ≥ ~10 kHz) | `static inline` from a port header selected by include path, or link seam. **No function pointers** | Zero |

VTABLE rules:
- **Save RAM**: Store a pointer to a `static const` VTABLE (`const IMotorGpio*`) in the domain struct so the table lives in Flash/RODATA, not copied per instance.
- **Interface Segregation (ISP)**: Split unrelated responsibilities (e.g., `IMotorGpio` for I/O vs. a time port for ticks).
- **Parameter order**:
  - VTABLE functions (Domain → Adapter): `void* ctx` is the **first** parameter — it is the adapter's `self`, matching `Module_Fn(self, ...)`.
  - Event callbacks (Domain → upper layer): `void* user_data` is the **last** parameter — it is opaque data supplied at registration.

## 3. Firmware Clean Code Discipline
- **Encapsulation (Static-Friendly)**: Prefix internal struct fields with `priv_` (never mutate directly from outside); expose state via explicit getter/command APIs (`Module_IsRunning()`, `Module_Start()`).
- **Validation Tiers**:
  - `Init`: validate every argument and VTABLE entry, return an `enum` status. **Callers MUST check it**; an object whose `Init` failed must not be used.
  - Other public APIs (hot path): `DOMAIN_ASSERT()` preconditions only — no status return. Default maps to `assert()`; the target overrides it (e.g., to a fault handler) or compiles it out.
  - Internal `static` helpers: no checks.
- **Wrap-Safe Time**: Compare time only as `(uint32_t)(now - start) >= timeout`. Never write `now >= start + timeout`. The time source MUST wrap over the full `uint32_t` range — no tick→ms scaling by division inside the adapter (it breaks modulo-2³² wrap).
- **Small Functions & Shallow Nesting**: Use early returns, keep functions single-purpose (ideally ≤ 2–3 args), and replace magic numbers with `enum` or named constants.
- **Non-Blocking Logic**: Prefer tick-based state machines over blocking `delay_ms()`.

## 4. Concurrency & ISR Boundaries
- **Declare execution context** for every public API in the header: `/* Context: task only */` or `/* Context: ISR-safe */`.
- **Keep ISRs thin**: the ISR only latches data / sets a flag / pushes into an SPSC ring buffer; the state machine runs in task or main-loop context.
- Fields shared between ISR and task are `volatile`. `volatile` is **not** atomicity: read-modify-write or multi-word access needs a critical section.
- Critical sections are a port, never a direct call to `__disable_irq()` / `taskENTER_CRITICAL()` from Domain code. Make them nesting-safe:
  ```c
  uint32_t Port_CriticalEnter(void);          // saves and returns PRIMASK/state
  void     Port_CriticalExit(uint32_t state); // restores saved state
  ```
- ISR-safe APIs must never block or call non-`FromISR` RTOS services through a port.

---

# Verification
Before finishing, run all three (adjust `domain/` to the project's Domain directory):
```sh
# 1. Domain compiles on host with ONLY Domain include paths (no HAL/RTOS on the path)
gcc -std=c11 -Wall -Wextra -Wpedantic -Wconversion -Werror -Idomain -fsyntax-only domain/*.c

# 2. No vendor/RTOS header leaks into Domain (must print nothing)
grep -rnE '#include\s*[<"](stm32|FreeRTOS|task\.h|queue\.h|cmsis|core_cm|driverlib|device\.h)' domain/

# 3. Host unit tests with fake VTABLEs / fake link seams
#    -> follow skills/engineering/c-unity-fff-tdd/SKILL.md
```

---

# Code Examples

## ✅ Correct
Multi-instance GPIO via `const` VTABLE + `ctx`; singleton time source via link seam; validation tiers; wrap-safe timing; declared execution context; checked `Init`.

```c
// --- 1. Domain Layer: port_time.h (link seam, singleton) ---
#ifndef PORT_TIME_H
#define PORT_TIME_H
#include <stdint.h>
uint32_t Port_GetTickMs(void); /* Must wrap over full uint32_t range */
#endif


// --- 2. Domain Layer: motor_controller.h (Pure C) ---
#ifndef MOTOR_CONTROLLER_H
#define MOTOR_CONTROLLER_H
#include <stdbool.h>
#include <stdint.h>

typedef enum {
    MOTOR_OK = 0,
    MOTOR_ERR_INVALID_ARG
} MotorStatus_t;

typedef struct {
    void (*set_pin)(void* ctx, bool active);
} IMotorGpio;

typedef struct {
    const IMotorGpio* priv_gpio;     // Points to Flash/RODATA
    void*             priv_gpio_ctx;
    uint32_t          priv_pulse_ms;
    uint32_t          priv_start_tick;
    bool              priv_is_running;
} MotorController_t;

/* Context: task only */
MotorStatus_t MotorController_Init(MotorController_t* self,
                                   const IMotorGpio* gpio,
                                   void* gpio_ctx,
                                   uint32_t pulse_ms);
/* Context: task only */
void MotorController_Start(MotorController_t* self);
/* Context: task only; call periodically */
void MotorController_Update(MotorController_t* self);
/* Context: task only */
bool MotorController_IsRunning(const MotorController_t* self);
#endif


// --- 3. Domain Layer: motor_controller.c ---
#include "motor_controller.h"
#include "port_time.h"
#include <assert.h>
#include <stddef.h>

#ifndef DOMAIN_ASSERT
#define DOMAIN_ASSERT(expr) assert(expr) // Target may override via -D
#endif

MotorStatus_t MotorController_Init(MotorController_t* self,
                                   const IMotorGpio* gpio,
                                   void* gpio_ctx,
                                   uint32_t pulse_ms) {
    if (!self || !gpio || !gpio->set_pin || pulse_ms == 0U) {
        return MOTOR_ERR_INVALID_ARG;
    }
    self->priv_gpio       = gpio;
    self->priv_gpio_ctx   = gpio_ctx;
    self->priv_pulse_ms   = pulse_ms;
    self->priv_start_tick = 0U;
    self->priv_is_running = false;
    return MOTOR_OK;
}

void MotorController_Start(MotorController_t* self) {
    DOMAIN_ASSERT(self != NULL);
    if (self->priv_is_running) {
        return;
    }
    self->priv_is_running = true;
    self->priv_start_tick = Port_GetTickMs();
    self->priv_gpio->set_pin(self->priv_gpio_ctx, true);
}

void MotorController_Update(MotorController_t* self) {
    DOMAIN_ASSERT(self != NULL);
    if (!self->priv_is_running) {
        return;
    }
    uint32_t elapsed = (uint32_t)(Port_GetTickMs() - self->priv_start_tick); // Wrap-safe
    if (elapsed >= self->priv_pulse_ms) {
        self->priv_gpio->set_pin(self->priv_gpio_ctx, false);
        self->priv_is_running = false;
    }
}

bool MotorController_IsRunning(const MotorController_t* self) {
    DOMAIN_ASSERT(self != NULL);
    return self->priv_is_running;
}


// --- 4. Infrastructure / Adapter Layer ---
#include "stm32g4xx_hal.h"
#include "FreeRTOS.h"
#include "task.h"
#include "motor_controller.h"
#include "port_time.h"

// Return raw ticks: scaling by division would break uint32_t wrap.
_Static_assert(configTICK_RATE_HZ == 1000U, "Port_GetTickMs requires a 1 ms RTOS tick");
_Static_assert(sizeof(TickType_t) == sizeof(uint32_t), "Port_GetTickMs requires 32-bit ticks");

uint32_t Port_GetTickMs(void) {
    return (uint32_t)xTaskGetTickCount();
}

typedef struct {
    GPIO_TypeDef* port;
    uint16_t      pin;
} Stm32GpioCtx_t;

static void hal_set_pin(void* ctx, bool active) {
    const Stm32GpioCtx_t* gpio = (const Stm32GpioCtx_t*)ctx;
    HAL_GPIO_WritePin(gpio->port, gpio->pin, active ? GPIO_PIN_SET : GPIO_PIN_RESET);
}

const IMotorGpio kStm32MotorGpio = { .set_pin = hal_set_pin };


// --- 5. Composition Root (main.c) ---
enum { MOTOR_PULSE_DURATION_MS = 100U };

static Stm32GpioCtx_t    motor_a_ctx = { .port = GPIOA, .pin = GPIO_PIN_5 };
static MotorController_t motor_a;

int main(void) {
    HAL_Init();
    if (MotorController_Init(&motor_a, &kStm32MotorGpio, &motor_a_ctx,
                             MOTOR_PULSE_DURATION_MS) != MOTOR_OK) {
        Error_Handler(); // Never run with a failed Init
    }
    MotorController_Start(&motor_a);
    // RTOS task periodically calls MotorController_Update(&motor_a);
}
```
