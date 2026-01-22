from flask import Flask, render_template_string
import RPi.GPIO as GPIO

# GPIO setup
GPIO.setmode(GPIO.BCM)
RED = 13
YELLOW = 19
GREEN = 26

GPIO.setup(RED, GPIO.OUT)
GPIO.setup(YELLOW, GPIO.OUT)
GPIO.setup(GREEN, GPIO.OUT)

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Raspberry Pi LED Control</title>
    <style>
        body { font-family: Arial; text-align: center; margin-top: 50px; }
        button { font-size: 20px; padding: 10px 20px; margin: 10px; }
    </style>
</head>
<body>
    <h1>LED Control</h1>
    <a href="/red/on"><button style="background:red;color:white;">Red ON</button></a>
    <a href="/red/off"><button>Red OFF</button></a><br>

    <a href="/yellow/on"><button style="background:gold;">Yellow ON</button></a>
    <a href="/yellow/off"><button>Yellow OFF</button></a><br>

    <a href="/green/on"><button style="background:green;color:white;">Green ON</button></a>
    <a href="/green/off"><button>Green OFF</button></a>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML)

@app.route("/red/<state>")
def red(state):
    GPIO.output(RED, GPIO.HIGH if state == "on" else GPIO.LOW)
    return index()

@app.route("/yellow/<state>")
def yellow(state):
    GPIO.output(YELLOW, GPIO.HIGH if state == "on" else GPIO.LOW)
    return index()

@app.route("/green/<state>")
def green(state):
    GPIO.output(GREEN, GPIO.HIGH if state == "on" else GPIO.LOW)
    return index()

if __name__ == "__main__":
    try:
        app.run(host="0.0.0.0", port=5000)
    finally:
        GPIO.cleanup()

