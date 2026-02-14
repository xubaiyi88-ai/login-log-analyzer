# Login Log Analyzer (Brute-Force Detection Simulator)

A simple Python tool that parses authentication-style logs and flags IP addresses with repeated failed login attempts.  
This simulates basic SOC-style detection logic for brute-force login activity.

## Features
- Counts failed login attempts per IP
- Flags suspicious IPs above a configurable threshold
- Easy to run locally

## How it works
- Reads a log file (`auth.log`)
- Looks for lines containing `Failed`
- Extracts the IP address and counts occurrences
- Prints an alert when attempts exceed the threshold

## Run
```bash
python3 log_analyzer.py
