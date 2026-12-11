#!/usr/bin/env python3
"""
Mini SOC Lab - Alert Correlation & Incident Report Generator
Simulates SIEM alert processing for brute-force and scanning detection.
Educational use only.
"""

import json
from datetime import datetime
from collections import defaultdict


class SOCAlertProcessor:
    def __init__(self):
        self.alerts = []
        self.incidents = []

    def ingest_alert(self, alert: dict):
        """Ingest a simulated SIEM alert."""
        alert["ingested_at"] = datetime.now().isoformat()
        self.alerts.append(alert)
        print(f"[+] Ingested alert: {alert.get('rule_name')} from {alert.get('source_ip')}")

    def correlate(self):
        """Simple correlation: group by source IP and attack type."""
        grouped = defaultdict(list)
        for alert in self.alerts:
            key = (alert.get("source_ip"), alert.get("attack_type"))
            grouped[key].append(alert)

        for (src_ip, attack_type), group in grouped.items():
            if len(group) >= 3:
                incident = {
                    "incident_id": f"INC-{datetime.now().strftime('%Y%m%d%H%M%S')}",
                    "source_ip": src_ip,
                    "attack_type": attack_type,
                    "alert_count": len(group),
                    "severity": "High" if attack_type == "brute_force" else "Medium",
                    "first_seen": group[0]["timestamp"],
                    "last_seen": group[-1]["timestamp"],
                    "related_alerts": [a["rule_name"] for a in group]
                }
                self.incidents.append(incident)
                print(f"[!] Incident created: {incident['incident_id']} ({attack_type} from {src_ip})")

        return self.incidents

    def generate_report(self, output_path: str = "reports/incident_report.md"):
        report = f"""# Mini SOC Incident Response Report

**Generated:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}  
**Total Alerts Processed:** {len(self.alerts)}  
**Incidents Created:** {len(self.incidents)}

## Executive Summary
Simulated SIEM alerts were correlated to identify brute-force and network scanning activity.

## Detected Incidents
"""
        if not self.incidents:
            report += "\nNo incidents met correlation threshold.\n"
        else:
            for inc in self.incidents:
                report += f"""
### {inc['incident_id']}
- **Attack Type:** {inc['attack_type']}
- **Source IP:** {inc['source_ip']}
- **Severity:** {inc['severity']}
- **Alert Count:** {inc['alert_count']}
- **Time Range:** {inc['first_seen']} → {inc['last_seen']}
- **Related Rules:** {', '.join(inc['related_alerts'])}
"""

        report += """
## Recommended Actions
- Block source IP at perimeter firewall
- Review affected host logs
- Reset credentials if brute-force succeeded
- Update detection rules based on observed patterns

## Disclaimer
This report was generated from simulated lab data for educational purposes.
"""
        import os
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
        with open(output_path, "w") as f:
            f.write(report)
        print(f"[+] Report written to {output_path}")
        return report


def simulate_lab_alerts():
    """Generate sample alerts representing lab attack simulations."""
    return [
        {"timestamp": "2026-12-11T10:15:00", "source_ip": "203.0.113.50", "rule_name": "SSH Brute Force", "attack_type": "brute_force", "target": "linux-server"},
        {"timestamp": "2026-12-11T10:15:12", "source_ip": "203.0.113.50", "rule_name": "SSH Brute Force", "attack_type": "brute_force", "target": "linux-server"},
        {"timestamp": "2026-12-11T10:15:25", "source_ip": "203.0.113.50", "rule_name": "SSH Brute Force", "attack_type": "brute_force", "target": "linux-server"},
        {"timestamp": "2026-12-11T10:16:01", "source_ip": "203.0.113.50", "rule_name": "SSH Brute Force", "attack_type": "brute_force", "target": "linux-server"},
        {"timestamp": "2026-12-11T11:02:00", "source_ip": "198.51.100.23", "rule_name": "Port Scan Detected", "attack_type": "scanning", "target": "windows-dc"},
        {"timestamp": "2026-12-11T11:02:08", "source_ip": "198.51.100.23", "rule_name": "Port Scan Detected", "attack_type": "scanning", "target": "windows-dc"},
        {"timestamp": "2026-12-11T11:02:15", "source_ip": "198.51.100.23", "rule_name": "Port Scan Detected", "attack_type": "scanning", "target": "windows-dc"},
    ]


def main():
    print("Mini SOC Lab - Alert Correlation Engine")
    print("=" * 45)

    processor = SOCAlertProcessor()

    for alert in simulate_lab_alerts():
        processor.ingest_alert(alert)

    print("\n[*] Running correlation...")
    processor.correlate()

    processor.generate_report()
    print("\n[+] Lab simulation complete.")


if __name__ == "__main__":
    main()
