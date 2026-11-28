/**
 * @file main.cpp
 * @brief Open-Source Autonomous Underwater Rocket - Reference Flight Controller Main Entry
 * Architecture: STM32F407VG + FreeRTOS + CMSIS-DSP + Zero-Allocation ESKF + X-Rudder Allocator
 * Purpose: Open reference architecture for TEKNOFEST 2026 V1.6 underwater rocket teams
 */

#include "gatekeeper_task.h"
#include "software_watchdog.h"
#include "mission_manager.h"
#include "bno055.h"
#include "ms5837.h"
#include "eskf.hpp"
#include "pid.hpp"
#include "control_allocation.hpp"

#if defined(STM32F407xx) && defined(USE_HAL_DRIVER)
  #include "stm32f4xx_hal.h"
  #include "FreeRTOS.h"
  #include "task.h"
#endif

// Global Navigation & Control Objects (Zero-Allocation Static Storage)
static Navigation::UnderwaterESKF g_eskf;
static Navigation::PID g_depthPid(18.0f, 1.5f, 4.0f, -25.0f, 25.0f, true);     // Depth (m) -> Target Pitch (deg)
static Navigation::PID g_pitchPid(0.055f, 0.008f, 0.018f, -1.0f, 1.0f, true);  // Pitch (deg) -> Virtual Torque
static Navigation::PID g_yawPid(0.040f, 0.004f, 0.014f, -1.0f, 1.0f, true);    // Yaw (deg) -> Virtual Torque
static Navigation::PID g_rollPid(0.045f, 0.002f, 0.012f, -1.0f, 1.0f, true);   // Roll (deg) -> Virtual Torque
static Navigation::ControlAllocator g_allocator(Navigation::FinConfiguration::X_RUDDER, 25.0f, 150.0f);

static MS5837_Device_t g_barometer;
static BNO055_Device_t g_imu;

#if defined(STM32F407xx) && defined(USE_HAL_DRIVER)
static void myOSDelayFunction(uint32_t ms) {
    vTaskDelay(pdMS_TO_TICKS(ms));
}
#endif

extern "C" void vSensorIOTask(void *pvParameters) {
    (void)pvParameters;

#if defined(STM32F407xx) && defined(USE_HAL_DRIVER)
    TickType_t xLastWakeTime = xTaskGetTickCount();
    uint32_t lastTickMs = HAL_GetTick();
    const TickType_t xPeriodTicks = pdMS_TO_TICKS(20); // Deterministic 50 Hz loop

    for (;;) {
        vTaskDelayUntil(&xLastWakeTime, xPeriodTicks);

        // Measure actual dt via hardware tick timer (avoids fixed-dt drift assumptions)
        uint32_t nowMs = HAL_GetTick();
        float dt = static_cast<float>(nowMs - lastTickMs) * 0.001f;
        if (dt <= 0.001f || dt > 0.1f) {
            dt = 0.02f;
        }
        lastTickMs = nowMs;

        // Read sensors with DMA / non-blocking driver calls
        MS5837_Read(&g_barometer);
        BNO055_Update(&g_imu);

        // ESKF predict & update
        float accelZ = g_imu.linearAccel.z;
        float gyroPitch = g_imu.gyro.y;
        g_eskf.predict(accelZ, gyroPitch, dt);
        g_eskf.update(g_barometer.lastDepthMeters, g_imu.euler.pitch);

        // Publish fused telemetry to Mission Manager for 2026 V1.6 Safe-to-Arm Interlock
        MissionTelemetry_t telem;
        telem.depth_m = g_eskf.getEstimatedDepth();
        telem.pitch_deg = g_eskf.getEstimatedPitch();
        telem.roll_deg = g_imu.euler.roll;
        telem.hatch_open = (Mission_GetState() == MISSION_STATE_ROCKET_LAUNCH);
        telem.estop_triggered = (HAL_GPIO_ReadPin(GPIOB, GPIO_PIN_12) == GPIO_PIN_RESET);
        telem.uptime_ms = nowMs;
        Mission_UpdateTelemetry(&telem);

        // Cascaded Attitude Control Loops
        float pitchTargetDeg = g_depthPid.update(telem.depth_m, dt);
        g_pitchPid.setSetpoint(pitchTargetDeg);

        float tauPitch = g_pitchPid.update(telem.pitch_deg, dt);
        float tauYaw   = g_yawPid.update(g_imu.euler.heading, dt);
        float tauRoll  = g_rollPid.update(telem.roll_deg, dt);

        // Fault-tolerant X-Rudder Control Allocation -> Servo PWM
        Navigation::FinAngles angles = g_allocator.allocate(tauPitch, tauYaw, tauRoll, dt);
        Navigation::FinPwmOutputs pwms = g_allocator.toPwm(angles);

        // Queue atomic actuator commands to Gatekeeper
        Gatekeeper_SendCommand(ACTUATOR_FIN_TOP, pwms.pwm1_us);
        Gatekeeper_SendCommand(ACTUATOR_FIN_BOTTOM, pwms.pwm2_us);
        Gatekeeper_SendCommand(ACTUATOR_FIN_LEFT, pwms.pwm3_us);
        Gatekeeper_SendCommand(ACTUATOR_FIN_RIGHT, pwms.pwm4_us);

        // Feed software watchdog
        SoftwareWatchdog_Feed(TASK_ID_SENSOR_IO);
    }
#endif
}

int main(void) {
#if defined(STM32F407xx) && defined(USE_HAL_DRIVER)
    // 1. Initialize HAL and system clocks (168 MHz)
    HAL_Init();

    // 2. Initialize drivers, watchdog, and mission manager
    Gatekeeper_Init();
    SoftwareWatchdog_Init();
    Mission_Init();

    MS5837_Init(&g_barometer, myOSDelayFunction, DENSITY_SEAWATER);
    BNO055_Init(&g_imu, myOSDelayFunction, BNO055_I2C_ADDR_A);

    // 3. Create FreeRTOS Tasks with deterministic priority assignments
    xTaskCreate(vGatekeeperTask, "Gatekeeper", 256, NULL, 5, NULL);
    xTaskCreate(vSensorIOTask, "SensorIO", 512, NULL, 4, NULL);
    xTaskCreate(vMissionExecutionTask, "MissionMgr", 512, NULL, 3, NULL);
    xTaskCreate(vSoftwareWatchdogTask, "Watchdog", 128, NULL, 6, NULL);

    // 4. Start Kernel Scheduler
    vTaskStartScheduler();
#endif

    while (1) {
        // Should never reach here if FreeRTOS starts
    }
}
