// Host-side unit tests for the detection rule (no ESPHome needed).
//
//   g++ -std=c++17 -Wall -Wextra -Werror -I esphome/packages tests/firmware/test_detection_logic.cpp -o /tmp/test_det && /tmp/test_det

#include <cmath>
#include <iostream>

#include "detection_logic.h"

using namespace rat_trap;

static int failures = 0;
#define CHECK(cond)                                                     \
  do {                                                                  \
    if (!(cond)) {                                                      \
      std::cerr << "FAIL: " << #cond << " (line " << __LINE__ << ")\n"; \
      ++failures;                                                       \
    }                                                                   \
  } while (0)

int main() {
  // Window bounds are exclusive.
  CHECK(distance_in_range(50, 10, 80));
  CHECK(!distance_in_range(10, 10, 80));
  CHECK(!distance_in_range(80, 10, 80));
  CHECK(!distance_in_range(NAN, 10, 80));

  CHECK(std::fabs(accel_magnitude(3, 4, 0) - 49.03325f) < 1e-3);
  CHECK(std::fabs(accel_magnitude(0, 0, 1) - 9.80665f) < 1e-3);

  // All three signals agree.
  CHECK(is_rodent_detected(50, 10, 80, true, 0, 0, 1.5, 12));

  // Any one missing signal blocks the trap.
  CHECK(!is_rodent_detected(100, 10, 80, true, 0, 0, 1.5, 12));
  CHECK(!is_rodent_detected(50, 10, 80, false, 0, 0, 1.5, 12));
  CHECK(!is_rodent_detected(50, 10, 80, true, 0, 0, 1, 12));  // gravity alone

  // A dead sensor reads NaN and blocks the trap too.
  CHECK(!is_rodent_detected(NAN, 10, 80, true, 0, 0, 1.5, 12));
  CHECK(!is_rodent_detected(50, 10, 80, true, NAN, NAN, NAN, 12));

  if (failures == 0) {
    std::cout << "All detection_logic tests passed.\n";
    return 0;
  }
  std::cerr << failures << " test(s) failed.\n";
  return 1;
}
