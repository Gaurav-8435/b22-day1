from flask import Flask

app = Flask(__name__)


@app.get("/")
def home():
    return """
    <!doctype html>
    <html lang="en">
      <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Python Web App</title>
      </head>
      <body>
        <main>
          <h1>Hello from Python</h1>
          <p>Your Flask web app is running.</p>
        </main>
      </body>
    </html>
    """


@app.get("/health")
def health():
    return {"status": "ok"}
