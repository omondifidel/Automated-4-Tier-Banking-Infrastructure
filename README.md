Sky Bank | Multi-Tier Infrastructure Project

A robust, 4-tier banking application environment designed to demonstrate advanced DevOps principles including automated virtualization, cross-OS networking, and secure database isolation.

The Architecture

This project separates concerns across four distinct layers to simulate a production-grade banking environment:

* **Tier 1 (Presentation):** Apache Web Server (CentOS 9 Stream)
* **Tier 2 (Application):** Python Flask API (Ubuntu 22.04)
* **Tier 3 (Data):** PostgreSQL Database (Ubuntu 22.04)
* **Tier 0 (Client):** Local Browser access via Port Forwarding

## Tech Stack & Tools
* **Orchestration:** Vagrant & VirtualBox
* **Web:** Apache (httpd)
* **Backend:** Python 3, Flask, Gunicorn
* **Database:** PostgreSQL 15
* **Networking:** Private Subnets, Firewalld, Static IPs

## Technical Challenges Solved
During development, several real-world infrastructure hurdles were cleared:
* **SELinux Policy Tuning:** Resolved 403 Forbidden errors by managing security contexts for shared directories.
* **Vagrant Sync Optimization:** Diagnosed and fixed `ERR_CONTENT_LENGTH_MISMATCH` by configuring `EnableSendfile Off` in Apache.
* **Cross-Tier Connectivity:** Established secure communication bridges between RHEL-based (CentOS) and Debian-based (Ubuntu) systems.

## 🏁 How to Run
1. Clone the repo.
2. Run `vagrant up`.
3. Access the bank portal at `http://localhost:8080`.
4. Use the "Diagnose" tools to verify Tier-to-Tier connectivity.
