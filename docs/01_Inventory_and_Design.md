# KCL BIG-BOX RETAIL ANCHOR STORE - PT 9.2.0 LAB
Folder: KCL_BigBox_Retail_Lab | Save the build as KCL_BigBox_Retail_Lab.pkt in this folder | Screenshots go in Images/

## PHASE 0 - ZONE-BY-ZONE DEVICE-COMPLETENESS AUDIT (all 8 zones accounted for)
| Zone | Device (name) | Qty | Switch / Port | VLAN | Notes |
|---|---|---|---|---|---|
| 1 HA Core | KCL-R1-HA-CORE ISR4331 | 1 | MDF Gi0/1 | trunk | HSRP Active pri 110, preempt, tracks WAN |
| 1 | KCL-R2-HA-CORE ISR4331 | 1 | MDF Gi0/2 | trunk | HSRP Standby pri 90, preempt |
| 1 | ISP-CORE 2911 (Primary Fiber Gi0/0 + Backup LTE Gi0/1) | 1 | R1 Gi0/0/0 / R2 Gi0/0/0 | WAN | floating static AD 10 on backup |
| 1 | HQ-SW + HQ-SRV-01 (Corporate HQ) + INET-WEB-01 | 3 | ISP-CORE Gi0/2 | 192.0.2.0/24 | across ISP |
| 1 | KCL-SW-MDF, -FRONT, -OPS, -AP, -PHARM, -BACK (2960-24TT) | 6 | n/a | n/a | 5-port blocks, spares everywhere |
| 1 | MGMT-SRV-01 (Jump/Syslog/NTP/DHCP/DNS) | 1 | MDF Fa0/6 | 99 | static 10.10.99.10 |
| 2 Front End | POS-REG-01..03, SCO-01..03 | 6 | FRONT Fa0/1-3, 6-8 | 10 | PCI-DSS |
| 2 | POS-AP (SSID KCL-POS-PCI) + POS-TABLET-01 (wireless client) | 2 | FRONT Fa0/9 | 10 | ch 1 |
| 2 | CS-PHONE-01 + CS-PC-01 (daisy), CS-PC-02, FEM-PC-01, CS-PRN-01 | 5 | FRONT Fa0/11-14 | 20 | |
| 3 Vault | VAULT-PC-01/02, VAULT-PRN-01, VAULT-PHONE-01 (direct), CAM-VAULT-01/02, VAULT-SMOKE-01, VAULT-MOTION-01, VAULT-DOOR-01, VAULT-WINDOW-01 | 10 | OPS Fa0/1-3, 6, 11-12, 16-19 | 30 | strictly isolated |
| 4 AP/LP | AP-NVR-01 (NVR/CCTV server) | 1 | AP Fa0/1 | 40 | static 10.10.40.10 |
| 4 | AP-PHONE-01 + AP-WS-01 (daisy), AP-WS-02 | 3 | AP Fa0/6-7 | 40 | |
| 4 | CAM-ENTRANCE-01, CAM-EXIT-01, CAM-REGISTERS-01 | 3 | FRONT Fa0/16-18 | 40 | |
| 4 | CAM-DOCK-01/02 | 2 | BACK Fa0/16-17 | 40 | Receiving/Loading Dock |
| 4 | CAM-PHARM-01 | 1 | PHARM Fa0/6 | 40 | Pharmacy coverage |
| 4 | CAM-VAULT-01/02 (Vault coverage, see zone 3) | 2 | OPS Fa0/11-12 | 30 | NVR pulls via ACL (tcp 554) |
| 5 Pharmacy | PHARM-PHONE-01 + PHARM-PC-01 (daisy), PHARM-PC-02, PHARM-PRN-01, PHARM-FRIDGE-01 | 5 | PHARM Fa0/1-4 | 50 | HIPAA isolated |
| 6 Receiving/OT | IOT-OT-AP (SSID KCL-IOT-OT) | 1 | BACK Fa0/1 | 60 | ch 6 |
| 6 | SCANNER-01, SCANNER-02 (wireless handheld RF) | 2 | via IOT-OT-AP | 60 | |
| 6 | HVAC-TSTAT-01/02 | 2 | BACK Fa0/2-3 | 60 | |
| 6 | FIRE-SMOKE-01 -> FIRE-MONITOR-01 -> FIRE-SPRINKLER-01 | 3 | BACK Fa0/6-8 | 60 | fire strip |
| 6 | DOCK-DOOR-01/02, DOCK-WINDOW-01 contacts, COLD-TEMP-01 | 4 | BACK Fa0/11-14 | 60 | |
| 7 Breakroom | COFFEE-POT-01, MICROWAVE-01 | 2 | NONE | NONE | AIR-GAPPED / OFFLINE (zero attack surface) |
| 7 | MUSIC-PLAYER-01 <-> SPEAKER-BT-01 | 2 | NONE | NONE | Bluetooth pair only; player Wireless0 OFF; Discoverable OFF both after pairing |
| 8 Guest | GUEST-AP (SSID KCL-GUEST) + GUEST-PHONE-01 + GUEST-LAPTOP-01 | 3 | FRONT Fa0/21 | 70 | ch 11, internet only |

Result: every zone has devices assigned to switch + port + VLAN (or explicitly NONE for air-gapped/Bluetooth-only). No 24-port switch uses more than 21 ports; 5-port blocks (1-5, 6-10, 11-15, 16-20, 21-24) are kept; spares exist in every zone.

## VLAN / SUBNET / DHCP / HSRP DESIGN
| VLAN | Name | Subnet | HSRP VIP (group = VLAN) | R1 (pri 110) | R2 (pri 90) | DHCP | Purpose |
|---|---|---|---|---|---|---|---|
| 10 | POS-PCI | 10.10.10.0/24 | 10.10.10.254 | .1 | .2 | 10.10.10.50 - .199 (MGMT-SRV-01 via helper) | POS / Self-Checkout (PCI-DSS) |
| 20 | OFFICE | 10.10.20.0/24 | 10.10.20.254 | .1 | .2 | 10.10.20.50 - .199 (MGMT-SRV-01 via helper) | Front-End Office / Customer Service |
| 30 | VAULT | 10.10.30.0/24 | 10.10.30.254 | .1 | .2 | 10.10.30.50 - .199 (MGMT-SRV-01 via helper) | Cash Office / Vault (isolated) |
| 40 | SECURITY | 10.10.40.0/24 | 10.10.40.254 | .1 | .2 | 10.10.40.50 - .199 (MGMT-SRV-01 via helper) | Asset Protection / CCTV / NVR |
| 50 | PHARM-HIPAA | 10.10.50.0/24 | 10.10.50.254 | .1 | .2 | 10.10.50.50 - .199 (MGMT-SRV-01 via helper) | Pharmacy / Clinic (HIPAA isolated) |
| 60 | IOT-OT | 10.10.60.0/24 | 10.10.60.254 | .1 | .2 | 10.10.60.50 - .199 (MGMT-SRV-01 via helper) | Building IoT / OT / Fire / HVAC / RF |
| 70 | GUEST | 10.10.70.0/24 | 10.10.70.254 | .1 | .2 | 10.10.70.50 - .199 (MGMT-SRV-01 via helper) | Customer Guest Wi-Fi |
| 99 | MGMT | 10.10.99.0/24 | 10.10.99.254 | .1 | .2 | static only | Management / Servers / Switch SVIs |
| 999 | BLACKHOLE | none | - | - | - | - | unused ports, shutdown |

- DHCP: central on MGMT-SRV-01, relayed by ip helper-address 10.10.99.10 on both routers. Static range .1-.49 per VLAN.
- WAN: R1 Gi0/0/0 203.0.113.2/30 (Primary Fiber, default AD 1). R2 Gi0/0/0 198.51.100.2/30 (Backup LTE, default AD 10). R1 also holds a floating default via R2 (10.10.99.2, AD 10).
- Failover: R1 tracks Gi0/0/0 (decrement 30 per group -> 80 < 90), so R2 preempts and carries traffic via LTE. PAT on each WAN interface.
- Trunks: native VLAN 999 everywhere, allowed lists pruned per switch.
- Voice: Cisco CME on KCL-R1 (source 10.10.99.1), auto-assign. Phones sit in their zone VLAN, numbers 1001-1004. Limitation: CME is single-router (no CME failover).
- No passwords, AAA, SNMP, telnet/ssh or HTTP server on any network device. Console/VTY use no login; vty transport input none.
- Only unavoidable secret: the WPA2-PSK passphrase in each AP GUI (PT requires one). It is in no CLI config. Lab-only values are in the AP table.

## DEDICATED AP TABLE (document BOTH hostname and SSID)
| AP Hostname | Switch / Port | VLAN | Exact SSID (case-sensitive) | Channel | Auth | PSK (lab-only) | Wireless clients |
|---|---|---|---|---|---|---|---|
| POS-AP | KCL-SW-FRONT Fa0/9 | 10 | KCL-POS-PCI | 1 | WPA2-PSK / AES | KclPosLab2026 | POS-TABLET-01 |
| IOT-OT-AP | KCL-SW-BACK Fa0/1 | 60 | KCL-IOT-OT | 6 | WPA2-PSK / AES | KclIotLab2026 | SCANNER-01, SCANNER-02 |
| GUEST-AP | KCL-SW-FRONT Fa0/21 | 70 | KCL-GUEST | 11 | WPA2-PSK / AES | KclGuestLab2026 | GUEST-PHONE-01, GUEST-LAPTOP-01 |

## EXACT SWITCH-BY-SWITCH PORT MAP
| Switch | Port | Device / Role | VLAN | Mode | Port-security |
|---|---|---|---|---|---|
| KCL-SW-MDF | Fa0/1 | TRUNK downlink to KCL-SW-FRONT Gi0/1 | native 999 | trunk | none |
| KCL-SW-MDF | Fa0/2 | TRUNK downlink to KCL-SW-OPS Gi0/1 | native 999 | trunk | none |
| KCL-SW-MDF | Fa0/3 | TRUNK downlink to KCL-SW-AP Gi0/1 | native 999 | trunk | none |
| KCL-SW-MDF | Fa0/4 | TRUNK downlink to KCL-SW-PHARM Gi0/1 | native 999 | trunk | none |
| KCL-SW-MDF | Fa0/5 | TRUNK downlink to KCL-SW-BACK Gi0/1 | native 999 | trunk | none |
| KCL-SW-MDF | Gi0/1 | TRUNK to KCL-R1 Gi0/0/1 | native 999 | trunk | none |
| KCL-SW-MDF | Gi0/2 | TRUNK to KCL-R2 Gi0/0/1 | native 999 | trunk | none |
| KCL-SW-MDF | Fa0/6 | MGMT-SRV-01 | 99 | access, up | max 1 sticky |
| KCL-SW-MDF | Fa0/7 | SPARE-MGMT | 99 | access, SHUT (reserved) | none until used |
| KCL-SW-MDF | Fa0/8 | SPARE-MGMT | 99 | access, SHUT (reserved) | none until used |
| KCL-SW-MDF | Fa0/9 | SPARE-MGMT | 99 | access, SHUT (reserved) | none until used |
| KCL-SW-MDF | Fa0/10 | SPARE-MGMT | 99 | access, SHUT (reserved) | none until used |
| KCL-SW-MDF | Fa0/11 | SPARE-MGMT | 99 | access, SHUT (reserved) | none until used |
| KCL-SW-MDF | Fa0/12 | SPARE-MGMT | 99 | access, SHUT (reserved) | none until used |
| KCL-SW-MDF | Fa0/13 | SPARE-MGMT | 99 | access, SHUT (reserved) | none until used |
| KCL-SW-MDF | Fa0/14 | SPARE-MGMT | 99 | access, SHUT (reserved) | none until used |
| KCL-SW-MDF | Fa0/15 | SPARE-MGMT | 99 | access, SHUT (reserved) | none until used |
| KCL-SW-MDF | Fa0/1-24 | BLACKHOLE (check show int status + show cdp nei first) | 999 | access, SHUT | n/a |
| KCL-SW-FRONT | Gi0/1 | TRUNK uplink to KCL-SW-MDF Fa0/1 | native 999, allowed 10,20,40,70,99 | trunk | none |
| KCL-SW-FRONT | Fa0/1 | POS-REG-01 | 10 | access, up | max 1 sticky |
| KCL-SW-FRONT | Fa0/2 | POS-REG-02 | 10 | access, up | max 1 sticky |
| KCL-SW-FRONT | Fa0/3 | POS-REG-03 | 10 | access, up | max 1 sticky |
| KCL-SW-FRONT | Fa0/4 | SPARE-POS | 10 | access, SHUT (reserved) | none until used |
| KCL-SW-FRONT | Fa0/5 | SPARE-POS | 10 | access, SHUT (reserved) | none until used |
| KCL-SW-FRONT | Fa0/6 | SCO-01 | 10 | access, up | max 1 sticky |
| KCL-SW-FRONT | Fa0/7 | SCO-02 | 10 | access, up | max 1 sticky |
| KCL-SW-FRONT | Fa0/8 | SCO-03 | 10 | access, up | max 1 sticky |
| KCL-SW-FRONT | Fa0/9 | POS-AP | 10 | access, up | NONE (multi-device) |
| KCL-SW-FRONT | Fa0/10 | SPARE-SCO | 10 | access, SHUT (reserved) | none until used |
| KCL-SW-FRONT | Fa0/11 | CS-PHONE-01 (+CS-PC-01 via phone PC port) | 20 | access, up (daisy-chain) | max 2 sticky |
| KCL-SW-FRONT | Fa0/12 | CS-PRN-01 receipt-office printer | 20 | access, up | max 1 sticky |
| KCL-SW-FRONT | Fa0/13 | CS-PC-02 | 20 | access, up | max 1 sticky |
| KCL-SW-FRONT | Fa0/14 | FEM-PC-01 front-end manager | 20 | access, up | max 1 sticky |
| KCL-SW-FRONT | Fa0/15 | SPARE-CS | 20 | access, SHUT (reserved) | none until used |
| KCL-SW-FRONT | Fa0/16 | CAM-ENTRANCE-01 | 40 | access, up | max 1 sticky |
| KCL-SW-FRONT | Fa0/17 | CAM-EXIT-01 | 40 | access, up | max 1 sticky |
| KCL-SW-FRONT | Fa0/18 | CAM-REGISTERS-01 | 40 | access, up | max 1 sticky |
| KCL-SW-FRONT | Fa0/19 | SPARE-CAM | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-FRONT | Fa0/20 | SPARE-CAM | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-FRONT | Fa0/21 | GUEST-AP | 70 | access, up | NONE (multi-device) |
| KCL-SW-FRONT | Fa0/22-24 | BLACKHOLE (check show int status + show cdp nei first) | 999 | access, SHUT | n/a |
| KCL-SW-FRONT | Gi0/2 | SPARE uplink | 999 | access, SHUT | n/a |
| KCL-SW-OPS | Gi0/1 | TRUNK uplink to KCL-SW-MDF Fa0/2 | native 999, allowed 30,99 | trunk | none |
| KCL-SW-OPS | Fa0/1 | VAULT-PC-01 | 30 | access, up | max 1 sticky |
| KCL-SW-OPS | Fa0/2 | VAULT-PC-02 | 30 | access, up | max 1 sticky |
| KCL-SW-OPS | Fa0/3 | VAULT-PRN-01 | 30 | access, up | max 1 sticky |
| KCL-SW-OPS | Fa0/4 | SPARE-VAULT-PC | 30 | access, SHUT (reserved) | none until used |
| KCL-SW-OPS | Fa0/5 | SPARE-VAULT-PC | 30 | access, SHUT (reserved) | none until used |
| KCL-SW-OPS | Fa0/6 | VAULT-PHONE-01 panic direct drop | 30 | access, up | max 1 sticky |
| KCL-SW-OPS | Fa0/7 | SPARE-VAULT-PHONE | 30 | access, SHUT (reserved) | none until used |
| KCL-SW-OPS | Fa0/8 | SPARE-VAULT-PHONE | 30 | access, SHUT (reserved) | none until used |
| KCL-SW-OPS | Fa0/9 | SPARE-VAULT-PHONE | 30 | access, SHUT (reserved) | none until used |
| KCL-SW-OPS | Fa0/10 | SPARE-VAULT-PHONE | 30 | access, SHUT (reserved) | none until used |
| KCL-SW-OPS | Fa0/11 | CAM-VAULT-01 | 30 | access, up | max 1 sticky |
| KCL-SW-OPS | Fa0/12 | CAM-VAULT-02 | 30 | access, up | max 1 sticky |
| KCL-SW-OPS | Fa0/13 | SPARE-VAULT-CAM | 30 | access, SHUT (reserved) | none until used |
| KCL-SW-OPS | Fa0/14 | SPARE-VAULT-CAM | 30 | access, SHUT (reserved) | none until used |
| KCL-SW-OPS | Fa0/15 | SPARE-VAULT-CAM | 30 | access, SHUT (reserved) | none until used |
| KCL-SW-OPS | Fa0/16 | VAULT-SMOKE-01 | 30 | access, up | max 1 sticky |
| KCL-SW-OPS | Fa0/17 | VAULT-MOTION-01 | 30 | access, up | max 1 sticky |
| KCL-SW-OPS | Fa0/18 | VAULT-DOOR-01 contact | 30 | access, up | max 1 sticky |
| KCL-SW-OPS | Fa0/19 | VAULT-WINDOW-01 contact | 30 | access, up | max 1 sticky |
| KCL-SW-OPS | Fa0/20 | SPARE-VAULT-SENSOR | 30 | access, SHUT (reserved) | none until used |
| KCL-SW-OPS | Fa0/21-24 | BLACKHOLE (check show int status + show cdp nei first) | 999 | access, SHUT | n/a |
| KCL-SW-OPS | Gi0/2 | SPARE uplink | 999 | access, SHUT | n/a |
| KCL-SW-AP | Gi0/1 | TRUNK uplink to KCL-SW-MDF Fa0/3 | native 999, allowed 40,99 | trunk | none |
| KCL-SW-AP | Fa0/1 | AP-NVR-01 | 40 | access, up | max 1 sticky |
| KCL-SW-AP | Fa0/2 | SPARE-NVR | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-AP | Fa0/3 | SPARE-NVR | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-AP | Fa0/4 | SPARE-NVR | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-AP | Fa0/5 | SPARE-NVR | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-AP | Fa0/6 | AP-PHONE-01 (+AP-WS-01 via phone PC port) | 40 | access, up (daisy-chain) | max 2 sticky |
| KCL-SW-AP | Fa0/7 | AP-WS-02 | 40 | access, up | max 1 sticky |
| KCL-SW-AP | Fa0/8 | SPARE-AP-DESK | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-AP | Fa0/9 | SPARE-AP-DESK | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-AP | Fa0/10 | SPARE-AP-DESK | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-AP | Fa0/11 | SPARE-AP | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-AP | Fa0/12 | SPARE-AP | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-AP | Fa0/13 | SPARE-AP | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-AP | Fa0/14 | SPARE-AP | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-AP | Fa0/15 | SPARE-AP | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-AP | Fa0/16 | SPARE-AP | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-AP | Fa0/17 | SPARE-AP | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-AP | Fa0/18 | SPARE-AP | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-AP | Fa0/19 | SPARE-AP | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-AP | Fa0/20 | SPARE-AP | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-AP | Fa0/21-24 | BLACKHOLE (check show int status + show cdp nei first) | 999 | access, SHUT | n/a |
| KCL-SW-AP | Gi0/2 | SPARE uplink | 999 | access, SHUT | n/a |
| KCL-SW-PHARM | Gi0/1 | TRUNK uplink to KCL-SW-MDF Fa0/4 | native 999, allowed 40,50,99 | trunk | none |
| KCL-SW-PHARM | Fa0/1 | PHARM-PHONE-01 (+PHARM-PC-01 via phone PC port) | 50 | access, up (daisy-chain) | max 2 sticky |
| KCL-SW-PHARM | Fa0/2 | PHARM-PC-02 | 50 | access, up | max 1 sticky |
| KCL-SW-PHARM | Fa0/3 | PHARM-PRN-01 | 50 | access, up | max 1 sticky |
| KCL-SW-PHARM | Fa0/4 | PHARM-FRIDGE-01 temp sensor | 50 | access, up | max 1 sticky |
| KCL-SW-PHARM | Fa0/5 | SPARE-PHARM | 50 | access, SHUT (reserved) | none until used |
| KCL-SW-PHARM | Fa0/6 | CAM-PHARM-01 | 40 | access, up | max 1 sticky |
| KCL-SW-PHARM | Fa0/7 | SPARE-PHARM-CAM | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-PHARM | Fa0/8 | SPARE-PHARM-CAM | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-PHARM | Fa0/9 | SPARE-PHARM-CAM | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-PHARM | Fa0/10 | SPARE-PHARM-CAM | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-PHARM | Fa0/11 | SPARE-PHARM | 50 | access, SHUT (reserved) | none until used |
| KCL-SW-PHARM | Fa0/12 | SPARE-PHARM | 50 | access, SHUT (reserved) | none until used |
| KCL-SW-PHARM | Fa0/13 | SPARE-PHARM | 50 | access, SHUT (reserved) | none until used |
| KCL-SW-PHARM | Fa0/14 | SPARE-PHARM | 50 | access, SHUT (reserved) | none until used |
| KCL-SW-PHARM | Fa0/15 | SPARE-PHARM | 50 | access, SHUT (reserved) | none until used |
| KCL-SW-PHARM | Fa0/16-24 | BLACKHOLE (check show int status + show cdp nei first) | 999 | access, SHUT | n/a |
| KCL-SW-PHARM | Gi0/2 | SPARE uplink | 999 | access, SHUT | n/a |
| KCL-SW-BACK | Gi0/1 | TRUNK uplink to KCL-SW-MDF Fa0/5 | native 999, allowed 40,60,99 | trunk | none |
| KCL-SW-BACK | Fa0/1 | IOT-OT-AP | 60 | access, up | NONE (multi-device) |
| KCL-SW-BACK | Fa0/2 | HVAC-TSTAT-01 | 60 | access, up | max 1 sticky |
| KCL-SW-BACK | Fa0/3 | HVAC-TSTAT-02 | 60 | access, up | max 1 sticky |
| KCL-SW-BACK | Fa0/4 | SPARE-HVAC | 60 | access, SHUT (reserved) | none until used |
| KCL-SW-BACK | Fa0/5 | SPARE-HVAC | 60 | access, SHUT (reserved) | none until used |
| KCL-SW-BACK | Fa0/6 | FIRE-SMOKE-01 | 60 | access, up | max 1 sticky |
| KCL-SW-BACK | Fa0/7 | FIRE-MONITOR-01 | 60 | access, up | max 1 sticky |
| KCL-SW-BACK | Fa0/8 | FIRE-SPRINKLER-01 | 60 | access, up | max 1 sticky |
| KCL-SW-BACK | Fa0/9 | SPARE-FIRE | 60 | access, SHUT (reserved) | none until used |
| KCL-SW-BACK | Fa0/10 | SPARE-FIRE | 60 | access, SHUT (reserved) | none until used |
| KCL-SW-BACK | Fa0/11 | DOCK-DOOR-01 contact | 60 | access, up | max 1 sticky |
| KCL-SW-BACK | Fa0/12 | DOCK-DOOR-02 contact | 60 | access, up | max 1 sticky |
| KCL-SW-BACK | Fa0/13 | DOCK-WINDOW-01 contact | 60 | access, up | max 1 sticky |
| KCL-SW-BACK | Fa0/14 | COLD-TEMP-01 cold storage | 60 | access, up | max 1 sticky |
| KCL-SW-BACK | Fa0/15 | SPARE-DOCK-IOT | 60 | access, SHUT (reserved) | none until used |
| KCL-SW-BACK | Fa0/16 | CAM-DOCK-01 | 40 | access, up | max 1 sticky |
| KCL-SW-BACK | Fa0/17 | CAM-DOCK-02 | 40 | access, up | max 1 sticky |
| KCL-SW-BACK | Fa0/18 | SPARE-DOCK-CAM | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-BACK | Fa0/19 | SPARE-DOCK-CAM | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-BACK | Fa0/20 | SPARE-DOCK-CAM | 40 | access, SHUT (reserved) | none until used |
| KCL-SW-BACK | Fa0/21-24 | BLACKHOLE (check show int status + show cdp nei first) | 999 | access, SHUT | n/a |
| KCL-SW-BACK | Gi0/2 | SPARE uplink | 999 | access, SHUT | n/a |
