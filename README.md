# Big-Box Retail Network - HA Failover & Zero Trust Lab (Packet Tracer 9.2.0)

Enterprise-style big-box retail network built and live-verified in Cisco Packet Tracer 9.2.0 (62 devices, 8 VLANs, Dual-WAN Fiber + LTE failover, Zero Trust ACLs, centralized management services). All lab configs use zero passwords for safe public sharing.

## Highlights

- **Scale:** 62 devices (2x ISR4331 HA core routers, ISP-CORE 2911, 8x Catalyst 2960-24TT switches, 4 servers, 3 APs, 21 PCs, 6 Cisco 7960 IP phones, 5 printers, 12 cameras with 7 live and 5 staged for Phase 2).
- **High Availability:** Dual-WAN Fiber (primary) + LTE (backup) with HSRP across 8 VLAN groups. Simulated Fiber outage flipped all 8 HSRP groups from Standby to Active on R2, maintained live LTE reachability, and preempted cleanly back to R1 in ~3 seconds upon recovery.
- **Centralized Services:** DHCP relay, DNS, NTP, and syslog hosted on MGMT-SRV-01 (10.10.99.10). Verified all 7 DHCP pools and live NTP synchronization across R1, R2, and core switches.
- **Zero Trust Segmentation:** Rebuilt stateless extended ACLs (ACL-VLAN60-IN, ACL-VLAN99-IN with numeric UDP 123 NTP / 514 syslog, surgical ICMP echo on ACL-VLAN30-IN on both R1 and R2). Passed 5/5 Zero Trust isolation matrix.
- **Live Troubleshooting Wins:** During live failover testing, caught and fixed a silent DHCP gateway typo (10.10.10.254 on VLAN 20/30) and an empty R2 NAT overload binding (Misses: 29).

## Screenshots

### 1. Main Topology
![Screenshot](Images/Mega%20Mall%20Main%20Topology.png)

### 2. Dual-WAN R1/R2 HA Failover Topology
![Screenshot](Images/Failover%20R1-R2.png)

### 3. Before Failover (R1 Active)
![Screenshot](Images/Before%20Failover.png)

### 4. After Failover (R2 Active on LTE)
![Screenshot](Images/After%20Failover.png)

### 5. Verification Matrix
![Screenshot](Images/Verification.png)

## Repository Contents

- `BigBox-Retail-HA-Failover-Lab.pkt` - Full Packet Tracer 9.2.0 Phase 1 lab file.
- `configs/` - Device running configs for core routers, ISP router, all switches, and servers/endpoints.
- `docs/` - Inventory, design specs, PT 9.2.0 build notes, and Phase 4 closeout checklist.
- `tools/gen.py` - Python generator script for recreating documentation and config packs.
- `Images/` - Curated topology, failover proof, and verification screenshots.

## Phase 2: IT/OT Zero Trust & High-Availability Fire/CCTV

![Dave's Mega Mart Phase 2 HA Fire and CCTV Topology](Images/daves-mega-mart-phase2-ha-fire-cctv.png)

- Redundant fire switch pair on VLAN 60 (`KCL-SW-FIRE` and `KCL-SW-FIRE-2`, 24 devices split 12 and 12)
- 1000 Mbps Gig0/2 inter-switch link on VLAN 60 with dual uplinks to `KCL-SW-MDF` (`Fa0/24` and `Fa0/23`)
- Unused ports hardened (shut down into VLAN 999 `UNUSED-BLACKHOLE`)
- Dual-AP OT wireless symmetry (`IOT-OT-AP` Ch 6, `IOT-OT-AP-2` Ch 1) and perimeter CCTV on VLAN 40 (`KCL-SW-AP` `Fa0/8-16`)
- Live STP catch resolved on `KCL-SW-AP` `Fa0/6` (`BKN* *TYPE_Inc` triggered by IP phone BPDUs hitting `bpduguard`)
