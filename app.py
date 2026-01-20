from flask import Flask, render_template, request, jsonify
import subprocess

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/polish", methods=["POST"])
def polish_email():
    data = request.json
    message = data.get("message", "")

    prompt = f"Rewrite this email to be clear, polite, and professional:\n\n{message}"

    try:
        # Fixed: pass prompt as positional argument
        result = subprocess.run(
            ["ollama", "run", "phi3:mini", prompt],
            capture_output=True, text=True, check=True
        )

        polished = result.stdout.strip()
        if not polished:
            polished = "Error: Empty response from Ollama."

    except subprocess.CalledProcessError as e:
        polished = f"Error: Could not generate response. ({e.stderr.strip()})"

    return jsonify({"polished": polished})

if __name__ == "__main__":
    app.run(debug=True)
