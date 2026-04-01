import requests, time
V
VT_API_KEY = "50a51c47fee58dd7915a7cdf8e538163bc64016ec2345a56e8f099e990aaa8dd"
VT_URL = "https://www.virustotal.com/api/v3/urls"

headers = {"x-apikey": VT_API_KEY}

def check_url(url):
    response = requests.post(VT_URL, headers=headers, data={"url": url})
    if response.status_code == 200:
        analysis_id = response.json()["data"]["id"]
        time.sleep(3)
        result = requests.get(f"https://www.virustotal.com/api/v3/analyses/{analysis_id}", headers=headers).json()
        stats = result["data"]["attributes"]["stats"]
        if stats["malicious"] > 0:
            return "❌ MALICIOUS"
        elif stats["suspicious"] > 0:
            return "⚠️ SUSPICIOUS"
        else:
            return "✅ SAFE"
    else:
        return "Error: " + response.text
