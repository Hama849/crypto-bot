from dotenv import load_dotenv
load_dotenv()
import os
import requests
from linebot import LineBotApi
from linebot.models import TextSendMessage

# 1. ดึง Token และ User ID จากระบบ
LINE_TOKEN = os.getenv("LINE_TOKEN")
USER_ID = os.getenv("USER_ID")

# 2. ฟังก์ชันดึงราคา (ตัวอย่างใช้ Bitcoin)
def get_price():
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
    response = requests.get(url).json()
    price = response['bitcoin']['usd']
    return price

# 3. ส่งข้อความ
line_bot_api = LineBotApi(LINE_TOKEN)
price = get_price()
message = f"ราคา Bitcoin วันนี้คือ {price} USD"

line_bot_api.push_message(USER_ID, TextSendMessage(text=message))
print("ส่งข้อความสำเร็จ!")