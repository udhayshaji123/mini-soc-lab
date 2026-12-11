# Mini SOC Lab with SIEM

A virtual Security Operations Center lab simulation integrating log collection, SIEM correlation, and incident response reporting.

## Lab Overview

This project documents and simulates a Mini SOC environment containing:

- Windows endpoint (with Sysmon)
- Linux server
- Kali Linux attacker machine
- SIEM platform for log ingestion and alerting

## Components Implemented

| Component | Purpose |
|-----------|---------|
| Sysmon + Winlogbeat | Endpoint log collection (Windows) |
| Custom SIEM rules | Detection of brute-force and port scanning |
| Alert correlation script | Groups related alerts into incidents |
| Incident report generator | Produces professional IR reports |

## Usage

```bash
python scripts/alert_correlator.py
```

## Resume Description

Built a virtual Mini SOC lab integrating Windows, Linux, and Kali machines with a SIEM platform. Configured Sysmon and Winlogbeat for log collection. Created custom detection rules and dashboards for brute-force and scanning attacks. Simulated attacks and generated incident response reports from SIEM alerts.

## Disclaimer

Educational lab simulation only. All data is synthetic.

## License

MIT
