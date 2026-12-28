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
| Hub | 6-DoF Unit | 5cm, or the 20cm cable that came with the hub |

All Grove plugs fit one way only, and the three hub outputs are the same. Leave the Grove port on the socket itself empty.

Pins and limits are in [Electrical Design](hardware/electrical.md).
