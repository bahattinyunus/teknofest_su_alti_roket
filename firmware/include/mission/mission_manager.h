#ifndef MISSION_MANAGER_H
#define MISSION_MANAGER_H

#include <stdint.h>
#include <stdbool.h>

#ifdef __cplusplus
extern "C" {
#endif

/* TEKNOFEST 2026 V1.6 Safety Thresholds */
#define MISSION_POWERON_LOCKOUT_MS       60000U   /* Min 60s before motor activation */
#define MISSION_PINGER_PRE_WARN_MS       10000U   /* Pinger starts >=10s before motion */
#define MISSION_SAFE_SURFACE_DEPTH_M     0.05f    /* Depth < 0.05m for rocket arming */
#define MISSION_SAFE_MIN_PITCH_DEG       30.0f    /* Pitch >= +30 deg for launch */
#define MISSION_SAFE_MAX_ROLL_DEG        25.0f    /* |Roll| <= 25 deg for launch */

typedef enum {
    CMD_NONE = 0,
    CMD_ARM,
    CMD_DISARM,
    CMD_SET_DEPTH,     /* param: target depth in meters (e.g. 1.5) */
    CMD_GO_DISTANCE,   /* param: distance in meters (e.g. 50.0) */
    CMD_TURN_HEADING,  /* param: relative or absolute heading degrees (e.g. 180.0) */
    CMD_PITCH_UP,      /* param: pitch target in degrees (e.g. 45.0) */
    CMD_OPEN_HATCH,
    CMD_FIRE_ROCKET,
    CMD_EMERGENCY_SURFACE
} MissionCommandType_t;

typedef struct {
    MissionCommandType_t type;
    float parameter;
} MissionCommand_t;

typedef struct {
    float depth_m;
    float pitch_deg;
    float roll_deg;
    bool hatch_open;
    bool estop_triggered;
    uint32_t uptime_ms;
} MissionTelemetry_t;

typedef enum {
    MISSION_STATE_STANDBY = 0,
    MISSION_STATE_CALIBRATING_60S,
    MISSION_STATE_PINGER_WARNING_10S,
    MISSION_STATE_ARMED,
    MISSION_STATE_DIVING,
    MISSION_STATE_CRUISE_50M,
    MISSION_STATE_TURN_180,
    MISSION_STATE_RETURN_CRUISE,
    MISSION_STATE_PITCH_SURFACE,
    MISSION_STATE_ROCKET_LAUNCH,
    MISSION_STATE_DISARMED,
    MISSION_STATE_EMERGENCY
} MissionState_t;

/**
 * @brief Initialize the mission manager and event queue.
 */
void Mission_Init(void);

/**
 * @brief Update latest fused sensor telemetry for Safe-to-Arm interlock checks.
 */
void Mission_UpdateTelemetry(const MissionTelemetry_t *telem);

/**
 * @brief Evaluates TEKNOFEST 2026 V1.6 hardware/software Safe-to-Arm interlock.
 * @return true only if surfaced (<0.05m), pitch >= 30 deg, |roll| <= 25 deg,
 *         hatch open, E-stop clear, and >=60s power-on lockout elapsed.
 */
bool Mission_IsSafeToArm(void);

/**
 * @brief Queue an autonomous or Wi-Fi tele-command.
 */
bool Mission_SendCommand(MissionCommandType_t cmd, float param);

/**
 * @brief Get current mission state.
 */
MissionState_t Mission_GetState(void);

/**
 * @brief FreeRTOS task handling autonomous mission execution.
 */
void vMissionExecutionTask(void *pvParameters);

#ifdef __cplusplus
}
#endif

#endif /* MISSION_MANAGER_H */
