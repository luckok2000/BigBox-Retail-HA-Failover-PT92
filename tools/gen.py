import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def W(p, t):
    t.encode("ascii")
    with open(os.path.join(R, p), "w", newline="\n") as f: f.write(t)

VL = {10:("POS-PCI","POS / Self-Checkout (PCI-DSS)"),20:("OFFICE","Front-End Office / Customer Service"),
 30:("VAULT","Cash Office / Vault (isolated)"),40:("SECURITY","Asset Protection / CCTV / NVR"),
 50:("PHARM-HIPAA","Pharmacy / Clinic (HIPAA isolated)"),60:("IOT-OT","Building IoT / OT / Fire / HVAC / RF"),
 70:("GUEST","Customer Guest Wi-Fi"),99:("MGMT","Management / Servers / Switch SVIs"),999:("BLACKHOLE","Unused ports (shutdown)")}
def net(v): return f"10.10.{v}.0 0.0.0.255"
def P(n,d,v,k="acc"): return (n,d,v,k)
FRONT=[P(1,"POS-REG-01",10),P(2,"POS-REG-02",10),P(3,"POS-REG-03",10),P(4,"SPARE-POS",10,"spare"),P(5,"SPARE-POS",10,"spare"),
 P(6,"SCO-01",10),P(7,"SCO-02",10),P(8,"SCO-03",10),P(9,"POS-AP",10,"ap"),P(10,"SPARE-SCO",10,"spare"),
 P(11,"CS-PHONE-01 (+CS-PC-01 via phone PC port)",20,"phone"),P(12,"CS-PRN-01 receipt-office printer",20),P(13,"CS-PC-02",20),P(14,"FEM-PC-01 front-end manager",20),P(15,"SPARE-CS",20,"spare"),
 P(16,"CAM-ENTRANCE-01",40),P(17,"CAM-EXIT-01",40),P(18,"CAM-REGISTERS-01",40),P(19,"SPARE-CAM",40,"spare"),P(20,"SPARE-CAM",40,"spare"),
 P(21,"GUEST-AP",70,"ap")]
OPS=[P(1,"VAULT-PC-01",30),P(2,"VAULT-PC-02",30),P(3,"VAULT-PRN-01",30),P(4,"SPARE-VAULT-PC",30,"spare"),P(5,"SPARE-VAULT-PC",30,"spare"),
 P(6,"VAULT-PHONE-01 panic direct drop",30),P(7,"SPARE-VAULT-PHONE",30,"spare"),P(8,"SPARE-VAULT-PHONE",30,"spare"),P(9,"SPARE-VAULT-PHONE",30,"spare"),P(10,"SPARE-VAULT-PHONE",30,"spare"),
 P(11,"CAM-VAULT-01",30),P(12,"CAM-VAULT-02",30),P(13,"SPARE-VAULT-CAM",30,"spare"),P(14,"SPARE-VAULT-CAM",30,"spare"),P(15,"SPARE-VAULT-CAM",30,"spare"),
 P(16,"VAULT-SMOKE-01",30),P(17,"VAULT-MOTION-01",30),P(18,"VAULT-DOOR-01 contact",30),P(19,"VAULT-WINDOW-01 contact",30),P(20,"SPARE-VAULT-SENSOR",30,"spare")]
APSW=[P(1,"AP-NVR-01",40),P(2,"SPARE-NVR",40,"spare"),P(3,"SPARE-NVR",40,"spare"),P(4,"SPARE-NVR",40,"spare"),P(5,"SPARE-NVR",40,"spare"),
 P(6,"AP-PHONE-01 (+AP-WS-01 via phone PC port)",40,"phone"),P(7,"AP-WS-02",40),P(8,"SPARE-AP-DESK",40,"spare"),P(9,"SPARE-AP-DESK",40,"spare"),P(10,"SPARE-AP-DESK",40,"spare")]+\
 [P(n,"SPARE-AP",40,"spare") for n in range(11,21)]
PHARM=[P(1,"PHARM-PHONE-01 (+PHARM-PC-01 via phone PC port)",50,"phone"),P(2,"PHARM-PC-02",50),P(3,"PHARM-PRN-01",50),P(4,"PHARM-FRIDGE-01 temp sensor",50),P(5,"SPARE-PHARM",50,"spare"),
 P(6,"CAM-PHARM-01",40),P(7,"SPARE-PHARM-CAM",40,"spare"),P(8,"SPARE-PHARM-CAM",40,"spare"),P(9,"SPARE-PHARM-CAM",40,"spare"),P(10,"SPARE-PHARM-CAM",40,"spare")]+\
 [P(n,"SPARE-PHARM",50,"spare") for n in range(11,16)]
BACK=[P(1,"IOT-OT-AP",60,"ap"),P(2,"HVAC-TSTAT-01",60),P(3,"HVAC-TSTAT-02",60),P(4,"SPARE-HVAC",60,"spare"),P(5,"SPARE-HVAC",60,"spare"),
 P(6,"FIRE-SMOKE-01",60),P(7,"FIRE-MONITOR-01",60),P(8,"FIRE-SPRINKLER-01",60),P(9,"SPARE-FIRE",60,"spare"),P(10,"SPARE-FIRE",60,"spare"),
 P(11,"DOCK-DOOR-01 contact",60),P(12,"DOCK-DOOR-02 contact",60),P(13,"DOCK-WINDOW-01 contact",60),P(14,"COLD-TEMP-01 cold storage",60),P(15,"SPARE-DOCK-IOT",60,"spare"),
 P(16,"CAM-DOCK-01",40),P(17,"CAM-DOCK-02",40),P(18,"SPARE-DOCK-CAM",40,"spare"),P(19,"SPARE-DOCK-CAM",40,"spare"),P(20,"SPARE-DOCK-CAM",40,"spare")]
MDF=[P(n,"",99,"trunk") for n in range(1,6)]+[P(6,"MGMT-SRV-01",99)]+[P(n,"SPARE-MGMT",99,"spare") for n in range(7,16)]
SW=[("KCL-SW-MDF",21,MDF,"",[10,20,30,40,50,60,70,99],None),
 ("KCL-SW-FRONT",22,FRONT,"",[10,20,40,70,99],1),("KCL-SW-OPS",23,OPS,"",[30,99],2),
 ("KCL-SW-AP",24,APSW,"",[40,99],3),("KCL-SW-PHARM",25,PHARM,"",[40,50,99],4),("KCL-SW-BACK",26,BACK,"",[40,60,99],5)]
DOWN={1:"KCL-SW-FRONT",2:"KCL-SW-OPS",3:"KCL-SW-AP",4:"KCL-SW-PHARM",5:"KCL-SW-BACK"}
HDR="! KCL BIG-BOX RETAIL ANCHOR STORE - PT 9.2.0 - PURE ASCII - NO PASSWORDS\n"
def swcfg(name,sfx,ports,_,vl,up):
    c=[HDR,f"! ===== TARGET DEVICE: {name} (Catalyst 2960-24TT) - paste at privileged EXEC =====",
    "enable","configure terminal","hostname "+name,"no ip domain-lookup","service timestamps log datetime msec","no ip http server",
    "spanning-tree mode rapid-pvst"]
    if name=="KCL-SW-MDF": c.append("spanning-tree vlan 10,20,30,40,50,60,70,99 priority 4096")
    for v,(n,_d) in VL.items(): c+= [f"vlan {v}",f" name {n}"]
    c+=["exit","interface Vlan99",f" description MGMT-SVI-{name}",f" ip address 10.10.99.{sfx} 255.255.255.0"," no shutdown","exit",
    "ip default-gateway 10.10.99.254","ntp server 10.10.99.10","logging host 10.10.99.10","logging trap informational","logging on",
    "line con 0"," no login"," logging synchronous","exit","line vty 0 15"," no login"," transport input none","exit"]
    used=set()
    allowed=",".join(map(str,vl))
    if name=="KCL-SW-MDF":
        for n in range(1,6):
            d=DOWN[n]; dv=[x for x in SW if x[0]==d][0][4]
            c+=[f"interface FastEthernet0/{n}",f" description TRUNK-TO-{d}-Gi0/1"," switchport mode trunk"," switchport nonegotiate",
            " switchport trunk native vlan 999",f" switchport trunk allowed vlan {','.join(map(str,dv))}"," no shutdown","exit"]; used.add(n)
        for i,r in ((1,"R1"),(2,"R2")):
            c+=[f"interface GigabitEthernet0/{i}",f" description TRUNK-TO-KCL-{r}-Gi0/0/1"," switchport mode trunk"," switchport nonegotiate",
            " switchport trunk native vlan 999",f" switchport trunk allowed vlan {allowed}"," no shutdown","exit"]
    else:
        c+=["interface GigabitEthernet0/1",f" description TRUNK-UPLINK-TO-KCL-SW-MDF-Fa0/{up}"," switchport mode trunk"," switchport nonegotiate",
        " switchport trunk native vlan 999",f" switchport trunk allowed vlan {allowed}"," no shutdown","exit",
        "interface GigabitEthernet0/2"," description SPARE-GI-UPLINK-2"," switchport mode access"," switchport access vlan 999"," shutdown","exit"]
    for (n,d,v,k) in ports:
        if k=="trunk": continue
        used.add(n)
        c+=[f"interface FastEthernet0/{n}",f" description {'SPARE' if k=='spare' else 'ACCESS'}-{d}-VLAN{v}"," switchport mode access",f" switchport access vlan {v}"]
        if k in("acc","phone"):
            c+=[" switchport port-security",f" switchport port-security maximum {2 if k=='phone' else 1}"," switchport port-security mac-address sticky"," switchport port-security violation restrict"]
        c+=[" spanning-tree portfast"," spanning-tree bpduguard enable"]
        c+=[" shutdown" if k=="spare" else " no shutdown","exit"]
    c.append("! --- Unused ports: BLACKHOLE. First run: show interfaces status ; show cdp neighbors ---")
    for n in [n for n in range(1,25) if n not in used]:
        c+=[f"interface FastEthernet0/{n}"," description BLACKHOLE-UNUSED-VLAN999"," switchport mode access"," switchport access vlan 999"," shutdown","exit"]
    c+=["end","write memory",""]
    return "\n".join(c)
for s in SW: W(f"configs/{s[0]}.txt",swcfg(*s))

def acl(v):
    N=net(v); L=["5 permit udp any host 224.0.0.2 eq 1985","10 permit udp any any eq bootps"]
    if v==99:
        L+=["20 permit udp host 10.10.99.10 any eq domain","30 permit udp host 10.10.99.10 any eq ntp",
        f"40 permit tcp {N} any established",f"50 permit icmp {N} any","60 deny ip any any"]
    elif v==70:
        L+=["20 deny ip "+N+" 10.0.0.0 0.255.255.255","30 deny ip "+N+" 172.16.0.0 0.15.255.255",
          "40 deny ip "+N+" 192.168.0.0 0.0.255.255","50 deny ip "+N+" host 192.0.2.10","60 permit ip "+N+" any"]
    else:
        L+=[f"20 permit udp {N} host 10.10.99.10 eq domain",f"30 permit udp {N} host 10.10.99.10 eq ntp",f"40 permit udp {N} host 10.10.99.10 eq syslog"]
        ex=[f"permit icmp {N} 10.10.99.0 0.0.0.255 echo-reply"]
        if v in(20,30,40,50): ex+=[f"permit tcp {N} host 10.10.99.1 eq 2000",f"permit udp {N} host 10.10.99.1 eq tftp"]
        if v==10: ex+=[f"permit tcp {N} host 192.0.2.10 eq 443",f"permit icmp {N} host 192.0.2.10 echo"]
        if v==20: ex+=[f"permit udp {N} 10.10.40.0 0.0.0.255 range 16384 32767",f"deny ip {N} 10.10.0.0 0.0.255.255",f"permit ip {N} any"]
        if v==30: ex+=[f"permit tcp {N} host 10.10.40.10 established",f"permit udp {N} host 10.10.40.10 eq 5004",
                       f"permit udp {N} 10.10.40.0 0.0.0.255 range 16384 32767",f"permit icmp {N} 10.10.40.0 0.0.0.255 echo-reply"]
        if v==40: ex+=["permit tcp host 10.10.40.10 10.10.30.0 0.0.0.255 eq 554",
            f"permit udp {N} 10.10.30.0 0.0.0.255 range 16384 32767",f"permit udp {N} 10.10.50.0 0.0.0.255 range 16384 32767",
            f"permit udp {N} 10.10.20.0 0.0.0.255 range 16384 32767",f"permit tcp {N} host 192.0.2.10 eq 443",
            f"permit icmp {N} 10.10.60.0 0.0.0.255 echo",f"permit icmp {N} 10.10.30.0 0.0.0.255 echo"]
        if v==50: ex+=[f"permit tcp {N} host 192.0.2.10 eq 443",f"permit udp {N} 10.10.40.0 0.0.0.255 range 16384 32767"]
        if v==60: ex+=[f"permit icmp {N} 10.10.40.0 0.0.0.255 echo-reply"]
        if v!=20: ex.append("deny ip any any")
        s=50
        for e in ex: L.append(f"{s} {e}"); s+=10
    return L
def rtr(r):
    p1=(r=="R1")
    wan="203.0.113.2" if p1 else "198.51.100.2"; gw="203.0.113.1" if p1 else "198.51.100.1"
    sub=1 if p1 else 2; pri=110 if p1 else 90
    c=[HDR,f"! ===== TARGET DEVICE: KCL-{r}-HA-CORE (ISR4331) - paste at privileged EXEC =====",
    "enable","configure terminal",f"hostname KCL-{r}-HA-CORE","no ip domain-lookup","service timestamps log datetime msec",
    "no ip http server","ntp server 10.10.99.10","logging host 10.10.99.10","logging trap informational","logging on"]
    for v in (10,20,30,40,50,60,70,99):
        c+=[f"no ip access-list extended ACL-VLAN{v}-IN",f"ip access-list extended ACL-VLAN{v}-IN"]+[" "+l for l in acl(v)]+["exit"]
    c+=["no access-list 1","access-list 1 permit 10.10.0.0 0.0.255.255"]
    c+=["interface GigabitEthernet0/0/0",f" description WAN-{'PRIMARY-FIBER' if p1 else 'BACKUP-LTE'}-TO-ISP-CORE-{'Gi0/0' if p1 else 'Gi0/1'}",
        f" ip address {wan} 255.255.255.252"," ip nat outside"," no shutdown","exit",
        "interface GigabitEthernet0/0/1"," description LAN-TRUNK-TO-KCL-SW-MDF-Gi0/"+str(sub)," no ip address"," no shutdown","exit"]
    for v in (10,20,30,40,50,60,70,99):
        c+=[f"interface GigabitEthernet0/0/1.{v}",f" description GW-VLAN{v}-{VL[v][0]}",f" encapsulation dot1Q {v}",
        f" ip address 10.10.{v}.{sub} 255.255.255.0"]
        if v!=99: c.append(" ip helper-address 10.10.99.10")
        c+=[f" ip access-group ACL-VLAN{v}-IN in"," ip nat inside",f" standby {v} ip 10.10.{v}.254",f" standby {v} priority {pri}",f" standby {v} preempt"]
        if p1: c.append(f" standby {v} track GigabitEthernet0/0/0 30")
        c.append("exit")
    c+=["ip nat inside source list 1 interface GigabitEthernet0/0/0 overload"]
    if p1: c+=[f"ip route 0.0.0.0 0.0.0.0 {gw}","ip route 0.0.0.0 0.0.0.0 10.10.99.2 10"]
    else: c+=[f"ip route 0.0.0.0 0.0.0.0 {gw} 10"]
    if p1:
        c+=["telephony-service"," max-ephones 10"," max-dn 10"," ip source-address 10.10.99.1 port 2000"," auto assign 1 to 4"," create cnf-files","exit"]
        for i,n in enumerate((1001,1002,1003,1004),1): c+=[f"ephone-dn {i}",f" number {n}","exit"]
    c+=["line con 0"," no login"," logging synchronous","exit","line vty 0 15"," no login"," transport input none","exit","end","write memory",""]
    return "\n".join(c)
W("configs/KCL-R1-HA-CORE.txt",rtr("R1")); W("configs/KCL-R2-HA-CORE.txt",rtr("R2"))
W("configs/ISP-CORE.txt",HDR+"""! ===== TARGET DEVICE: ISP-CORE (Cisco 2911) - simulated ISP; Primary Fiber (Gi0/0) + Backup LTE (Gi0/1) circuits =====
enable
configure terminal
hostname ISP-CORE
no ip domain-lookup
no ip http server
interface GigabitEthernet0/0
 description FIBER-CIRCUIT-TO-KCL-R1-Gi0/0/0
 ip address 203.0.113.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 description LTE-CIRCUIT-TO-KCL-R2-Gi0/0/0
 ip address 198.51.100.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 description TO-HQ-SW-Fa0/1
 ip address 192.0.2.1 255.255.255.0
 no shutdown
exit
line con 0
 no login
exit
line vty 0 4
 no login
 transport input none
exit
end
write memory
""")
W("configs/HQ-SW.txt",HDR+"""! ===== TARGET DEVICE: HQ-SW (Catalyst 2960-24TT) - simulated Corporate HQ / Internet segment =====
enable
configure terminal
hostname HQ-SW
no ip domain-lookup
no ip http server
interface FastEthernet0/1
 description TO-ISP-CORE-Gi0/2
 no shutdown
exit
interface FastEthernet0/2
 description HQ-SRV-01
 no shutdown
exit
interface FastEthernet0/3
 description INET-WEB-01
 no shutdown
exit
line con 0
 no login
exit
line vty 0 15
 no login
 transport input none
exit
end
write memory
""")
pools=""
for v in (10,20,30,40,50,60,70):
    dns="192.0.2.20" if v==70 else "10.10.99.10"
    tf="10.10.99.1" if v in(20,30,40,50) else "0.0.0.0"
    pools+=f"  Pool {VL[v][0]}: default-gw 10.10.{v}.254 | dns {dns} | start 10.10.{v}.50 | mask 255.255.255.0 | max users 150 | TFTP(option150) {tf}\n"
W("configs/SERVERS_and_ENDPOINTS.txt",HDR+f"""PT servers/PCs are configured in the GUI (Desktop > IP Configuration, Services tab). Exact values:

=== TARGET DEVICE: MGMT-SRV-01 (Server-PT) - Switch KCL-SW-MDF Fa0/6, VLAN 99 ===
IP 10.10.99.10  mask 255.255.255.0  gw 10.10.99.254  DNS 10.10.99.10
Services ON: DHCP, DNS, NTP, SYSLOG.   Services OFF: HTTP, HTTPS, FTP, EMAIL, TFTP, IoT.
DHCP (Service ON). One pool per VLAN (delete default serverPool first):
{pools}  VLAN 99 is not served (all VLAN 99 hosts are static).
DNS records (A): mgmt-srv-01.kcl.local 10.10.99.10 | ap-nvr-01.kcl.local 10.10.40.10 | hq-srv-01.kcl.local 192.0.2.10
NTP: ON. SYSLOG: ON (collects from 2 routers + 6 switches).
Wireless0/Bluetooth: server is wired only -- verify no wireless module is installed.
Jump function: console cable from a PC (RS-232 > Console) to a device; no telnet/ssh/vty is enabled by design.

=== TARGET DEVICE: AP-NVR-01 (Server-PT) - KCL-SW-AP Fa0/1, VLAN 40 ===
IP 10.10.40.10 mask 255.255.255.0 gw 10.10.40.254 DNS 10.10.99.10. All services OFF. No wireless module.

=== TARGET DEVICE: HQ-SRV-01 (Server-PT) - HQ-SW Fa0/2 ===
IP 192.0.2.10 mask 255.255.255.0 gw 192.0.2.1. HTTP/HTTPS service ON (simulated HQ/payment endpoint).

=== TARGET DEVICE: INET-WEB-01 (Server-PT) - HQ-SW Fa0/3 ===
IP 192.0.2.20 mask 255.255.255.0 gw 192.0.2.1. DNS ON (guest resolver), HTTP ON (internet test page).

=== All other endpoints (PCs, POS, SCO, printers, phones, cameras, sensors, scanners): DHCP ===
Phones (7960): option 150 = 10.10.99.1; auto-register to CME on KCL-R1 as 1001 (CS), 1002 (VAULT), 1003 (AP), 1004 (PHARM).
""")
rows=["| Switch | Port | Device / Role | VLAN | Mode | Port-security |","|---|---|---|---|---|---|"]
for (name,sfx,ports,_,vl,up) in SW:
    if up: rows.append(f"| {name} | Gi0/1 | TRUNK uplink to KCL-SW-MDF Fa0/{up} | native 999, allowed {','.join(map(str,vl))} | trunk | none |")
    else:
        for n in range(1,6): rows.append(f"| {name} | Fa0/{n} | TRUNK downlink to {DOWN[n]} Gi0/1 | native 999 | trunk | none |")
        rows+= ["| KCL-SW-MDF | Gi0/1 | TRUNK to KCL-R1 Gi0/0/1 | native 999 | trunk | none |","| KCL-SW-MDF | Gi0/2 | TRUNK to KCL-R2 Gi0/0/1 | native 999 | trunk | none |"]
    used=set()
    for (n,d,v,k) in ports:
        if k=="trunk": continue
        used.add(n)
        mode={"acc":"access, up","phone":"access, up (daisy-chain)","ap":"access, up","spare":"access, SHUT (reserved)"}[k]
        ps={"acc":"max 1 sticky","phone":"max 2 sticky","ap":"NONE (multi-device)","spare":"max 1 (set when used)"}[k]
        if k=="spare": ps="none until used"
        rows.append(f"| {name} | Fa0/{n} | {d} | {v} | {mode} | {ps} |")
    bh=[n for n in range(1,25) if n not in used]
    if bh: rows.append(f"| {name} | Fa0/{bh[0]}-{bh[-1]} | BLACKHOLE (check show int status + show cdp nei first) | 999 | access, SHUT | n/a |")
    if up: rows.append(f"| {name} | Gi0/2 | SPARE uplink | 999 | access, SHUT | n/a |")
PM="\n".join(rows)
inv="""| Zone | Device (name) | Qty | Switch / Port | VLAN | Notes |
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
"""
vt="| VLAN | Name | Subnet | HSRP VIP (group = VLAN) | R1 (pri 110) | R2 (pri 90) | DHCP | Purpose |\n|---|---|---|---|---|---|---|---|\n"
for v in (10,20,30,40,50,60,70,99):
    d=f"10.10.{v}.50 - .199 (MGMT-SRV-01 via helper)" if v!=99 else "static only"
    vt+=f"| {v} | {VL[v][0]} | 10.10.{v}.0/24 | 10.10.{v}.254 | .1 | .2 | {d} | {VL[v][1]} |\n"
vt+="| 999 | BLACKHOLE | none | - | - | - | - | unused ports, shutdown |\n"
aps="""| AP Hostname | Switch / Port | VLAN | Exact SSID (case-sensitive) | Channel | Auth | PSK (lab-only) | Wireless clients |
|---|---|---|---|---|---|---|---|
| POS-AP | KCL-SW-FRONT Fa0/9 | 10 | KCL-POS-PCI | 1 | WPA2-PSK / AES | KclPosLab2026 | POS-TABLET-01 |
| IOT-OT-AP | KCL-SW-BACK Fa0/1 | 60 | KCL-IOT-OT | 6 | WPA2-PSK / AES | KclIotLab2026 | SCANNER-01, SCANNER-02 |
| GUEST-AP | KCL-SW-FRONT Fa0/21 | 70 | KCL-GUEST | 11 | WPA2-PSK / AES | KclGuestLab2026 | GUEST-PHONE-01, GUEST-LAPTOP-01 |
"""
W("docs/01_Inventory_and_Design.md",f"""# KCL BIG-BOX RETAIL ANCHOR STORE - PT 9.2.0 LAB
Folder: KCL_BigBox_Retail_Lab | Save the build as KCL_BigBox_Retail_Lab.pkt in this folder | Screenshots go in Images/

## PHASE 0 - ZONE-BY-ZONE DEVICE-COMPLETENESS AUDIT (all 8 zones accounted for)
{inv}
Result: every zone has devices assigned to switch + port + VLAN (or explicitly NONE for air-gapped/Bluetooth-only). No 24-port switch uses more than 21 ports; 5-port blocks (1-5, 6-10, 11-15, 16-20, 21-24) are kept; spares exist in every zone.

## VLAN / SUBNET / DHCP / HSRP DESIGN
{vt}
- DHCP: central on MGMT-SRV-01, relayed by ip helper-address 10.10.99.10 on both routers. Static range .1-.49 per VLAN.
- WAN: R1 Gi0/0/0 203.0.113.2/30 (Primary Fiber, default AD 1). R2 Gi0/0/0 198.51.100.2/30 (Backup LTE, default AD 10). R1 also holds a floating default via R2 (10.10.99.2, AD 10).
- Failover: R1 tracks Gi0/0/0 (decrement 30 per group -> 80 < 90), so R2 preempts and carries traffic via LTE. PAT on each WAN interface.
- Trunks: native VLAN 999 everywhere, allowed lists pruned per switch.
- Voice: Cisco CME on KCL-R1 (source 10.10.99.1), auto-assign. Phones sit in their zone VLAN, numbers 1001-1004. Limitation: CME is single-router (no CME failover).
- No passwords, AAA, SNMP, telnet/ssh or HTTP server on any network device. Console/VTY use no login; vty transport input none.
- Only unavoidable secret: the WPA2-PSK passphrase in each AP GUI (PT requires one). It is in no CLI config. Lab-only values are in the AP table.

## DEDICATED AP TABLE (document BOTH hostname and SSID)
{aps}
## EXACT SWITCH-BY-SWITCH PORT MAP
{PM}
""")
W("docs/02_Build_Notes_PT920.md","""# BUILD NOTES (PT 9.2.0)
1. Files: this package contains configs/ (paste-ready CLI) and docs/. A binary .pkt cannot be authored as text; build the topology in PT from the port map, then File > Save As KCL_BigBox_Retail_Lab.pkt in this folder. Save screenshots into Images/.
2. Cabling: copper straight-through everywhere (auto-MDIX). R1 Gi0/0/0 -> ISP-CORE Gi0/0; R2 Gi0/0/0 -> ISP-CORE Gi0/1; R1 Gi0/0/1 -> MDF Gi0/1; R2 Gi0/0/1 -> MDF Gi0/2; ISP-CORE Gi0/2 -> HQ-SW Fa0/1; MDF Fa0/1-5 -> access switch Gi0/1.
3. IP phones (7960): Physical tab > power off > install the power brick > power on. 2960-24TT is NOT PoE in PT. Daisy-chain: Switch port -> phone "Switch" port; phone "PC" port -> desk PC. The Vault panic phone has its OWN direct drop (OPS Fa0/6) with nothing behind it.
4. Attack-surface reduction: on every wired-only device (cameras, printers, servers, NVR, wired PCs, phones) open Physical tab, power off, remove the wireless module (PT-IOT-NM-1W / Wireless0) or confirm it is OFF. On BT-only audio gear (SPEAKER-BT-01) remove/disable Ethernet and Wi-Fi.
5. IoT devices: those exposing Ethernet use DHCP on Ethernet0 with Wireless0 off. If a sensor model is wireless-only, associate it to IOT-OT-AP (VLAN 60) and update the port map. Leave IoT "Remote Server" registration blank (PT requires a username/password there; intentionally unused).
6. UN-CABLED AP CHECK: PT lets wireless clients associate to an AP that has NO uplink. For POS-AP, IOT-OT-AP and GUEST-AP verify BOTH (a) a solid GREEN Ethernet link on the AP and switch port, and (b) a real DHCP lease in the right subnet (10.10.10.x / 10.10.60.x / 10.10.70.x). 169.254.x.x (APIPA) = FAIL.
7. AP config (GUI > Config > Port 1): SSID exactly as in the AP table, WPA2-PSK, AES, channel 1/6/11. Hostname != SSID: POS-AP / KCL-POS-PCI, IOT-OT-AP / KCL-IOT-OT, GUEST-AP / KCL-GUEST. Set each client's Wireless0 to the same SSID/PSK/WPA2-AES.
8. Breakroom: place COFFEE-POT-01 and MICROWAVE-01, label AIR-GAPPED / OFFLINE, no cable, no radio. Music player: Wireless0 OFF, Bluetooth on, pair with SPEAKER-BT-01, then Discoverable OFF on both.
9. Paste order: ISP-CORE, HQ-SW, KCL-SW-MDF, the other 5 switches, KCL-R2, KCL-R1, then servers (SERVERS_and_ENDPOINTS.txt), APs, endpoints.
10. PT 9.2.0 gotchas applied: every named ACL starts with `no ip access-list extended <NAME>`; bootps at seq 10 (HSRP hello permit at seq 5 so the peer routers see each other); no interface range mixes Fa and Gi; no SNMP (if added, use `snmp-server community <NAME> RO` with NO trailing ACL name); ACLs are stateless so replies (domain, ntp, bootps, tcp established, icmp echo-reply, RTP) are explicitly permitted on return-direction inbound ACLs.
11. Before applying blackhole blocks to a rebuilt switch: `show interfaces status` and `show cdp neighbors`; confirm no live device (especially printers/APs) sits on a port headed to VLAN 999 shutdown.
12. Known limits: WAN failover is link-state/HSRP-track based (no IP SLA); stateless ACLs approximate a firewall; ACL/CME/tracking syntax should be validated on first paste in PT 9.2.0 (fix any rejected line and re-run the audit).
""")
W("docs/03_Phase4_Closeout_Checklist.md","""# PHASE 4 CLOSEOUT CHECKLIST - KCL BIG-BOX RETAIL ANCHOR STORE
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
""")
W("Images/README.txt","KCL BIG-BOX RETAIL LAB - store PT screenshots here (topology, show standby brief, ACL counters, ping matrix, AP DHCP leases).\nSuggested names: 01_topology.png, 02_standby.png, 03_access_lists.png, 04_int_status_<switch>.png, 05_trunks.png, 06_ping_matrix.png\n")
W("README.md","# KCL BIG-BOX RETAIL ANCHOR STORE LAB\nRead docs/01_Inventory_and_Design.md first, then docs/02_Build_Notes_PT920.md, configs/*.txt, docs/03_Phase4_Closeout_Checklist.md.\nRegenerate everything with: python3 tools/gen.py\n")
print("ok")
