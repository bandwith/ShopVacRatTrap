---
title: Wiring Diagram
slug: WIRING_DIAGRAM
---

![Wiring diagram. The cable list below contains the same connections.](images/wiring.svg)

## Cable list

| From | To | Cable |
|------|----|-------|
| Wall outlet | Power inlet of the socket | Power cord with switch |
| Outlet of the socket | Shop vacuum | The vacuum's own cord |
| Grove port on the Atom Lite | Hub input | 100cm, through the cable channel |
| Hub | ToF Unit | 20cm |
| Hub | TMOS PIR Unit | 20cm |
| Hub | OLED Unit | 20cm |

A Grove plug fits only one way. The three outputs of the hub are the same, so you can use them in any order.

Leave the Grove port on the socket empty, because it connects to the relay.

The pins and limits are in [Electrical Design](hardware/electrical.md).
