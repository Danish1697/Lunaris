import os
from flask import Flask, render_template_string, request
from predict import predict_disease  

app = Flask(__name__)

with open("index.html", "r", encoding="utf-8") as f:
    index_html = f.read()
with open("style.css", "r", encoding="utf-8") as f:
    style_css = f.read()

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    confidence = None
    error = None

    if request.method == "POST":
        if "file" not in request.files:
            error = "No file uploaded."
        else:
            file = request.files["file"]
            if file.filename == "":
                error = "No file selected."
            else:
                try:
                    prediction, confidence = predict_disease(file)
                    confidence = round(confidence * 10, 2)  
                except Exception as e:
                    error = f"Prediction failed: {str(e)}"

    rendered_html = index_html.replace("/*STYLE_CSS*/", style_css)
    return render_template_string(
        rendered_html,
        prediction=prediction,
        confidence=confidence,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)
