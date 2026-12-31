# Wiring Diagram

```mermaid
--8<-- "docs/diagrams/system_wiring.mmd"
```

## Cable list

| From | To | Cable |
|------|----|-------|
| Wall outlet | Socket power inlet | Power cord with switch |
| Socket outlet | Shop vacuum | The vacuum's own cord |
| Atom Lite Grove port | Hub input | 100cm, through the cable channel |
| Hub | ToF Unit | 20cm |
| Hub | TMOS PIR Unit | 20cm |
| Hub | OLED Unit | 20cm |

All Grove plugs fit one way only, and the three hub outputs are the same. Leave the Grove port on the socket itself empty.

Pins and limits are in [Electrical Design](hardware/electrical.md).
