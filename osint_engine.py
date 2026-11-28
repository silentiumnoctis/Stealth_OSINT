import requests
import json
import time
from prettytable import PrettyTable
from colorama import Fore, Style, init

# Terminal colors initialize kar rahe hain
init(autoreset=True)

def show_banner():
    # Aapka custom Noctis banner
    banner = rf"""
{Fore.RED}  ____  _             _ _   _        ___  ____ ___ _   _ _____ 
 / ___|| |_ ___  __ _| | |_| |__    / _ \/ ___|_ _| \ | |_   _|
 \___ \| __/ _ \/ _` | | __| '_ \  | | | \___ \| ||  \| | | |  
  ___) | ||  __/ (_| | | |_| | | | | |_| |___) | || |\  | | |  
 |____/ \__\___|\__,_|_|\__|_| |_|  \___/|____/___|_| \_| |_|  
{Fore.GREEN}        [*] Threat Intelligence Framework | Noctis [*]
{Style.RESET_ALL}"""
    print(banner)

def load_tokens():
    print(Fore.YELLOW + "[*] Loading configuration and tokens...")
    time.sleep(1) 
    try:
        with open("tokens.json", "r") as file:
            tokens = json.load(file)
            print(Fore.GREEN + "[+] Tokens loaded successfully!\n")
            return tokens
    except FileNotFoundError:
        print(Fore.RED + "[-] Error: tokens.json file not found! Exiting...")
        exit()
    except json.JSONDecodeError:
        print(Fore.RED + "[-] Error: Invalid format in tokens.json! Exiting...")
        exit()

def query_truecaller(phone_number, token):
    print(Fore.YELLOW + f"[*] Fetching Truecaller data for {phone_number}...")
    time.sleep(1.5) # Stealth delay taake firewall trigger na ho

    # Truecaller Mobile API Endpoint
    url = "https://search5-noneu.truecaller.com/v2/search"
    
    # Android Device Spoofing
    headers = {
        "Authorization": f"Bearer {token}",
        "User-Agent": "Truecaller/11.75.5 (Android;10)", 
        "Accept-Encoding": "gzip"
    }
    
    params = {
        "q": phone_number,
        "countryCode": "PK", # Defaulting to Pakistan
        "type": "4",
        "placement": "SEARCHRESULTS,HISTORY,CALLLOG",
        "encoding": "json"
    }

    try:
        response = requests.get(url, headers=headers, params=params)
        if response.status_code == 200:
            print(Fore.GREEN + "[+] Truecaller data retrieved!")
            return response.json()
        elif response.status_code == 401:
            print(Fore.RED + "[-] Truecaller Error: Unauthorized! Token invalid ya expire ho chuka hai.")
            return None
        else:
            print(Fore.RED + f"[-] Truecaller Error: HTTP {response.status_code}")
            return None
    except Exception as e:
        print(Fore.RED + f"[-] Request Failed: {e}")
        return None

if __name__ == "__main__":
    show_banner()
    config = load_tokens()
    
    # Target Input
    target_number = input(Fore.CYAN + "Enter Target Phone Number (e.g., +923001234567): " + Style.RESET_ALL)
    
    # Extract Truecaller Token from Config
    tc_token = config.get("truecaller", {}).get("bearer_token", "")
    
    if tc_token == "ENTER_YOUR_BEARER_TOKEN_HERE" or not tc_token:
        print(Fore.RED + "[!] Warning: Dummy token detected. API request fail ho jayegi lekin logic test ho jayegi.")
        
    # Execute API Call
    tc_data = query_truecaller(target_number, tc_token)
    
    # Debug print (Bad mein isay table mein patch karenge)
    if tc_data:
        print(Fore.CYAN + json.dumps(tc_data, indent=2))
        
    print(Fore.YELLOW + "\n[*] Awaiting next instructions...")