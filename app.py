from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "hardik ka dog is joy  🚀"

if __name__ == "__main__":
    app.run()