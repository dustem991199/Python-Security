import os
import requests
import ipaddress

key_path = os.path.join(os.path.expanduser("~"), "Documents", "abuse_api_key.txt")

with open(key_path, "r") as key_file:
  API_KEY = key_file.read().strip()

URL = "https://api.abuseipdb.com/api/v2/check"


headers = {
    "Accept": "Application/json",
    "Key": API_KEY
}

def check_ip(ip_address):
    params = {
        "ipAddress": ip_address,
        "maxAgeInDays": 90
    }

    response = requests.get(URL,headers=headers, params=params)


    if ipaddress.ip_address(clean_ip).is_private:
        print(f"[SKIPPED] {clean_ip} | Internal/Private IP")
    
    elif response.status_code == 200:

        data = response.json()["data"]

        score = data["abuseConfidenceScore"]

        country = data["countryCode"]

        isp = data["isp"]

        reports = data["totalReports"]

        status = "HIGH RISK" if score >= 50 else "CLEAN / LOW"

        print(f"[{status}] {ip_address} | Score: {score}% | Reports: {reports} | Country: {country} | ISP: {isp}")

    else:
        print(f"[ERROR] Failed to check {ip_address} (Status Code: {response.status_code})")


with open("ips.txt", "r") as file:
    for line in file:
        clean_ip = line.strip()
        if clean_ip:
            check_ip(clean_ip)