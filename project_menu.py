#!/usr/bin/env python3
from __future__ import annotations

PROJECTS = {
    "Beginner": [
        "Password Strength Checker (JS / Python)",
        "Caesar Cipher Encryption Tool",
        "Phishing URL Detector (basic rules)",
        "Login System with Hashing (bcrypt)",
        "IP Address Lookup Tool",
        "File Integrity Checker (hash comparison)",
        "Simple Firewall Rules using iptables",
        "Brute Force Simulation Script",
        "Basic Keylogger (educational only)",
        "Two-Factor Authentication (OTP based)",
    ],
    "Intermediate": [
        "XSS Vulnerability Scanner",
        "SQL Injection Detection Tool",
        "Port Scanner (Mini Nmap)",
        "Password Cracking Tool (Dictionary Attack)",
        "Web Application Firewall (Basic WAF)",
        "JWT Authentication Security Analyzer",
        "Network Packet Sniffer",
        "Malware Detection using Signatures",
        "Brute-Force Login Protection System",
        "Secure REST API with Role-Based Access",
    ],
    "Advanced": [
        "Automated Vulnerability Scanner",
        "AI-Based Phishing Detection System",
        "XSS Auto-Exploitation Framework",
        "SIEM System (Log Monitoring & Alerts)",
        "Ransomware Simulator (Educational)",
        "Intrusion Detection System (IDS)",
        "Zero-Trust Authentication System",
        "Bug Bounty Recon Automation Tool",
        "SOC Threat Monitoring Dashboard",
        "Full-Stack Cyber Attack Simulation Lab",
    ],
}


def print_header() -> None:
    print("=" * 64)
    print("Cybersecurity Project Selector")
    print("=" * 64)
    print("Choose a level and then a project.\n")


def prompt_level(levels: list[str]) -> str | None:
    while True:
        print("Levels:")
        for idx, level in enumerate(levels, start=1):
            print(f"  {idx}. {level}")
        print("  A. All levels")
        print("  Q. Quit")
        choice = input("\nSelect a level: ").strip().lower()
        if choice in {"q", "quit"}:
            return None
        if choice in {"a", "all"}:
            return "all"
        if choice.isdigit():
            idx = int(choice)
            if 1 <= idx <= len(levels):
                return levels[idx - 1]
        print("\nInvalid choice. Please try again.\n")


def prompt_project(items: list[str], allow_back: bool = True) -> int | None:
    while True:
        for idx, item in enumerate(items, start=1):
            print(f"  {idx}. {item}")
        if allow_back:
            print("  B. Back")
        print("  Q. Quit")
        choice = input("\nSelect a project: ").strip().lower()
        if choice in {"q", "quit"}:
            return None
        if allow_back and choice in {"b", "back"}:
            return -1
        if choice.isdigit():
            idx = int(choice)
            if 1 <= idx <= len(items):
                return idx - 1
        print("\nInvalid choice. Please try again.\n")


def flatten_projects(levels: list[str]) -> list[tuple[str, str]]:
    flat: list[tuple[str, str]] = []
    for level in levels:
        for project in PROJECTS[level]:
            flat.append((level, project))
    return flat


def main() -> None:
    levels = list(PROJECTS.keys())
    print_header()

    while True:
        level = prompt_level(levels)
        if level is None:
            print("\nGoodbye!")
            return

        print()
        if level == "all":
            flat = flatten_projects(levels)
            display = [f"{lvl}: {proj}" for lvl, proj in flat]
            choice = prompt_project(display, allow_back=False)
            if choice is None:
                print("\nGoodbye!")
                return
            selected_level, selected_project = flat[choice]
        else:
            choice = prompt_project(PROJECTS[level], allow_back=True)
            if choice is None:
                print("\nGoodbye!")
                return
            if choice == -1:
                print()
                continue
            selected_level = level
            selected_project = PROJECTS[level][choice]

        print("\nSelection:")
        print(f"  Level  : {selected_level}")
        print(f"  Project: {selected_project}\n")
        print("Tip: Use this selection to draft a project plan or backlog.\n")


if __name__ == "__main__":
    main()
