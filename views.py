from django.shortcuts import render

def index(request):
    bmi = None
    category = None
    color = None
    diet_plan = None

    if request.method == "POST":
        weight = float(request.POST.get("weight"))
        height = float(request.POST.get("height")) / 100

        bmi = round(weight / (height ** 2), 2)

        # BMI Category
        if bmi < 18.5:
            category = "Underweight"
            color = "#f39c12"
            diet_plan = [
                {"Food": "Milk", "Calories": 150, "Protein": "8g", "Carbs": "12g", "Fat": "8g"},
                {"Food": "Banana", "Calories": 100, "Protein": "1g", "Carbs": "27g", "Fat": "0g"},
            ]
        elif 18.5 <= bmi < 24.9:
            category = "Normal"
            color = "#2ecc71"
            diet_plan = [
                {"Food": "Rice", "Calories": 200, "Protein": "4g", "Carbs": "45g", "Fat": "1g"},
                {"Food": "Chicken", "Calories": 250, "Protein": "25g", "Carbs": "0g", "Fat": "5g"},
            ]
        elif 25 <= bmi < 29.9:
            category = "Overweight"
            color = "#e67e22"
            diet_plan = [
                {"Food": "Oats", "Calories": 150, "Protein": "5g", "Carbs": "27g", "Fat": "3g"},
                {"Food": "Boiled Egg", "Calories": 70, "Protein": "6g", "Carbs": "1g", "Fat": "5g"},
            ]
        else:
            category = "Obese"
            color = "#e74c3c"
            diet_plan = [
                {"Food": "Salad", "Calories": 100, "Protein": "2g", "Carbs": "10g", "Fat": "1g"},
                {"Food": "Grilled Fish", "Calories": 200, "Protein": "22g", "Carbs": "0g", "Fat": "8g"},
            ]

    return render(request, "index.html", {
        "bmi": bmi,
        "category": category,
        "color": color,
        "diet_plan": diet_plan
    })
