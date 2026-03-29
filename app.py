from flask import Flask, request, jsonify
from inference import predict

app = Flask(__name__)

@app.route("/")
def home():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>NLP Chatbot</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { font-family: 'Segoe UI', sans-serif; background: #1a1a2e; color: #eee; display: flex; justify-content: center; align-items: center; height: 100vh; }
            .chat-container { width: 420px; background: #16213e; border-radius: 16px; box-shadow: 0 8px 32px rgba(0,0,0,0.4); overflow: hidden; display: flex; flex-direction: column; height: 600px; }
            .chat-header { background: linear-gradient(135deg, #0f3460, #533483); padding: 20px; text-align: center; font-size: 1.2em; font-weight: bold; }
            .chat-messages { flex: 1; padding: 16px; overflow-y: auto; display: flex; flex-direction: column; gap: 10px; }
            .msg { padding: 10px 14px; border-radius: 12px; max-width: 80%; word-wrap: break-word; font-size: 0.95em; }
            .msg.user { background: #533483; align-self: flex-end; }
            .msg.bot { background: #0f3460; align-self: flex-start; }
            .msg .intent-tag { font-size: 0.75em; opacity: 0.7; margin-top: 4px; }
            .chat-input { display: flex; padding: 12px; gap: 8px; background: #0f3460; }
            .chat-input input { flex: 1; padding: 10px 14px; border: none; border-radius: 8px; background: #1a1a2e; color: #eee; font-size: 0.95em; outline: none; }
            .chat-input button { padding: 10px 20px; border: none; border-radius: 8px; background: #533483; color: #fff; cursor: pointer; font-weight: bold; }
            .chat-input button:hover { background: #6a42a0; }
        </style>
    </head>
    <body>
        <div class="chat-container">
            <div class="chat-header">🤖 NLP Chatbot</div>
            <div class="chat-messages" id="messages">
                <div class="msg bot">Hi! Send me a message and I'll detect your intent.</div>
            </div>
            <div class="chat-input">
                <input type="text" id="userInput" placeholder="Type a message..." onkeypress="if(event.key==='Enter')sendMsg()">
                <button onclick="sendMsg()">Send</button>
            </div>
        </div>
        <script>
            async function sendMsg() {
                const input = document.getElementById('userInput');
                const text = input.value.trim();
                if (!text) return;
                input.value = '';
                const msgs = document.getElementById('messages');
                msgs.innerHTML += `<div class="msg user">${text}</div>`;
                msgs.scrollTop = msgs.scrollHeight;
                try {
                    const res = await fetch('/chat', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({message: text})
                    });
                    const data = await res.json();
                    msgs.innerHTML += `<div class="msg bot">${data.response}<div class="intent-tag">Intent: ${data.intent}</div></div>`;
                } catch(e) {
                    msgs.innerHTML += `<div class="msg bot">Error connecting to server.</div>`;
                }
                msgs.scrollTop = msgs.scrollHeight;
            }
        </script>
    </body>
    </html>
    '''

@app.route("/chat", methods=["POST"])
def chat():

    message = request.json["message"]

    intent, response = predict(message)

    return jsonify({
        "intent": intent,
        "response": response
    })

if __name__ == "__main__":
    print("Starting Flask chatbot server...")
    app.run(host="0.0.0.0", port=5000, debug=True)