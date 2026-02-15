from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    bmi = None
    category = None
    color = None
    result = None
    diet_plan = []

    if request.method == "POST":
        weight = float(request.form["weight"])
        height = float(request.form["height"])

        bmi = round(weight / ((height / 100) ** 2), 2)

        if bmi < 18.5:
            category = "Underweight"
            color = "blue"
        elif bmi < 25:
            category = "Normal"
            color = "green"
        elif bmi < 30:
            category = "Overweight"
            color = "orange"
        else:
            category = "Obese"
            color = "red"

        result = f"Your BMI is {bmi} ({category})"

        # Load CSV safely
        df = pd.read_csv("diet_data.csv")
        diet_plan = df.to_dict(orient="records")

    return render_template(
        "index.html",
        bmi=bmi,
        result=result,
        color=color,
        diet_plan=diet_plan
    )

if __name__ == "__main__":
    app.run(debug=True)
