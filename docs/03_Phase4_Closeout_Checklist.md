# PHASE 4 CLOSEOUT CHECKLIST - KCL BIG-BOX RETAIL ANCHOR STORE
## A. Live audits (screenshot each into Images/)
| # | Command | Device(s) | Pass criteria |
|---|---|---|---|
| A1 | show access-lists | KCL-R1, KCL-R2 | 8 ACL-VLANxx-IN present; bootps at seq 10; counters rise during tests |
| A2 | show interfaces status | all 6 switches | used ports connected; spares/blackholes disabled; printers (CS-PRN-01, VAULT-PRN-01, PHARM-PRN-01) NOT in vlan 999 |
| A3 | show interfaces trunk | all 6 switches | native 999, allowed lists match port map, no VLAN 1 |
| A4 | show cdp neighbors | KCL-SW-MDF | 5 access switches + 2 routers |
| A5 | show port-security interface <port> | FRONT Fa0/11, AP Fa0/6, PHARM Fa0/1 | max 2 (phone daisy); AP ports (FRONT Fa0/9, Fa0/21, BACK Fa0/1) show port-security disabled |
| A6 | Syslog service view | MGMT-SRV-01 | messages from all 8 devices (logging trap informational) |
| A7 | show ntp status | any switch | synchronized to 10.10.99.10 |
| A8 | show standby brief | R1, R2 | R1 Active, R2 Standby for groups 10,20,30,40,50,60,70,99 |

## B. HSRP failover / preempt test
1. show standby brief on R1 and R2 (R1 Active).
2. From POS-REG-01 run ping 192.0.2.10 -t.
3. On R1: interface GigabitEthernet0/0/0 > shutdown. Expect R1 priority 80, R2 Active, traffic resumes via LTE (NAT 198.51.100.2).
4. On R1: no shutdown. Expect R1 preempts back to Active (110). Record both outputs.
5. Repeat with R1 Gi0/0/1 shutdown / no shutdown.

## C. Zero Trust ping matrix (P = must succeed, N = must fail)
| # | Source | Destination | Expected |
|---|---|---|---|
| 1 | POS-REG-01 | 192.0.2.10 HQ-SRV-01 (ping, https) | P |
| 2 | POS-REG-01 | 192.0.2.20 INET-WEB-01 | N |
| 3 | POS-REG-01 | VAULT-PC-01 / PHARM-PC-01 / HVAC-TSTAT-01 / AP-NVR-01 | N |
| 4 | CS-PC-01 | 192.0.2.10 and 192.0.2.20 | P |
| 5 | CS-PC-01 | VAULT-PC-01 / PHARM-PC-01 / POS-REG-01 | N |
| 6 | VAULT-PC-01 | any other VLAN or internet | N |
| 7 | AP-WS-01 | HVAC-TSTAT-01 (echo) | P |
| 8 | AP-WS-01 | VAULT-PC-01 (echo) | P (icmp only; any tcp = N) |
| 9 | AP-NVR-01 | CAM-VAULT-01 (tcp 554) | P |
| 10 | PHARM-PC-01 | 192.0.2.10 https | P |
| 11 | PHARM-PC-01 | POS-REG-01 / CS-PC-01 / GUEST / IoT | N |
| 12 | SCANNER-01 | 192.0.2.10 / POS-REG-01 / any VLAN | N |
| 13 | GUEST-PHONE-01 | 192.0.2.20 INET-WEB-01 | P |
| 14 | GUEST-PHONE-01 | 10.10.10.x, 10.10.20.x, 10.10.99.10, 10.10.99.254, 192.0.2.10 | N |
| 15 | MGMT-SRV-01 | each VLAN host (echo) | P |
| 16 | Any DHCP client | lease obtained (never 169.254.x.x) | P |
| 17 | VAULT-PHONE-01 | dial 1003 (AP-PHONE-01) | P ; dial 1001 / 1004 = N |
| 18 | CS-PHONE-01 | dial 1003 | P |

## D. Unused-radio verification
| Device class | Check | Done |
|---|---|---|
| Cameras, printers, servers, NVR, wired PCs, phones | Physical tab: no Wireless0 / PT-IOT-NM-1W module, or radio OFF | [ ] |
| MUSIC-PLAYER-01 | Wireless0 OFF; BT paired; Discoverable OFF | [ ] |
| SPEAKER-BT-01 | BT only; Discoverable OFF | [ ] |
| COFFEE-POT-01, MICROWAVE-01 | No cable, no radio; labelled AIR-GAPPED / OFFLINE | [ ] |
| POS-AP, IOT-OT-AP, GUEST-AP | Green uplink + DHCP lease on each client; channels 1 / 6 / 11; SSIDs exact | [ ] |
| Cisco 7960 phones (4) | Power brick installed; registered 1001-1004 | [ ] |

## E. AS-BUILT DOCUMENTATION TEMPLATE
Store: KCL BIG-BOX RETAIL ANCHOR STORE | Builder: ________ | Date: ________ | PT version 9.2.0 | File: KCL_BigBox_Retail_Lab.pkt
| Device | Hostname | Model | Mgmt IP | Switch/Port | VLAN | Config saved (Y/N) | Radio status | Notes |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |
Attach: running-config of each device, A1-A8 screenshots, B outputs, C matrix with actual P/N results, D checklist, deviations list, sign-off: ________
