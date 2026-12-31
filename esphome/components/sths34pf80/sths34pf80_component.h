#pragma once

#include "esphome/core/component.h"
#include "esphome/core/log.h"
#include "esphome/components/binary_sensor/binary_sensor.h"
#include "esphome/components/i2c/i2c.h"

namespace esphome {
namespace sths34pf80 {

static const char *const TAG = "sths34pf80";

// STHS34PF80 TMOS IR presence sensor, native I2C driver (no Adafruit library).
// Register map per ST sths34pf80-pid (sths34pf80_reg.h) and AN5867.
static const uint8_t STHS34PF80_FUNC_CFG_ADDR = 0x08;
static const uint8_t STHS34PF80_FUNC_CFG_DATA = 0x09;
static const uint8_t STHS34PF80_WHO_AM_I = 0x0F;
static const uint8_t STHS34PF80_AVG_TRIM = 0x10;
static const uint8_t STHS34PF80_PAGE_RW = 0x11;
static const uint8_t STHS34PF80_CTRL1 = 0x20;
static const uint8_t STHS34PF80_CTRL2 = 0x21;
static const uint8_t STHS34PF80_FUNC_STATUS = 0x25;

static const uint8_t STHS34PF80_ID = 0xD3;  // Expected WHO_AM_I value.

// CTRL1: low nibble = ODR, bit4 = BDU (block data update).
// 0x7 = 15 Hz output data rate; BDU keeps presence output coherent.
static const uint8_t STHS34PF80_CTRL1_RUN = 0x10 | 0x07;

// 32 averages. The default of 128 limits the sensor to 8 Hz (AN5867, section 3.3).
static const uint8_t STHS34PF80_AVG_32 = 0x02;

// FUNC_STATUS bit 2 = pres_flag (presence detected by the embedded algorithm).
static const uint8_t STHS34PF80_FUNC_STATUS_PRES_FLAG = 0x04;

class STHS34PF80Component : public PollingComponent,
                           public binary_sensor::BinarySensor,
                           public i2c::I2CDevice {
 public:
  void setup() override {
    uint8_t who = 0;
    if (!this->read_byte(STHS34PF80_WHO_AM_I, &who) || who != STHS34PF80_ID) {
      ESP_LOGE(TAG, "STHS34PF80 not found (WHO_AM_I=0x%02X, expected 0x%02X)",
               who, STHS34PF80_ID);
      this->mark_failed();
      return;
    }

    if (!this->start_()) {
      ESP_LOGE(TAG, "Failed to configure the sensor");
      this->mark_failed();
    }
  }

  void update() override {
    // After a loss of power the sensor answers again, but is switched off
    uint8_t ctrl1 = 0, status = 0;
    bool ok = this->read_byte(STHS34PF80_CTRL1, &ctrl1);
    if (ok && (ctrl1 & 0x1F) != STHS34PF80_CTRL1_RUN) {
      ESP_LOGW(TAG, "Sensor was reset, starting it again");
      ok = this->start_();
    }
    if (!ok || !this->read_byte(STHS34PF80_FUNC_STATUS, &status)) {
      ESP_LOGW(TAG, "Failed to read the sensor");
      this->status_set_warning();
      this->publish_state(false);  // a dead sensor must not keep reporting heat
      return;
    }
    this->status_clear_warning();
    this->publish_state((status & STHS34PF80_FUNC_STATUS_PRES_FLAG) != 0);
  }

  void dump_config() override {
    ESP_LOGCONFIG(TAG, "STHS34PF80 IR Presence Sensor:");
    LOG_I2C_DEVICE(this);
    if (this->is_failed()) {
      ESP_LOGE(TAG, "  Communication failed");
    }
    LOG_UPDATE_INTERVAL(this);
  }

  float get_setup_priority() const override { return setup_priority::DATA; }

 protected:
  // Order from AN5867, sections 3.3 and 7.4: power down, set up, reset the detection, run
  bool start_() {
    return this->write_byte(STHS34PF80_CTRL2, 0x00) &&  // main registers, if a start was cut short
           this->write_byte(STHS34PF80_CTRL1, 0x00) &&
           this->write_byte(STHS34PF80_AVG_TRIM, STHS34PF80_AVG_32) &&
           this->write_byte(STHS34PF80_CTRL2, 0x10) &&  // FUNC_CFG_ACCESS
           this->write_byte(STHS34PF80_PAGE_RW, 0x40) &&  // FUNC_CFG_WRITE
           this->write_byte(STHS34PF80_FUNC_CFG_ADDR, 0x2A) &&  // RESET_ALGO
           this->write_byte(STHS34PF80_FUNC_CFG_DATA, 0x01) &&
           this->write_byte(STHS34PF80_PAGE_RW, 0x00) &&
           this->write_byte(STHS34PF80_CTRL2, 0x00) &&
           this->write_byte(STHS34PF80_CTRL1, STHS34PF80_CTRL1_RUN);
  }
};

}  // namespace sths34pf80
}  // namespace esphome
