# Mini SOC Lab with SIEM

A complete virtual Security Operations Center lab using Windows, Linux, Kali, Sysmon, Winlogbeat, and Wazuh.

## Lab Architecture

- Kali (Attacker)
- Windows 10 + Sysmon + Winlogbeat (Target)
- Ubuntu / Wazuh (SIEM)

## What This Repo Contains

- `configs/sysmon/` - Real Sysmon configuration
- `configs/winlogbeat/` - Winlogbeat configuration
- `configs/wazuh/` - Custom detection rules
- `docs/setup-guide.md` - Full setup instructions
- `attacks/` - Attack simulation commands

## Resume Description

Built a virtual Mini SOC lab integrating Windows, Linux, and Kali machines with Wazuh SIEM. Configured Sysmon and Winlogbeat for real-time log collection. Created custom detection rules and dashboards for brute-force and scanning attacks. Simulated attacks from Kali and generated incident response reports from SIEM alerts.

## Disclaimer

Educational use only.
