#ifndef ESPHOME_RAT_TRAP_DETECTION_LOGIC_H
#define ESPHOME_RAT_TRAP_DETECTION_LOGIC_H

#include <cmath>

// Rodent detection rule. Pure functions, so they can be unit tested on the host
// (tests/firmware/test_detection_logic.cpp).

namespace rat_trap {

// True when the distance is strictly between the near and far bounds. NaN (no
// target, or a dead sensor) is never in range.
inline bool distance_in_range(float distance_mm, float near_mm, float far_mm) {
  return distance_mm > near_mm && distance_mm < far_mm;
}

// Magnitude of the acceleration vector in m/s^2, from axes in g.
inline float accel_magnitude(float ax, float ay, float az) {
  return 9.80665f * std::sqrt(ax * ax + ay * ay + az * az);
}

// Distance, body heat and vibration must all agree at the same moment.
inline bool is_rodent_detected(float distance_mm, float near_mm, float far_mm,
                               bool ir_present, float ax, float ay, float az,
                               float vibration_threshold) {
  return distance_in_range(distance_mm, near_mm, far_mm) && ir_present &&
         accel_magnitude(ax, ay, az) > vibration_threshold;
}

}  // namespace rat_trap

#endif  // ESPHOME_RAT_TRAP_DETECTION_LOGIC_H
