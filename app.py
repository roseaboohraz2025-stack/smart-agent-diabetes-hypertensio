from flask import Flask,send_file
app = Flask("app")
@app.route("/")
def home():
  return send_file("OpenAI.json")
