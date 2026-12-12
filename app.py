from flask import Flask, render_template, request
from ai_generator import generate_content
from ppt_generator import create_ppt

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    topic = ""
    content = ""

    if request.method == "POST":

        topic = request.form.get("topic")

        content = generate_content(topic)

        if content:
            create_ppt(topic, content)
        else:
            content = "Gemini quota exceeded. Please try again later."

    return render_template(
        "index.html",
        topic=topic,
        content=content
    )

if __name__ == "__main__":
    app.run(debug=True)