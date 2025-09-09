from flask import Flask, render_template

app = Flask(__name__)

@app.route('/test')
def test():
    return "Test endpoint - nie działa"

