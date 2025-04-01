import tkinter as tk
from tkinter import filedialog, ttk

def run_algorithm():
    algorithm = algorithm_var.get()
    data_file = data_file_entry.get()

    # Placeholder for running the algorithms
    print(f"Running {algorithm} on {data_file}")

    if algorithm == "Tabu Search":
        max_iterations = int(tabu_iterations_entry.get())
        tabu_size = int(tabu_size_entry.get())
        print(f"Tabu Search params: iterations={max_iterations}, size={tabu_size}")

    elif algorithm == "Local Search":
        local_iterations = int(local_iterations_entry.get())
        print(f"Local Search params: iterations={local_iterations}")

    elif algorithm == "Iterated Local Search":
        ils_iterations = int(ils_iterations_entry.get())
        ils_perturbation = int(ils_perturbation_entry.get())
        print(f"ILS params: iterations={ils_iterations}, perturbation={ils_perturbation}")

    # Add calls to your algorithm functions here, passing the parameters.

def select_file():
    file_path = filedialog.askopenfilename()
    data_file_entry.delete(0, tk.END)
    data_file_entry.insert(0, file_path)

def update_parameters(*args):
    algorithm = algorithm_var.get()

    # Hide all parameter frames
    tabu_frame.pack_forget()
    local_frame.pack_forget()
    ils_frame.pack_forget()

    # Show the relevant parameter frame
    if algorithm == "Tabu Search":
        tabu_frame.pack(pady=10)
    elif algorithm == "Local Search":
        local_frame.pack(pady=10)
    elif algorithm == "Iterated Local Search":
        ils_frame.pack(pady=10)

# Main window
window = tk.Tk()
window.title("Algorithm Runner")

# Data file selection
data_file_label = tk.Label(window, text="Data File:")
data_file_label.pack(pady=5)

data_file_frame = tk.Frame(window)
data_file_frame.pack(pady=5)

data_file_entry = tk.Entry(data_file_frame, width=50)
data_file_entry.pack(side=tk.LEFT)

data_file_button = tk.Button(data_file_frame, text="Browse", command=select_file)
data_file_button.pack(side=tk.LEFT)

# Algorithm selection
algorithm_label = tk.Label(window, text="Algorithm:")
algorithm_label.pack(pady=5)

algorithms = ["Tabu Search", "Local Search", "Iterated Local Search"]
algorithm_var = tk.StringVar(window)
algorithm_var.set(algorithms[0])  # Default algorithm

algorithm_dropdown = ttk.Combobox(window, textvariable=algorithm_var, values=algorithms)
algorithm_dropdown.pack(pady=5)
algorithm_var.trace("w", update_parameters) #update the parameters when the algorithm is changed.

# Parameter frames
tabu_frame = tk.Frame(window)
tabu_iterations_label = tk.Label(tabu_frame, text="Max Iterations:")
tabu_iterations_label.pack(side=tk.LEFT)
tabu_iterations_entry = tk.Entry(tabu_frame, width=10)
tabu_iterations_entry.pack(side=tk.LEFT)
tabu_iterations_entry.insert(0, "100") #default
tabu_size_label = tk.Label(tabu_frame, text="Tabu Size:")
tabu_size_label.pack(side=tk.LEFT)
tabu_size_entry = tk.Entry(tabu_frame, width=10)
tabu_size_entry.pack(side=tk.LEFT)
tabu_size_entry.insert(0, "10") #default

local_frame = tk.Frame(window)
local_iterations_label = tk.Label(local_frame, text="Max Iterations:")
local_iterations_label.pack(side=tk.LEFT)
local_iterations_entry = tk.Entry(local_frame, width=10)
local_iterations_entry.pack(side=tk.LEFT)
local_iterations_entry.insert(0, "100") #default

ils_frame = tk.Frame(window)
ils_iterations_label = tk.Label(ils_frame, text="Max Iterations:")
ils_iterations_label.pack(side=tk.LEFT)
ils_iterations_entry = tk.Entry(ils_frame, width=10)
ils_iterations_entry.pack(side=tk.LEFT)
ils_iterations_entry.insert(0, "100") #default
ils_perturbation_label = tk.Label(ils_frame, text="Perturbation Strength:")
ils_perturbation_label.pack(side=tk.LEFT)
ils_perturbation_entry = tk.Entry(ils_frame, width=10)
ils_perturbation_entry.pack(side=tk.LEFT)
ils_perturbation_entry.insert(0, "2") #default

# Run button
run_button = tk.Button(window, text="Run Algorithm", command=run_algorithm)
run_button.pack(pady=20)

# Initialize parameters
update_parameters()

window.mainloop()
