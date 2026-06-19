import requests
import schedule
import time

WEBHOOK_URL = "https://discord.com/api/webhooks/1517542030060949597/jFnOygiTr_yX7DS-yLdZ7VEVrdrz-p0vN_8O1LpVZM1rsn69sOqaH63Dqp5yKHh-kUP0"

def send_message():
    requests.post(
        WEBHOOK_URL,
        json={"content": "Siema"}
    )

# Codziennie o 20:50
schedule.every().day.at("20:50").do(send_message)

while True:
    schedule.run_pending()
    time.sleep(30)
