from flask import Flask, render_template, request, jsonify
import ollama
app = Flask(__name__)

# TinyLlama response
def chatbot_response(user_input):
    try:
        response = ollama.chat(
            model='tinyllama',
            messages=[{"role":"user","content":user_input}]
        )
        return response['message']['content']
    except Exception as e:
        return "Error: Unable to connect to Ollama. Make sure it is running."

# Home page
@app.route("/")
def home():
    return render_template("index.html")

# Chatbot API
@app.route("/get", methods=["POST"])
def get_bot_response():
    user_text = request.json["message"]
    return jsonify({"response": chatbot_response(user_text)})

if __name__ == "__main__":
    app.run(debug=True)
