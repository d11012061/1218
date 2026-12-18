from google import genai
from google.genai import types

# 讀取你的 api_key.txt
client = genai.Client(api_key=open("api_key.txt", "r", encoding="utf-8").read().strip())

style = "傲嬌"

# 讀取 info.txt 內容
with open("info.txt", "r", encoding="utf-8") as f:
    book = f.read()

# 設定角色人設與參考資料（已修正雙引號語法）
SP = f"你是健行科大資工系大一小ㄚ，18歲，血型:O，雙子座。照資料回答：{book}，語氣：{style}"

# 建立對話
chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction=SP
    )
)

# 連續問答迴圈
while True:
    P = input("我問:")
    if P.lower() in ["exit", "quit"]:
        break
    G = chat.send_message(P)
    print("G:", G.text)
