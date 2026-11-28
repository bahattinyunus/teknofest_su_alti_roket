/**
 * @file test_firmware_host.cpp
 * @brief Native C++17 Host-Side Unit Tests for STM32F407 Firmware Modules
 * Compiles and executes the REAL production headers & C sources:
 * - firmware/include/navigation/pid.hpp
 * - firmware/include/navigation/control_allocation.hpp
 * - firmware/include/navigation/eskf.hpp
 * - firmware/src/mission/mission_manager.c (2026 V1.6 Safe-to-Arm Interlock)
 */

#include <cassert>
#include <cmath>
#include <iostream>

#include "navigation/pid.hpp"
#include "navigation/control_allocation.hpp"
#include "navigation/eskf.hpp"
#include "mission/mission_manager.h"

static bool approx(float a, float b, float tol = 1e-2f) {
    return std::fabs(a - b) <= tol;
}

static void test_pid_controller() {
    Navigation::PID pid(2.0f, 0.5f, 0.1f, -10.0f, 10.0f, true);
    pid.setSetpoint(5.0f);
    float out1 = pid.update(0.0f, 0.02f);
    assert(out1 > 9.9f && out1 <= 10.0f); // clamped at maxOutput

    pid.reset();
    pid.setSetpoint(1.0f);
    float out2 = pid.update(1.0f, 0.02f);
    assert(approx(out2, 0.0f));
    std::cout << "[PASS] C++ Navigation::PID\n";
}

static void test_control_allocator_and_fault_tolerance() {
    Navigation::ControlAllocator alloc(Navigation::FinConfiguration::X_RUDDER, 25.0f, 1000.0f);

    // Pure pitch-up
    auto angles = alloc.allocate(1.0f, 0.0f, 0.0f, 0.1f);
    assert(angles.fin1_deg > 10.0f);
    assert(angles.fin2_deg > 10.0f);
    assert(angles.fin3_deg < -10.0f);
    assert(angles.fin4_deg < -10.0f);

    // PWM bounds check
    auto pwms = alloc.toPwm(angles);
    assert(pwms.pwm1_us > 1500 && pwms.pwm1_us <= 2000);
    assert(pwms.pwm3_us >= 1000 && pwms.pwm3_us < 1500);

    // Disable fin 0 and verify isolation + 4/3 fault gain compensation
    alloc.setFinHealth(0, false);
    auto faultAngles = alloc.allocate(0.5f, 0.0f, 0.0f, 0.1f);
    assert(approx(faultAngles.fin1_deg, 0.0f));
    assert(faultAngles.fin2_deg > 10.0f);
    std::cout << "[PASS] C++ Navigation::ControlAllocator (X-Rudder + Fault Tolerance)\n";
}

static void test_eskf_zero_allocation() {
    Navigation::UnderwaterESKF eskf;
    for (int i = 0; i < 60; ++i) {
        eskf.predict(0.0f, 0.0f, 0.02f);
        eskf.update(1.50f, 12.0f);
    }
    assert(approx(eskf.getEstimatedDepth(), 1.50f, 0.15f));
    assert(approx(eskf.getEstimatedPitch(), 12.0f, 1.0f));
    std::cout << "[PASS] C++ Navigation::UnderwaterESKF\n";
}

static void test_mission_manager_safe_to_arm_2026_v16() {
    Mission_Init();
    MissionTelemetry_t t{};

    // Case 1: Submerged -> MUST NOT arm
    t.depth_m = 1.20f;
    t.pitch_deg = 38.0f;
    t.roll_deg = 0.0f;
    t.hatch_open = true;
    t.estop_triggered = false;
    t.uptime_ms = 75000U;
    Mission_UpdateTelemetry(&t);
    assert(!Mission_IsSafeToArm());

    // Case 2: Surfaced, pitch >= 30, roll OK, hatch open, >=60s -> MUST arm
    t.depth_m = 0.02f;
    Mission_UpdateTelemetry(&t);
    assert(Mission_IsSafeToArm());

    // Case 3: Before 60s lockout -> MUST NOT arm
    t.uptime_ms = 45000U;
    Mission_UpdateTelemetry(&t);
    assert(!Mission_IsSafeToArm());

    // Case 4: E-stop active -> MUST NOT arm
    t.uptime_ms = 80000U;
    t.estop_triggered = true;
    Mission_UpdateTelemetry(&t);
    assert(!Mission_IsSafeToArm());

    // Case 5: Pitch < 30 deg -> MUST NOT arm
    t.estop_triggered = false;
    t.pitch_deg = 22.0f;
    Mission_UpdateTelemetry(&t);
    assert(!Mission_IsSafeToArm());

    std::cout << "[PASS] C MissionManager 2026 V1.6 Safe-to-Arm Interlock\n";
}

int main() {
    test_pid_controller();
    test_control_allocator_and_fault_tolerance();
    test_eskf_zero_allocation();
    test_mission_manager_safe_to_arm_2026_v16();
    std::cout << "ALL NATIVE C/C++ FIRMWARE HOST TESTS PASSED!\n";
    return 0;
}
