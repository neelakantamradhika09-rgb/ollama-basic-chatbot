import requests

url = "http://localhost:11434/api/generate"

print("===== LOCAL AI CHATBOT =====")

while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    data = {
        "model": "llama3.2",
        "prompt": question,
        "stream": False
    }

    response = requests.post(url, json=data)

    result = response.json()

    print("\nAI:", result["response"])