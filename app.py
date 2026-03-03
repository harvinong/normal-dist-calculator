from flask import Flask, render_template

server: Flask = Flask(__name__)

# Routes
@server.get("/")
def home():
    return render_template("home.html")

if __name__ == "__main__":
    # Run development
    server.run(debug=True)