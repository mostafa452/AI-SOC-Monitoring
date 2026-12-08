import json
import time
import urllib.request

LOG = "/var/ossec/logs/alerts/alerts.json"
URL = "http://127.0.0"

def analyze(alert):
    desc = alert.get("rule", {}).get("description", "")
    prompt = f"Analyze this alert briefly in 4 short bullet points and give 1 mitigation command: {desc}"
    data = json.dumps({
        "model": "llama32",
        "prompt": prompt,
        "stream": False,
        "options": {"num_predict": 200}
    }).encode()
    req = urllib.request.Request(URL, data=data, headers={"Content-Type": "application/json"})
    res = json.loads(urllib.request.urlopen(req).read().decode())
    return res["response"]

print("[*] AI SOC Monitoring Started...")
with open(LOG, "r") as f:
    f.seek(0, 2)
    while True:
        line = f.readline()
        if not line:
            time.sleep(1)
            continue
        try:
            alert = json.loads(line)
        except Exception:
            continue
        if alert.get("rule", {}).get("level", 0) >= 5 and "dpkg" not in alert["rule"]["description"]:
            print("\n[!] Alert:", alert["rule"]["description"])
            print(analyze(alert))
