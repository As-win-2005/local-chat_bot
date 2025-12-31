import google.generativeai as genai

# configuration section
genai.configure(api_key="AIzaSyCkLKBxGiDLbRM195vm1OL-WUXzQAmK874")

apple = genai.GenerativeModel("gemini-2.5-flash")

chat = apple.start_chat(history=[])

print("Hi, I'm Apple the chatbot")

while True:
    user_input = input("User: ")
    if user_input.lower() == "bye":
        break
    response = chat.send_message(user_input)
    print("Apple:", response.text)
