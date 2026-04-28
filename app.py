from flask import Flask, request

app = Flask(__name__)
led_state = "OFF"

@app.route('/')
def home():
    return "Server Running"

@app.route('/api/set_led')
def set_led():
    global led_state
    led_state = request.args.get('state')
    return "OK"

@app.route('/api/get_led')
def get_led():
    return led_state

if __name__ == '__main__':
    app.run(debug=True)