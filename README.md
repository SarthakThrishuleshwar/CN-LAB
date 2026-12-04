# Computer Networks Laboratory Programs

This repository contains Cisco Packet Tracer simulations (`.pkt`) and Python/C programs for the **Computer Networks Laboratory** course. Packet Tracer files follow the supplied lab manual's Cycle 1 numbering. The syllabus image uses global numbers 14-17 for the four Cycle 2 programs; the PDF restarts Cycle 2 numbering at 1.

---

## 👨‍🎓 Student Details

| Field | Details |
| :--- | :--- |
| **Name** | Sarthak Thrishuleshwar |
| **USN** | 1BM24CS260 |
| **Section** | J |
| **Email** | [sarthak.cs24@bmsce.ac.in](mailto:sarthak.cs24@bmsce.ac.in) |
| **Institution** | B.M.S. College of Engineering (BMSCE) |

---

## 🧪 Lab Experiments Overview

| Experiment # | File | Experiment |
| :---: | :--- | :--- |
| **1** | [`1BM24CS260-1.pkt`](1BM24CS260-1.pkt) | Build a simple LAN with a hub and switch; send a simple PDU. |
| **2** | [`1BM24CS260-2.pkt`](1BM24CS260-2.pkt) | Configure router IP addresses and inspect ping replies, unreachable destinations, and timeouts. |
| **3** | [`1BM24CS260-3.pkt`](1BM24CS260-3.pkt) | Configure DHCP within and outside a LAN. |
| **4** | [`1BM24CS260-4.pkt`](1BM24CS260-4.pkt) | Configure static and default routes. |
| **5** | [`1BM24CS260-5.pkt`](1BM24CS260-5.pkt) | Configure a Web Server and DNS within a LAN. |
| **6** | [`1BM24CS260-6.pkt`](1BM24CS260-6.pkt) | Access a router by Telnet from a PC in the IT office. |
| **7** | [`1BM24CS260-7.pkt`](1BM24CS260-7.pkt) | Configure RIP routing. |
| **8** | [`1BM24CS260-8.pkt`](1BM24CS260-8.pkt) | Configure OSPF routing. |
| **9** | [`1BM24CS260-9.pkt`](1BM24CS260-9.pkt) | Demonstrate packet TTL across multiple router hops; uses the Experiment 7 routing topology. |
| **10** | [`1BM24CS260-10.pkt`](1BM24CS260-10.pkt) | Demonstrate Address Resolution Protocol (ARP). |
| **11** | [`1BM24CS260-11.pkt`](1BM24CS260-11.pkt) | Construct a VLAN and test communication between PCs. |
| **12** | [`1BM24CS260-12.pkt`](1BM24CS260-12.pkt) | Construct a WLAN and connect wireless nodes. |
| **13** | Not applicable | Explore Wireshark; this is a tool-based experiment, not a Packet Tracer simulation. |
| **14 (PDF Cycle 2 #1)** | [`1BM24CS260-14.py`](1BM24CS260-14.py) | Leaky Bucket congestion control algorithm. |
| **15 (PDF Cycle 2 #2)** | [`1BM24CS260-15.py`](1BM24CS260-15.py) | TCP client-server file transfer. |
| **16 (PDF Cycle 2 #3)** | [`1BM24CS260-16.py`](1BM24CS260-16.py) | UDP client-server file transfer. |
| **17 (PDF Cycle 2 #4)** | [`1BM24CS260-17.c`](1BM24CS260-17.c) | CRC-CCITT 16-bit error detection. |

Experiment 9 uses a copy of the Experiment 7 multi-router topology for the TTL demonstration.

---

## 🛠️ Requirements & Tools

- **Software**: [Cisco Packet Tracer](https://www.netacad.com/courses/packet-tracer) (Version 8.0 or newer recommended)
- **Protocols Covered**: ICMP, ARP, IPv4, DHCP, DNS, HTTP, Telnet, RIP, OSPF, TCP, UDP, CRC

---

## 🚀 Execution & Verification Guide

1. **Launch Simulation**: Open the corresponding `.pkt` file inside Cisco Packet Tracer.
2. **Link Stabilization**: Wait a few moments until all link state indicators transition from amber/orange to green (indicating Spanning Tree Protocol convergence).
3. **Connectivity Checks**:
   - Click on an end-user PC / laptop device.
   - Navigate to **Desktop → Command Prompt**.
   - Issue standard ping commands:
     ```bash
     ping <target-ip-address>
     ```
4. **DHCP Verification (Experiment 3)**:
   - On the client PC, open **Desktop → IP Configuration**.
   - Toggle radio button from **Static** to **DHCP** and ensure IP address, subnet mask, and default gateway are assigned successfully.
5. **Routing Table Inspection (Experiments 4, 7, and 8)**:
   - Click on the designated router and navigate to the **CLI** tab.
   - Enter privileged EXEC mode:
     ```ios
     Router> enable
     Router# show ip route
     ```
   - Check for entries flagged with `S` (Static), `S*` (Candidate Default), `R` (RIP), or `O` (OSPF).
   - Verify end-to-end ping across opposing edge LAN terminals.
6. **Run the Network Programs**:
   - Run Experiment 14 with `python 1BM24CS260-14.py`.
   - For Experiments 15 and 16, start the matching script with `--server` in one terminal and request an existing file with `--client <filename>` in another.
   - Compile Experiment 17 with `gcc 1BM24CS260-17.c -o crc` and run the resulting program.

---

## 🎯 Key Learning Outcomes

- Differentiating Layer 2 collision domains and broadcast domains across switches and hubs.
- Applying basic IPv4 subnet schemes and assigning gateway addresses to router interfaces.
- Understanding DHCP DORA exchanges and configuring DHCP relay agents across broadcast boundaries.
- Inspecting and managing IP routing tables with static and default routing paradigms.
