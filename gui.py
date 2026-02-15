import tkinter as tk
from model import predict_bmi_category

def calculate():
    weight = float(weight_entry.get())
    height = float(height_entry.get())
    bmi = weight / ((height/100)**2)
    category = predict_bmi_category(bmi)
    result_label.config(text=f"BMI: {bmi:.2f} - {category}")

root = tk.Tk()
root.title("Diet Recommendation System")

tk.Label(root, text="Weight (kg)").pack()
weight_entry = tk.Entry(root)
weight_entry.pack()

tk.Label(root, text="Height (cm)").pack()
height_entry = tk.Entry(root)
height_entry.pack()

tk.Button(root, text="Calculate", command=calculate).pack()

result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()
