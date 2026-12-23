# 🤖 Ollama AI Chatbot using Python and Streamlit

## 📌 Project Description

This project is an AI-powered chatbot developed using Python, Ollama, and the Llama 3.2 language model.

The chatbot allows users to interact with a locally running Large Language Model (LLM) and receive AI-generated responses to their questions.

It provides a simple web-based interface using Streamlit, making it easy for users to communicate with AI.

## 🚀 Features

- AI-powered conversational chatbot.
- Uses the Llama 3.2 language model.
- Runs locally using Ollama.
- User-friendly interface built with Streamlit.
- Generates responses to user questions.
- Supports real-time interaction.
- Uses Ollama REST API for communication.

## 🛠️ Technologies Used

- Python
- Ollama
- Llama 3.2
- Streamlit
- Requests
- REST API

## 📂 Project Structure

```text
ollama-basic-chatbot/
│
├── app.py
├── api_chatbot.py
└── ollama_chatbot.py
```

## ⚙️ Installation and Setup

### Step 1: Install Python

Download Python from:

https://www.python.org/downloads/

### Step 2: Install Ollama

Download Ollama from:

https://ollama.com/download

### Step 3: Download the Llama 3.2 Model

```bash
ollama pull llama3.2
```

### Step 4: Install Required Python Packages

```bash
pip install ollama streamlit requests
```

### Step 5: Clone the Repository

```bash
git clone https://github.com/neelakantamradhika09-rgb/ollama-basic-chatbot.git
```

### Step 6: Open the Project Folder

```bash
cd ollama-basic-chatbot
```

## ▶️ How to Run the Project

### Run the Streamlit Chatbot

```bash
python -m streamlit run app.py
```

Open your browser and visit:

http://localhost:8501

### Run the Python Chatbot

```bash
python ollama_chatbot.py
```

### Run the API Chatbot

```bash
python api_chatbot.py
```

## 💡 Example Questions

- What is Artificial Intelligence?
- Explain Python programming.
- What is Machine Learning?
- Explain Deep Learning.
- Write a Python program to check palindrome.

## 🎯 Project Objective

The main objective of this project is to understand how locally hosted Large Language Models can be integrated with Python applications to build AI-powered chatbots.

## 👩‍💻 Author

**Radhika Neelakantam**

GitHub: https://github.com/neelakantamradhika09-rgb

## 📜 License

This project is created for educational and learning purposes.
