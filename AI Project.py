import tkinter as tk
from tkinter import messagebox
import heapq
import matplotlib.pyplot as plt

class AOStar:
    def __init__(self):
        self.graph = {
            'Start': [['Humidity', 'Pressure'], ['Temperature', 'Wind']],
            'Humidity': [],
            'Pressure': [],
            'Temperature': [],
            'Wind': []
        }
        self.heuristic = {
            'Start': 10,
            'Humidity': 4,
            'Pressure': 3,
            'Temperature': 6,
            'Wind': 5
        }
        self.solution = {}

    def compute_cost(self, node):
        if not self.graph[node]:
            return self.heuristic[node]

        min_cost = float('inf')
        best_children = None

        for child_group in self.graph[node]:
            cost = sum(self.compute_cost(c) for c in child_group)
            if cost < min_cost:
                min_cost = cost
                best_children = child_group

        self.solution[node] = best_children
        return min_cost

    def run(self):
        total_cost = self.compute_cost('Start')
        return self.solution, total_cost


# ---------- A* Algorithm Implementation ----------
class AStar:
    def __init__(self):
        self.graph = {
            'Start': {'Rain Likely': 3, 'No Rain': 6},
            'Rain Likely': {'Low Pressure': 4},
            'Low Pressure': {},
            'No Rain': {}
        }
        self.h = {'Start': 6, 'Rain Likely': 2, 'Low Pressure': 1, 'No Rain': 7}

    def search(self, start, goal):
        open_list = []
        heapq.heappush(open_list, (0 + self.h[start], 0, start, [start]))
        closed = set()

        while open_list:
            f, g, node, path = heapq.heappop(open_list)
            if node == goal:
                return path, g
            if node in closed:
                continue
            closed.add(node)
            for neighbor, cost in self.graph.get(node, {}).items():
                if neighbor not in closed:
                    g_new = g + cost
                    f_new = g_new + self.h[neighbor]
                    heapq.heappush(open_list, (f_new, g_new, neighbor, path + [neighbor]))
        return None, float('inf')


def predict_rainfall(humidity, temp, wind, pressure):
    if humidity > 70 and pressure < 1000:
        return "🌧️ RAIN is likely (High Humidity & Low Pressure)."
    elif temp < 25 and wind > 20:
        return "🌦️ Possible light rain (Cool & Windy)."
    else:
        return "☀️ NO RAIN (Conditions are clear)."

def show_visualization(humidity, temp, wind, pressure):
    labels = ['Humidity', 'Temperature', 'Wind', 'Pressure']
    values = [humidity, temp, wind, pressure]
    colors = ['#3ba1c6', '#f39c12', '#27ae60', '#9b59b6']

    plt.figure(figsize=(6, 5))
    plt.pie(values, labels=labels, autopct='%1.1f%%', startangle=90, colors=colors, shadow=True)
    plt.title("Weather Parameters Distribution", fontsize=13)
    plt.tight_layout()
    plt.show()


def run_prediction():
    try:
        humidity = float(entry_humidity.get())
        temp = float(entry_temp.get())
        wind = float(entry_wind.get())
        pressure = float(entry_pressure.get())

        # Validate inputs
        if temp > 56.7 or temp < -10:
            messagebox.showerror("Invalid Temperature ⚠️",
                                 "Temperature must be between −10 °C and 56.7 °C.")
            return

        # Run AO* and A*
        ao = AOStar()
        ao_solution, ao_cost = ao.run()

        astar = AStar()
        path, total_cost = astar.search('Start', 'Low Pressure')

        # Prediction
        prediction = predict_rainfall(humidity, temp, wind, pressure)

        output_text.set(f"""
AO* Best Combination: {ao_solution['Start']}
AO* Cost: {ao_cost}
A* Path: {path}
A* Total Cost: {total_cost}

Prediction: {prediction}
""")

        show_visualization(humidity, temp, wind, pressure)

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numeric values.")


# ---------- GUI Design ----------
root = tk.Tk()
root.title("🌦️ Rainfall Prediction using A* and AO* Algorithms")
root.geometry("620x600")
root.config(bg="#eaf6fb")

# Header
tk.Label(
    root,
    text="🌦️ AI-Based Rainfall Prediction System",
    font=("Segoe UI", 18, "bold"),
    bg="#007acc",
    fg="white",
    pady=10
).pack(fill="x")

# Input Section Frame
frame = tk.LabelFrame(root, text="Enter Weather Parameters", font=("Segoe UI", 12, "bold"),
                      bg="#eaf6fb", fg="#004c80", padx=10, pady=10, labelanchor="n")
frame.pack(pady=15, padx=20, fill="x")

def add_field(row, label):
    tk.Label(frame, text=label, font=("Segoe UI", 11), bg="#eaf6fb").grid(row=row, column=0, sticky="w", pady=5)
    entry = tk.Entry(frame, width=12, font=("Segoe UI", 11))
    entry.grid(row=row, column=1, padx=10, pady=5)
    return entry

entry_humidity = add_field(0, "💧 Humidity (%) :")
entry_temp = add_field(1, "🌡️ Temperature (°C) :")
entry_wind = add_field(2, "🌬️ Wind Speed (km/h) :")
entry_pressure = add_field(3, "📉 Pressure (hPa) :")

entry_humidity.insert(0, "85")
entry_temp.insert(0, "22")
entry_wind.insert(0, "25")
entry_pressure.insert(0, "980")

tk.Label(
    root,
    text="(Valid temperature range: −10 °C to 56.7 °C)",
    font=("Segoe UI", 9, "italic"),
    bg="#eaf6fb",
    fg="gray"
).pack(pady=2)

# Predict Button
tk.Button(
    root,
    text="🔍 Predict Rainfall",
    command=run_prediction,
    bg="#007acc",
    fg="white",
    font=("Segoe UI", 13, "bold"),
    relief="flat",
    bd=0,
    padx=20,
    pady=5,
    cursor="hand2",
).pack(pady=12)

# Output Box
output_text = tk.StringVar()
tk.Label(root, text="Prediction Result:", font=("Segoe UI", 12, "bold"), bg="#eaf6fb", fg="#004c80").pack()
output_label = tk.Label(
    root,
    textvariable=output_text,
    bg="white",
    fg="#003366",
    justify="left",
    font=("Consolas", 11),
    width=68,
    height=10,
    anchor="nw",
    relief="solid",
    bd=1,
    padx=10,
    pady=5
)
output_label.pack(pady=8)

# Footer
tk.Label(
    root,
    text="Developed using Python 🐍 | Algorithms: A* & AO*",
    font=("Segoe UI", 9, "italic"),
    bg="#007acc",
    fg="white",
    pady=6
).pack(side="bottom", fill="x")

root.mainloop()
