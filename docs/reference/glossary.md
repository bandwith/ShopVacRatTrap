# Glossary

Technical terms and abbreviations used throughout the documentation.

## A

**Atom Lite** - Small M5Stack controller with an ESP32, a button and a light. Included with the Atom Socket.

**Atom Socket** - M5Stack's switched outlet with a relay, 5V supply and power meter.

**AC (Alternating Current)** - Electrical current that periodically reverses direction. Used for mains power (120V here).

**API** - Application Programming Interface. ESPHome uses an API for communication with Home Assistant.

**ASA** - Acrylonitrile Styrene Acrylate. UV-resistant 3D printing filament recommended for outdoor components.

## B

**BMI270** - Motion sensor in the 6-DoF unit, used for vibration.

**BOM** - Bill of Materials. Complete list of components needed for the project.

## C

**CE (Conformité Européenne)** - European safety certification marking.

## D

**DC (Direct Current)** - Electrical current flowing in one direction. Used for electronics (5V, 3.3V).

## E

**ESP32** - Microcontroller from Espressif with WiFi, Bluetooth, and multiple peripherals.

**ESPHome** - Firmware platform for ESP32/ESP8266 that uses YAML configuration.

## F

**FOV (Field of View)** - The area a sensor can detect.

## G

** GFCI (Ground Fault Circuit Interrupter)** - Safety device that cuts power when ground fault detected. Required for wet locations.

**Grove (HY2.0-4P)** - 4-pin plug-in cable system used by all M5Stack units.

**GPIO (General Purpose Input/Output)** - Configurable pins on microcontroller for sensors and controls.

## H

**HA** - Home Assistant. Open-source home automation platform.

**HLW8032** - Power meter chip inside the Atom Socket.

## I

**I2C (Inter-Integrated Circuit)** - Serial communication protocol used by sensors. Uses SDA and SCL lines.

**IEC (International Electrotechnical Commission)** - International electrical standards organization.

**IR (Infrared)** - Light beyond visible spectrum used for night vision and proximity sensing.

## L

**LED (Light Emitting Diode)** - Semiconductor light source used for indicators and illumination.

## M

**mDNS (Multicast DNS)** - Network protocol allowing discovery of devices by name (rat-trap.local).

**MQTT** - Message Queuing Telemetry Transport. Optional communication protocol for IoT.

## N

**NEC (National Electrical Code)** - North American electrical safety code.

## O

**OTA (Over-The-Air)** - Wireless firmware updates without USB connection.


## P

**PCB (Printed Circuit Board)** - Board supporting electronic components with conductive traces.

**PETG** - Polyethylene Terephthalate Glycol. Strong, durable 3D printing filament.

**PLA** - Polylactic Acid. Common but not recommended 3D printing filament (not durable enough).

**PWM (Pulse Width Modulation)** - Technique for varying power by rapidly switching on/off.

## R

**RCD (Residual Current Device)** - European term for GFCI.


## S

**SCL (Serial Clock)** - Clock line for I2C communication.

**SDA (Serial  Data)** - Data line for I2C communication.

**STHS34PF80** - Body heat sensor in the TMOS PIR unit.

**STL** - Standard Tessellation Language. 3D model file format for printing.

## T

**ToF (Time of Flight)** - Distance measurement technique using light pulse timing (VL53L0X).

**TTL (Transistor-Transistor Logic)** - Standard for digital signals (0V = low, 3.3V/5V = high).

## U

**UART (Universal Asynchronous Receiver-Transmitter)** - Serial communication protocol.

**UL (Underwriters Laboratories)** - North American product safety certification.

**USB (Universal Serial Bus)** - Standard for connecting peripherals and programming.

## V

**VL53L0X** - Time-of-Flight distance sensor with ~2m range.

**VLAN (Virtual Local Area Network)** - Network segmentation (can affect mDNS discovery).

## W

**WiFi** - Wireless networking standard (IEEE 802.11). ESP32 supports 2.4GHz only.

## Y

**YAML (YAML Ain't Markup Language)** - Human-readable data serialization format used by ESPHome.

---

## Common Abbreviations

| Abbr | Full Term |
|------|-----------|
| E-stop | Emergency Stop |
| GND | Ground |
| HOT | Live/Line (AC power) |
| NC | Normally Closed |
| NEC | National Electrical Code |
| NEU | Neutral (AC power) |
| NO | Normally Open |
| OTA | Over-The-Air |
| PPE | Personal Protective Equipment |
| RTD | Read the Docs |
| SSH | Secure Shell |
| ToF | Time of Flight |
| UL | Underwriters Laboratories |
| USB | Universal Serial Bus |

## Electrical Terms

**Ampere (A)** - Unit of electrical current

**Ground/Earth** - Safety connection to prevent shock

**Hot/Live/Line** - AC power conductor

**Isolation** - Electrical separation between circuits

**Neutral** - AC return path conductor

**Ohm (Ω)** - Unit of electrical resistance

**Volt (V)** - Unit of electrical potential

**Watt (W)** - Unit of electrical power

## Sensor Terms

**Active** - Sensor emitting energy (ToF)

**Ambient** - Background condition measurement

**Calibration** - Adjustment for accurate readings

**Dead Zone** - Minimum detection distance

**Passive** - Sensor detecting existing energy (STHS34PF80)

**Proximity** - Close-range detection

**Range** - Maximum detection distance

**Sensitivity** - Minimum detectable change

**Threshold** - Trigger point for detection

---

**Note**: This glossary focuses on terms specific to this project. For general electronics terms, see online resources like [SparkFun](https://learn.sparkfun.com) or [Adafruit](https://learn.adafruit.com).
