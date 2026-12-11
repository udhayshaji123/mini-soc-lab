# Mini SOC Lab - Full Setup Guide

## 1. Prerequisites
- VirtualBox or VMware
- 60+ GB free disk space
- 8+ GB RAM recommended

## 2. Create Virtual Machines
- Windows 10/11 (Target)
- Ubuntu 22.04 (SIEM)
- Kali Linux (Attacker)

## 3. Install Wazuh
Follow: https://documentation.wazuh.com/current/installation-guide/

## 4. Install Sysmon on Windows
```powershell
sysmon64.exe -accepteula -i sysmon-config.xml
```

## 5. Configure Winlogbeat
Update SIEM IP in winlogbeat.yml and start the service.

## 6. Add Custom Rules
Copy local_rules.xml to Wazuh and restart.

## 7. Simulate Attacks
See attacks/attack-commands.md
