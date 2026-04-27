from flask import Flask, request, jsonify, render_template_string
import os
import json
import random

app = Flask(__name__)

# =====================
# 🧠 MEMORY / BRAIN
# =====================
if os.path.exists("jamnet_db.json"):
    with open("jamnet_db.json", "r") as f:
        brain = json.load(f)
else:
    brain = {}

memory = {}

def save_brain():
    with open("jamnet_db.json", "w") as f:
        json.dump(brain, f)

# =====================
# 🎨 STABLE CHAT UI
# =====================
HTML = """
<!DOCTYPE html>
<html>
<head>
<title>JamNet AI</title>

<style>
body {
    margin: 0;
    font-family: Arial;
    background: #0b1220;
    color: white;
}

/* container */
.wrapper {
    max-width: 600px;
    margin: auto;
    height: 100vh;
    display: flex;
    flex-direction: column;
}

/* header */
header {
    padding: 15px;
    background: #111827;
    text-align: center;
    font-weight: bold;
}

/* chat box */
#chat {
    flex: 1;
    overflow-y: auto;
    padding: 15px;
}

/* messages */
.msg {
    padding: 10px;
    margin: 8px 0;
    border-radius: 10px;
    max-width: 80%;
    word-wrap: break-word;
}

.me {
    background: #2563eb;
    margin-left: auto;
}

.ai {
    background: #1f2937;
}

/* input area */
.input-box {
    display: flex;
    padding: 10px;
    background: #111827;
}

input {
    flex: 1;
    padding: 10px;
    border: none;
    border-radius: 8px;
    outline: none;
}

button {
    margin-left: 10px;
    padding: 10px 15px;
    border: none;
    background: #3b82f6;
    color: white;
    border-radius: 8px;
}
</style>

</head>

<body>

<div class="wrapper">

<header>🤖 JamNet AI</header>

<div id="chat"></div>

<div class="input-box">
<input id="msg" placeholder="Type message...">
<button onclick="send()">Send</button>
</div>

</div>

<script>
async function send(){
    let msg = document.getElementById("msg").value;
    if(!msg) return;

    let chat = document.getElementById("chat");

    chat.innerHTML += "<div class='msg me'>You: " + msg + "</div>";

    let res = await fetch("/chat", {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify({message: msg})
    });

    let data = await res.json();

    chat.innerHTML += "<div class='msg ai'>JamNet: " + data.reply + "</div>";

    document.getElementById("msg").value = "";

    chat.scrollTop = chat.scrollHeight;
}
</script>

</body>
</html>
"""

# =====================
# 🌐 HOME
# =====================
@app.route("/")
def home():
    return render_template_string(HTML)

# =====================
# 🤖 CHAT ENGINE
# =====================
@app.route("/chat", methods=["POST"])
def chat():
    user = request.json.get("message", "").lower()
    words = user.split()

    # 🧠 memory
    if "my name is" in user:
        name = user.split("my name is")[-1].strip()
        memory["name"] = name
        return jsonify({"reply": f"Nice to meet you {name} 😎"})

    if "what is my name" in user:
        return jsonify({"reply": memory.get("name", "I don't know yet 😅")})

    # 🧠 learning (light + stable)
    if len(words) >= 2:
        key = " ".join(words[:2])

        if key not in brain:
            brain[key] = []

        if len(brain[key]) < 30:
            brain[key].append(user)

    save_brain()

    # 🤖 response
    if brain:
        key = random.choice(list(brain.keys()))
        reply = random.choice(brain[key])
        return jsonify({"reply": "JamNet: " + reply})

    return jsonify({"reply": "JamNet: teach me more 😅"})

# =====================
# 🚀 RUN
# =====================
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
