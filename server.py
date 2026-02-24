from flask import Flask, render_template

server_app = Flask(__name__)

@server_app.route('/')
def home():
    return render_template('index.html')

@server_app.route('/upload')
def upload_page():
    return render_template('upload.html')

if __name__ == '__main__':
    server_app.run(debug=True, port=5001)