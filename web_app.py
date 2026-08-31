from flask import Flask, render_template_string, request, jsonify
import datetime
import webbrowser
import subprocess
import os
import urllib.parse

app = Flask(__name__)


# =========================
# ABRARAI BRAIN
# =========================

def get_response(message):

    message = message.lower().strip()

    # Basic Chat
    if message in ["hello", "hi", "hey", "hii"]:
        return "Hello sir! 👋 How can I help you?"

    if "your name" in message or "who are you" in message:
        return "I am AbrarAI, your personal assistant. 🤖"

    if "my name" in message:
        return "Your name is Abrar, sir."

    if "how are you" in message:
        return "I'm doing great, sir! 🤖"

    if "thank you" in message or "thanks" in message:
        return "You're welcome, sir! 😊"

    # Time
    if "time" in message:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        return f"Sir, the current time is {current_time} ⏰"

    # Date
    if "date" in message or "today" in message:
        current_date = datetime.datetime.now().strftime("%d %B %Y")
        return f"Today is {current_date} 📅"

    # Google
    if (
        "open google" in message
        or "google kholo" in message
        or "google open karo" in message
    ):
        webbrowser.open("https://www.google.com")
        return "Opening Google, sir. 🌐"

    # YouTube
    if (
        "open youtube" in message
        or "youtube kholo" in message
        or "youtube chalao" in message
    ):
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube, sir. ▶️"

    # WhatsApp
    if (
        "open whatsapp" in message
        or "whatsapp kholo" in message
    ):
        webbrowser.open("https://web.whatsapp.com")
        return "Opening WhatsApp, sir. 💬"

    # Gmail
    if (
        "open gmail" in message
        or "gmail kholo" in message
    ):
        webbrowser.open("https://mail.google.com")
        return "Opening Gmail, sir. 📧"

    # Instagram
    if (
        "open instagram" in message
        or "instagram kholo" in message
    ):
        webbrowser.open("https://www.instagram.com")
        return "Opening Instagram, sir. 📸"

    # Search
    if message.startswith("search "):

        query = message[7:].strip()

        if query:
            url = (
                "https://www.google.com/search?q="
                + urllib.parse.quote_plus(query)
            )

            webbrowser.open(url)

            return f"Searching Google for: {query} 🔎"

    # Calculator
    if "calculator" in message or "calc" in message:

        try:
            subprocess.Popen("calc.exe")
            return "Opening Calculator, sir. 🧮"
        except:
            return "I couldn't open Calculator."

    # Notepad
    if "notepad" in message:

        try:
            subprocess.Popen("notepad.exe")
            return "Opening Notepad, sir. 📝"
        except:
            return "I couldn't open Notepad."

    # Paint
    if "paint" in message:

        try:
            subprocess.Popen("mspaint.exe")
            return "Opening Paint, sir. 🎨"
        except:
            return "I couldn't open Paint."

    # File Explorer
    if (
        "file explorer" in message
        or "open explorer" in message
    ):

        try:
            subprocess.Popen("explorer.exe")
            return "Opening File Explorer, sir. 📁"
        except:
            return "I couldn't open File Explorer."

    # VS Code
    if (
        "open vs code" in message
        or "open vscode" in message
    ):

        try:
            os.system("code")
            return "Opening VS Code, sir. 💻"
        except:
            return "I couldn't open VS Code."

    # Unknown
    return "I don't understand that command yet, sir. 😅"


# =========================
# WEB PAGE
# =========================

HTML = """
<!DOCTYPE html>

<html>

<head>

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>AbrarAI</title>

<style>

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: #f5f5f5;
    height: 100vh;
}

.container {
    display: flex;
    height: 100vh;
}

.sidebar {
    width: 230px;
    background: #171717;
    color: white;
    padding: 20px;
}

.logo {
    font-size: 24px;
    font-weight: bold;
    margin-bottom: 30px;
}

.side-button {
    width: 100%;
    padding: 12px;
    margin-bottom: 10px;
    border: none;
    border-radius: 8px;
    background: #2d2d2d;
    color: white;
    cursor: pointer;
}

.side-button:hover {
    background: #444;
}

.main {
    flex: 1;
    display: flex;
    flex-direction: column;
}

.header {
    padding: 18px 25px;
    background: white;
    border-bottom: 1px solid #ddd;
    font-size: 20px;
    font-weight: bold;
}

.chat {
    flex: 1;
    padding: 25px;
    overflow-y: auto;
}

.message {
    max-width: 75%;
    padding: 12px 16px;
    margin-bottom: 15px;
    border-radius: 12px;
    line-height: 1.5;
}

.user {
    background: #dbeafe;
    margin-left: auto;
}

.ai {
    background: white;
    border: 1px solid #ddd;
}

.input-area {
    display: flex;
    padding: 15px;
    background: white;
    border-top: 1px solid #ddd;
}

.input-box {
    flex: 1;
    padding: 14px;
    border: 1px solid #ccc;
    border-radius: 10px;
    font-size: 16px;
    outline: none;
}

.send {
    margin-left: 10px;
    padding: 14px 22px;
    border: none;
    border-radius: 10px;
    background: #111827;
    color: white;
    cursor: pointer;
}

.send:hover {
    background: #333;
}

@media(max-width: 700px) {

    .sidebar {
        display: none;
    }

    .message {
        max-width: 90%;
    }

    .header {
        text-align: center;
    }

}

</style>

</head>


<body>


<div class="container">


<div class="sidebar">

<div class="logo">
🤖 AbrarAI
</div>

<button class="side-button" onclick="newChat()">
＋ New Chat
</button>

<button class="side-button" onclick="clearChat()">
🗑 Clear Chat
</button>

</div>


<div class="main">


<div class="header">
AbrarAI Assistant
</div>


<div class="chat" id="chat">

<div class="message ai">
Hello sir! 👋<br>
I'm AbrarAI. How can I help you?
</div>

</div>


<div class="input-area">

<input
id="message"
class="input-box"
placeholder="Message AbrarAI..."
autocomplete="off"
>

<button
class="send"
onclick="sendMessage()">
Send
</button>

</div>


</div>


</div>


<script>


async function sendMessage() {

    const input = document.getElementById("message");

    const message = input.value.trim();

    if (!message) {
        return;
    }


    const chat = document.getElementById("chat");


    // User message

    const userMessage = document.createElement("div");

    userMessage.className = "message user";

    userMessage.innerText = message;

    chat.appendChild(userMessage);


    input.value = "";


    // Send to Python

    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })

        });


        const data = await response.json();


        const aiMessage = document.createElement("div");

        aiMessage.className = "message ai";

        aiMessage.innerText = data.response;

        chat.appendChild(aiMessage);


        chat.scrollTop = chat.scrollHeight;


    } catch (error) {

        const aiMessage = document.createElement("div");

        aiMessage.className = "message ai";

        aiMessage.innerText =
            "Something went wrong, sir.";

        chat.appendChild(aiMessage);

    }

}


document
.getElementById("message")
.addEventListener("keypress", function(event) {

    if (event.key === "Enter") {

        sendMessage();

    }

});


function newChat() {

    document.getElementById("chat").innerHTML = `

        <div class="message ai">
        New chat started. 👋
        </div>

    `;

}


function clearChat() {

    document.getElementById("chat").innerHTML = "";

}


</script>


</body>

</html>
"""


# =========================
# HOME
# =========================

@app.route("/")
def home():

    return render_template_string(HTML)


# =========================
# CHAT API
# =========================

@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    message = data.get("message", "")

    response = get_response(message)

    return jsonify({
        "response": response
    })


# =========================
# START SERVER
# =========================

if __name__ == "__main__":

    print("")
    print("=================================")
    print("       🤖 AbrarAI Web Started")
    print("=================================")
    print("")
    print("Open this in your browser:")
    print("http://127.0.0.1:5000")
    print("")

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )