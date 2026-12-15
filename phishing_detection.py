import requests
import base64
import re
 
def check_url_virustotal(email_body):
    api_key = "0b5128d8f2a54f8c8eba0bbec2ab695c0fa72fdc4e794525188abb385b8e2bf4"
 
    urls = re.findall(r'https?://[^\s]+', email_body)
 
    for url in urls:
        url_id = base64.urlsafe_b64encode(
            url.encode()
        ).decode().strip("=")
 
        headers = {"x-apikey": api_key}
 
        response = requests.get(
            f"https://www.virustotal.com/api/v3/urls/{url_id}",
            headers=headers
        )
 
        if response.status_code == 200:
            result = response.json()
 
            print("VirusTotal Analysis Result:")
            print(result)
 
            malicious_count = (
                result.get("data", {})
                .get("attributes", {})
                .get("last_analysis_stats", {})
                .get("malicious", 0)
            )
 
            if malicious_count > 0:
                return True
 
    return False
