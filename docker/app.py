from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>GitHub Actions CI/CD Pipeline</h1>
    <h2>Docker Container Deployment Successful!</h2>
    <p>Application running successfully.</p>
    """

@app.route("/health")
def health():
    return "Application is Healthy", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)