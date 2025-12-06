from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

@app.route("/slack/events", methods=["POST"])
def slack_events():
    data = request.json
    
    if "challenge" in data:
        return jsonify({"challenge": data["challenge"]})
    
    if request.headers.get("X-Slack-Retry-Num"):
        return jsonify({"status": "ok"})
    
    if "event" in data:
        event = data["event"]
        
        if event.get("bot_id"):
            return jsonify({"status": "ok"})
        
        if event.get("type") in ["app_mention", "message"]:
            msg = event.get("text", "")
            msg = msg.split("> ")[-1] if "> " in msg else msg
            
            try:
                langflow_url = os.getenv("LANGFLOW_API_URL")
                if langflow_url:
                    requests.post(langflow_url, json={"input_value": msg}, timeout=30)
            except Exception as e:
                print(f"Error: {e}")
    
    return jsonify({"status": "ok"})

@app.route("/")
def home():
    return "Bot is running!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 10000)))
```

**Commit:** Click "Commit new file" (green button at bottom)

---

## Step 3: Create `requirements.txt`

1. Click **"Add file"** → **"Create new file"** (top right)

**File name:** Type `requirements.txt`

**File content:**
```
flask==3.0.0
requests==2.31.0
gunicorn==21.2.0
