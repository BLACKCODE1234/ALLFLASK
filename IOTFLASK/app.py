from flask import Flask
from gpiozero import LED


buzzer = LED(17)


app = Flask(__name__)


@app.route('/')
def index():
    return "it's WORKS PERFECTLY FINE Now"

@app.route('/buzzer/on')
def buzzer_on():
    buzzer.on()
    return "buzzer on"

@app.route('/buzzer/off')
def buzzer_off():
    buzzer.off()
    return "buzzer off"


if __name__ == "__main__":
    app.run()