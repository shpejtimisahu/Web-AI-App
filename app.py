from flask import Flask, render_template,request, jsonify
import subprocess

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chat():
    user_msg = request.form.get("msg", "").strip()
    if not user_msg:
        return jsonify({"response": "Write something!"})

    try:
        result = subprocess.run(
            ["ollama", "run", "phi3"],
            input=user_msg,
            capture_output=True,
            text=True,
            timeout=240
        )

        response = result.stdout.strip()
        if not response:
            response = "Bot isn't responding."
        return jsonify({"response": response})

    except subprocess.TimeoutExpired:
        return jsonify({"response": "Try again..."})
    except Exception as e:
        return jsonify({"response": f"Wrong with: {str(e)}"})


if __name__ == "__main__":
    app.run(debug=True)


