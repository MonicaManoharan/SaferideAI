import requests

# Configure your Telegram bot
TELEGRAM_BOT_TOKEN = "YOUR_TELEGRAM_BOT_API_TOKEN"
TELEGRAM_CHAT_ID = "YOUR_TELEGRAM_CHAT_ID"  # can be a group ID or user ID

def send_alert(class_name, confidence):
    """
    Send a Telegram alert when 'Without Helmet' or 'Accident' is detected.
    """
    if class_name not in ["Without Helmet", "Accident"]:
        return  # Only alert for risky events

    message = f"🚨 ALERT: {class_name} detected!\nConfidence: {confidence:.2f}\nImmediate action required!"

    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {"chat_id": TELEGRAM_CHAT_ID, "text": message}

    try:
        response = requests.post(url, data=payload)
        if response.status_code == 200:
            print(f"✅ Alert sent to Telegram: {message}")
        else:
            print(f"⚠️ Failed to send alert. Status: {response.status_code}")
    except Exception as e:
        print(f"❌ Error sending Telegram alert: {e}")
