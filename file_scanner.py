import os, requests, time

VT_API_KEY = "50a51c47fee58dd7915a7cdf8e538163bc64016ec2345a56e8f099e990aaa8dd"
VT_FILE = "https://www.virustotal.com/api/v3/files"
headers = {"x-apikey": VT_API_KEY}

def check_file(file_path):
    if not os.path.exists(file_path):
        return "⚠️ File not found"
    files = {"file": open(file_path, "rb")}
    response = requests.post(VT_FILE, headers=headers, files=files)
    files["file"].close()
    if response.status_code == 200:
        analysis_id = response.json()["data"]["id"]
        time.sleep(5)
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
