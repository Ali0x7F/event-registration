from flask import Flask
import os, socket
 
app = Flask(__name__)
 
@app.route("/")
def home():
    model = os.environ.get("MODEL", "PaaS")
    return f"Salam! Mən <Rufat Salahov>. Model: {model}. Host: {socket.gethostname()}"
 
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
