import requests
import json
import random
import string
import time
from colorama import Fore, Style, init

init(autoreset=True)

# Fake Android Device ID generate karne ka function (16 characters alphanumeric)
def generate_device_id():
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=16))

def generate_token():
    print(Fore.CYAN + "\n[*] Truecaller Token Generator Module Initiated...")
    
    # Target number jis par SMS aayega (apna burner/testing number use karein)
    phone_number = input(Fore.YELLOW + "Enter Your Phone Number (without +92, e.g. 3001234567): ")
    
    device_id = generate_device_id()
    
    # Step 1: Requesting OTP
    # Note: Hum account-asia subdomain use kar rahe hain taake DNS resolve error na aaye
    req_url = "https://account-noneu.truecaller.com/v2/sendOnboardingOtp"
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "Truecaller/11.75.5 (Android;10)",
        "app-key": "lvc22mp3l1sfv6ujg83rd17btt" # Standard public app-key for Android client
    }
    
    payload = {
        "countryCode": "PK",
        "dialingCode": 92,
        "phoneNumber": phone_number,
        "reqNonce": device_id, 
        "sequenceNo": 2
    }
    
    print(Fore.YELLOW + "[*] Sending OTP request to Truecaller server...")
    try:
        response = requests.post(req_url, headers=headers, json=payload)
        
        # 1 means OTP sent via SMS, 2 means sent via Call
        if response.status_code == 200 and response.json().get('status') in [1, 2]:
            req_token = response.json().get('requestId')
            print(Fore.GREEN + "[+] OTP Sent Successfully to your number!")
        else:
            print(Fore.RED + f"[-] Failed to send OTP. Server responded: {response.text}")
            return
            
    except Exception as e:
        print(Fore.RED + f"[-] Error in Step 1: {e}")
        return

    # Step 2: Verifying OTP
    otp_code = input(Fore.YELLOW + "\nEnter the OTP received via SMS: ")
    print(Fore.YELLOW + "[*] Verifying OTP and extracting Bearer Token...")
    
    verify_url = "https://account-asia.truecaller.com/v1/verifyOnboardingOtp"
    verify_payload = {
        "countryCode": "PK",
        "dialingCode": 92,
        "phoneNumber": phone_number,
        "requestId": req_token,
        "token": otp_code
    }

    try:
        ver_res = requests.post(verify_url, headers=headers, json=verify_payload)
        
        if ver_res.status_code == 200 and 'installationId' in ver_res.json():
            # Truecaller token ko "installationId" kehta hai
            bearer_token = ver_res.json().get('installationId') 
            print(Fore.GREEN + f"[+] Token Extracted Successfully!\n")
            
            # Step 3: Saving to tokens.json automatically
            save_to_config(bearer_token)
        else:
            print(Fore.RED + f"[-] OTP Verification Failed: {ver_res.text}")
            
    except Exception as e:
        print(Fore.RED + f"[-] Error in Step 2: {e}")

def save_to_config(token):
    print(Fore.YELLOW + "[*] Patching token into tokens.json...")
    try:
        with open("tokens.json", "r") as file:
            data = json.load(file)
            
        data["truecaller"]["bearer_token"] = token
        
        with open("tokens.json", "w") as file:
            json.dump(data, file, indent=4)
            
        print(Fore.GREEN + "[+] System fully patched. Truecaller module is now weaponized.")
    except Exception as e:
        print(Fore.RED + f"[-] Error saving token: {e}")

if __name__ == "__main__":
    generate_token()