import requests
import base64
import re

def check_url_virustotal(email_body):
    api_key = "YOUR_API_KEY"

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

            malicious_count = (
                result.get("data", {})
                .get("attributes", {})
                .get("last_analysis_stats", {})
                .get("malicious", 0)
            )

            print(f"Malicious detections: {malicious_count}")

            if malicious_count >= 3:
                return True

    return False
