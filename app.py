from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "سلام وحید! این اولین اپ Flask ماست 🚀"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

