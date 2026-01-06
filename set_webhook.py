import requests

TOKEN = "8290896596:AAGfLNkbdd7M9D9QvJd0g5d70S-KqbUUzHI"
# سيتم استبدال URL_HERE برابط الاستضافة الفعلي لاحقاً
WEBHOOK_URL = "URL_HERE" + "/" + TOKEN

def set_webhook():
    url = f"https://api.telegram.org/bot{TOKEN}/setWebhook?url={WEBHOOK_URL}"
    response = requests.get(url)
    print(response.json())

if __name__ == "__main__":
    set_webhook()
