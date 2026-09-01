from flask import Flask, render_template_string, request, jsonify
import datetime
import urllib.parse

app = Flask(__name__)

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
        }

        .app {
            height: 100vh;
            display: flex;
            flex-direction: column;
        }

        .header {
            background: #111827;
            color: white;
            padding: 18px;
            text-align: center;
            font-size: 22px;
            font-weight: bold;
        }

        .chat {
            flex: 1;
            padding: 20px;
            overflow-y: auto;
        }

        .message {
            max-width: 80%;
            padding: 12px 16px;
            margin-bottom: 12px;
            border-radius: 14px;
            line-height: 1.5;
            word-wrap: break-word;
        }

        .ai {
            background: white;
            border: 1px solid #ddd;
        }

        .user {
            background: #dbeafe;
            margin-left: auto;
        }

        .input-area {
            display: flex;
            padding: 12px;
            background: white;
            border-top: 1px solid #ddd;
        }

        input {
            flex: 1;
            padding: 14px;
            border: 1px solid #ccc;
            border-radius: 10px;
            font-size: 16px;
            outline: none;
        }

        button {
            margin-left: 8px;
            padding: 14px 20px;
            border: none;
            border-radius: 10px;
            background: #111827;
            color: white;
            font-size: 16px;
            cursor: pointer;
        }

        button:hover {
            background: #374151;
        }

        @media (max-width: 600px) {
            .message {
                max-width: 90%;
            }

            .header {
                font-size: 20px;
            }
        }
    </style>
</head>

<body>

<div class="app">

    <div class="header">
        🤖 AbrarAI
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
            placeholder="Message AbrarAI..."
            autocomplete="off"
        >

        <button onclick="sendMessage()">
            Send
        </button>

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

    const userMessage = document.createElement("div");
    userMessage.className = "message user";
    userMessage.innerText = message;

    chat.appendChild(userMessage);

    input.value = "";

    chat.scrollTop = chat.scrollHeight;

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
            "Sorry sir, something went wrong.";

        chat.appendChild(aiMessage);
    }
}


document.getElementById("message").addEventListener(
    "keypress",
    function(event) {

        if (event.key === "Enter") {
            sendMessage();
        }

    }
);

</script>

</body>
</html>
"""


def get_response(message):

    message = message.lower().strip()

    if message in ["hello", "hi", "hey", "hii", "hello abrarai"]:
        return "Hello sir! 👋 How can I help you?"

    if "your name" in message or "who are you" in message:
        return "I am AbrarAI, your personal assistant. 🤖"

    if "my name" in message:
        return "Your name is Abrar, sir. 😊"

    if "how are you" in message:
        return "I'm doing great, sir! 🤖"

    if "thank" in message:
        return "You're welcome, sir! 😊"

    if "time" in message:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        return f"Sir, the current time is {current_time}. ⏰"

    if "date" in message or "today" in message:
        current_date = datetime.datetime.now().strftime("%d %B %Y")
        return f"Today is {current_date}. 📅"

    if "python" in message:
        return "Python is a simple and powerful programming language. 🐍"

    if "html" in message:
        return "HTML is used to create the structure of web pages. 🌐"

    if "css" in message:
        return "CSS is used to style and design web pages. 🎨"

    if "javascript" in message:
        return "JavaScript makes websites interactive and dynamic. ⚡"

    if message.startswith("search "):

        query = message[7:].strip()

        if query:
            url = (
                "https://www.google.com/search?q="
                + urllib.parse.quote_plus(query)
            )

            return f"Search this on Google: {url}"

    return (
        "I'm still learning, sir. 😅 "
        "Try asking me about Python, HTML, CSS, JavaScript, "
        "time, date, or say hello."
    )


@app.route("/")
def home():
    return render_template_string(HTML)


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    if not data:
        return jsonify({
            "response": "Please type a message, sir."
        })

    message = data.get("message", "")

    response = get_response(message)

    return jsonify({
        "response": response
    })


if __name__ == "__main__":

    print("")
    print("=================================")
    print("       🤖 AbrarAI Web Started")
    print("=================================")
    print("")

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )