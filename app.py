from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
      <head>
        <body>
           <h1>helllo world</h1>
        <body>
    <html>"""

if __name__ == '__main__':
    app.run(debug=True)
