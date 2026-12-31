"""The body heat driver must start the sensor again after it lost power."""

import shutil
import subprocess
from pathlib import Path

import pytest

DRIVER = Path(__file__).resolve().parent.parent / "esphome/components/sths34pf80"

# The few ESPHome parts the driver uses, on a fake sensor that is off until it is started
STUB = r"""
#pragma once
#include <cstdint>
#include <cstdio>
#define ESP_LOGE(...)
#define ESP_LOGW(...)
#define ESP_LOGCONFIG(...)
#define LOG_I2C_DEVICE(x)
#define LOG_UPDATE_INTERVAL(x)
static uint8_t reg[256];
static bool plugged;
static int resets;
namespace esphome {
namespace setup_priority { static const float DATA = 1; }
struct PollingComponent {
  bool failed = false, warning = false;
  virtual void setup() {}
  virtual void update() {}
  virtual void dump_config() {}
  virtual float get_setup_priority() const { return 0; }
  void mark_failed() { failed = true; }
  bool is_failed() { return failed; }
  void status_set_warning() { warning = true; }
  void status_clear_warning() { warning = false; }
};
namespace binary_sensor {
struct BinarySensor { bool state = false; void publish_state(bool s) { state = s; } };
}
namespace i2c {
struct I2CDevice {
  bool read_byte(uint8_t r, uint8_t *v) {
    *v = r == 0x25 ? (reg[0x20] & 0x0F ? 0x04 : 0) : reg[r];  // always a warm body
    return plugged;
  }
  bool write_byte(uint8_t r, uint8_t v) {
    if (!plugged) return false;
    reg[r] = v;
    // Only counts while powered down, with access and write enabled
    if (r == 0x09 && v == 1 && reg[0x08] == 0x2A && reg[0x11] == 0x40 && reg[0x21] == 0x10 && !reg[0x20]) resets++;
    return true;
  }
};
}
}
"""

MAIN = r"""
#include "sths34pf80_component.h"
static void power_on() {
  for (auto &r : reg) r = 0;
  reg[0x0F] = 0xD3;
  plugged = true;
}
int main() {
  esphome::sths34pf80::STHS34PF80Component s;
  auto show = [&] { s.update(); printf("%d%d ", s.state, s.warning); };
  power_on(); s.setup(); show();
  plugged = false; show();
  power_on(); show();
  printf("resets=%d failed=%d", resets, s.failed);
}
"""


@pytest.mark.skipif(not shutil.which("g++"), reason="needs g++")
def test_sensor_is_started_again_after_a_loss_of_power(tmp_path: Path) -> None:
    for name in ("core/component.h", "core/log.h"):
        (tmp_path / "esphome" / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / "esphome" / name).write_text(STUB)
    for name in ("binary_sensor", "i2c"):
        header = tmp_path / f"esphome/components/{name}/{name}.h"
        header.parent.mkdir(parents=True)
        header.write_text("")
    (tmp_path / "main.cpp").write_text(MAIN)
    program = tmp_path / "main"
    subprocess.run(
        ["g++", f"-I{tmp_path}", f"-I{DRIVER}", str(tmp_path / "main.cpp"), "-o", str(program)],
        check=True,
    )
    # heat and warning: running, unplugged, plugged in again
    out = subprocess.run([program], check=True, capture_output=True, text=True).stdout
    assert out == "10 01 10 resets=2 failed=0"
