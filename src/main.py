import tkinter as tk

from IO import *
from utils import *
from algorithms import *
from tkinter import filedialog, ttk

def run_algorithm():
    algorithm = algorithm_var.get()
    data_file = data_file_entry.get()

    dataTable = read_dataset(data_file)
    if dataTable is None:
        print("Error reading the dataset.")
        return

    solution = None
    initial_solution = createRandomSolution(dataTable)

    # Placeholder for running the algorithms
    print(f"Running {algorithm} on {data_file}")

    if algorithm == "Hill Climbing":
        num_neighbors = int(hill_neighbors_entry.get())
        solution = hillClimbing(dataTable, initial_solution, num_neighbors)
        print(f"Hill Climbing params: num_neighbors={num_neighbors}")

    elif algorithm == "Simulated Annealing":
        initial_temp = float(annealing_temp_entry.get())
        cooling_rate = float(annealing_alpha_entry.get())
        stopping_temp = float(annealing_stop_temp_entry.get())
        solution = simulatedAnnealing(dataTable, initial_solution, initial_temp, cooling_rate, stopping_temp)
        print(f"Simulated Annealing params: temp={initial_temp}, rate={cooling_rate}, stop={stopping_temp}")

    elif algorithm == "Local Search":
        max_iterations = int(local_iterations_entry.get())
        num_neighbors = int(local_neighbors_entry.get())
        first_accept = local_first_accept_var.get()
        random_restart = local_random_restart_var.get()

        if random_restart:
            num_restarts = int(local_random_num_entry.get())
            solution = local_search_random_restart(dataTable, num_restarts, max_iterations, num_neighbors, first_accept)
            print(f"Local Search with Random Restart params: restarts={num_restarts}, iterations={max_iterations}, neighbors={num_neighbors}, first_accept={first_accept}")
        else:
            solution = local_search(dataTable, initial_solution, max_iterations, num_neighbors, first_accept)
            print(f"Local Search params: iterations={max_iterations}, neighbors={num_neighbors}, first_accept={first_accept}")

    elif algorithm == "Iterated Local Search":
        ls_iterations = int(ils_ls_iterations_entry.get())
        ils_iterations = int(ils_iterations_entry.get())
        num_neighbors = int(ils_neighbors_entry.get())
        ils_perturbation = int(ils_perturbation_entry.get())
        solution = iterated_local_search(dataTable, initial_solution, ls_iterations, ils_iterations, num_neighbors, ils_perturbation)
        print(f"ILS params: ls_iterations={ls_iterations}, ils_iterations={ils_iterations}, num_neighbors={num_neighbors}, perturbation={ils_perturbation}")

    elif algorithm == "Tabu Search":
        max_iterations = int(tabu_iterations_entry.get())
        tabu_size = int(tabu_size_entry.get())
        num_neighbors = int(tabu_neighbors_entry.get())
        solution = tabu_search(dataTable, initial_solution, max_iterations, tabu_size, num_neighbors)
        print(f"Tabu Search params: iterations={max_iterations}, size={tabu_size}")

    elif algorithm == "Genetic Algorithm":
        population_size = int(genetic_population_entry.get())
        generations = int(genetic_generations_entry.get())
        mutation_rate = float(genetic_mutation_entry.get())
        elitism_percentage = float(genetic_elitism_entry.get())
        solution = genetic_algorithm(dataTable, population_size, generations, mutation_rate, elitism_percentage)
        print(f"Genetic Algorithm params: population_size={population_size}, generations={generations}, mutation_rate={mutation_rate}, elitism_percentage={elitism_percentage}")

    else:
        print("Unknown algorithm selected.")

    if solution is not None:
        write_output("output.txt", solution)
        print(f"Solution written to output.txt")
    else:
        print("No solution found.")

def select_file():
    file_path = filedialog.askopenfilename(initialdir="../data", title="Select a Data File")
    data_file_entry.delete(0, tk.END)
    data_file_entry.insert(0, file_path)

def update_parameters(*args):
    algorithm = algorithm_var.get()

    # Hide all parameter frames
    hill_frame.pack_forget()
    annealing_frame.pack_forget()
    local_frame.pack_forget()
    ils_frame.pack_forget()
    tabu_frame.pack_forget()
    genetic_frame.pack_forget()

    # Show the relevant parameter frame
    if algorithm == "Hill Climbing":
        hill_frame.pack(pady=10)
    elif algorithm == "Simulated Annealing":
        annealing_frame.pack(pady=10)
    elif algorithm == "Local Search":
        local_frame.pack(pady=10)
    elif algorithm == "Iterated Local Search":
        ils_frame.pack(pady=10)
    elif algorithm == "Tabu Search":
        tabu_frame.pack(pady=10)
    elif algorithm == "Genetic Algorithm":
        genetic_frame.pack(pady=10)

# Main window
window = tk.Tk()
window.title("Algorithm Runner")

# Data file selection
data_file_label = tk.Label(window, text="Data File:")
data_file_label.pack(pady=5)

data_file_frame = tk.Frame(window)
data_file_frame.pack(pady=5)

data_file_entry = tk.Entry(data_file_frame, width=40)
data_file_entry.pack(side=tk.LEFT)

data_file_button = tk.Button(data_file_frame, text="Browse", command=select_file)
data_file_button.pack(side=tk.LEFT)

# Algorithm selection
algorithm_label = tk.Label(window, text="Algorithm:")
algorithm_label.pack(pady=5)

algorithms = ["Hill Climbing", "Simulated Annealing", "Local Search", "Iterated Local Search", "Tabu Search", "Genetic Algorithm"]
algorithm_var = tk.StringVar(window)
algorithm_var.set(algorithms[0])

algorithm_dropdown = ttk.Combobox(window, textvariable=algorithm_var, values=algorithms)
algorithm_dropdown.pack(pady=5)
algorithm_var.trace("w", update_parameters)

# Parameter frames
tabu_frame = tk.Frame(window)
tabu_iterations_label = tk.Label(tabu_frame, text="Max Iterations:")
tabu_iterations_label.pack(side=tk.TOP)
tabu_iterations_entry = tk.Entry(tabu_frame, width=10)
tabu_iterations_entry.pack(side=tk.TOP)
tabu_iterations_entry.insert(0, "100") #default
tabu_size_label = tk.Label(tabu_frame, text="Tabu Size:")
tabu_size_label.pack(side=tk.TOP)
tabu_size_entry = tk.Entry(tabu_frame, width=10)
tabu_size_entry.pack(side=tk.TOP)
tabu_size_entry.insert(0, "10") #default
tabu_neighbors_label = tk.Label(tabu_frame, text="Neighbors:")
tabu_neighbors_label.pack(side=tk.TOP)
tabu_neighbors_entry = tk.Entry(tabu_frame, width=10)
tabu_neighbors_entry.pack(side=tk.TOP)
tabu_neighbors_entry.insert(0, "5") #default

local_frame = tk.Frame(window)
local_iterations_label = tk.Label(local_frame, text="Max Iterations:")
local_iterations_label.pack(side=tk.TOP)
local_iterations_entry = tk.Entry(local_frame, width=10)
local_iterations_entry.pack(side=tk.TOP)
local_iterations_entry.insert(0, "100") #default
local_neighbors_label = tk.Label(local_frame, text="Neighbors:")
local_neighbors_label.pack(side=tk.TOP)
local_neighbors_entry = tk.Entry(local_frame, width=10)
local_neighbors_entry.pack(side=tk.TOP)
local_neighbors_entry.insert(0, "5") #default
local_first_accept_label = tk.Label(local_frame, text="First Accept:")
local_first_accept_label.pack(side=tk.TOP)
local_first_accept_var = tk.BooleanVar()
local_first_accept_check = tk.Checkbutton(local_frame, variable=local_first_accept_var)
local_first_accept_check.pack(side=tk.TOP)
local_first_accept_var.set(False) #default
local_random_restart_label = tk.Label(local_frame, text="Random Restart:")
local_random_restart_label.pack(side=tk.TOP)
local_random_restart_var = tk.BooleanVar()
local_random_restart_check = tk.Checkbutton(local_frame, variable=local_random_restart_var)
local_random_restart_check.pack(side=tk.TOP)
local_random_restart_var.set(False) #default
local_random_num_label = tk.Label(local_frame, text="Random Restart Number:")
local_random_num_label.pack(side=tk.TOP)
local_random_num_entry = tk.Entry(local_frame, width=10)
local_random_num_entry.pack(side=tk.TOP)
local_random_num_entry.insert(0, "5") #default
local_random_num_entry.config(state=tk.DISABLED)
local_random_restart_var.trace("w", lambda *args: local_random_num_entry.config(state=tk.NORMAL if local_random_restart_var.get() else tk.DISABLED))

ils_frame = tk.Frame(window)
ils_iterations_label = tk.Label(ils_frame, text="ILS Iterations:")
ils_iterations_label.pack(side=tk.TOP)
ils_iterations_entry = tk.Entry(ils_frame, width=10)
ils_iterations_entry.pack(side=tk.TOP)
ils_iterations_entry.insert(0, "100") #default
ils_ls_iterations_label = tk.Label(ils_frame, text="LS Iterations:")
ils_ls_iterations_label.pack(side=tk.TOP)
ils_ls_iterations_entry = tk.Entry(ils_frame, width=10)
ils_ls_iterations_entry.pack(side=tk.TOP)
ils_ls_iterations_entry.insert(0, "100") #default
ils_neighbors_label = tk.Label(ils_frame, text="ILS Neighbors:")
ils_neighbors_label.pack(side=tk.TOP)
ils_neighbors_entry = tk.Entry(ils_frame, width=10)
ils_neighbors_entry.pack(side=tk.TOP)
ils_neighbors_entry.insert(0, "5") #default
ils_perturbation_label = tk.Label(ils_frame, text="Perturbation Strength:")
ils_perturbation_label.pack(side=tk.TOP)
ils_perturbation_entry = tk.Entry(ils_frame, width=10)
ils_perturbation_entry.pack(side=tk.TOP)
ils_perturbation_entry.insert(0, "2") #default

hill_frame = tk.Frame(window)
hill_neighbors_label = tk.Label(hill_frame, text="Neighbors:")
hill_neighbors_label.pack(side=tk.TOP)
hill_neighbors_entry = tk.Entry(hill_frame, width=10)
hill_neighbors_entry.pack(side=tk.TOP)
hill_neighbors_entry.insert(0, "5") #default

annealing_frame = tk.Frame(window)
annealing_temp_label = tk.Label(annealing_frame, text="Initial Temperature:")
annealing_temp_label.pack(side=tk.TOP)
annealing_temp_entry = tk.Entry(annealing_frame, width=10)
annealing_temp_entry.pack(side=tk.TOP)
annealing_alpha_label = tk.Label(annealing_frame, text="Cooling Rate:")
annealing_alpha_label.pack(side=tk.TOP)
annealing_alpha_entry = tk.Entry(annealing_frame, width=10)
annealing_alpha_entry.pack(side=tk.TOP)
annealing_alpha_entry.insert(0, "0.99") #default
annealing_stop_temp_label = tk.Label(annealing_frame, text="Stopping Temperature:")
annealing_stop_temp_label.pack(side=tk.TOP)
annealing_stop_temp_entry = tk.Entry(annealing_frame, width=10)
annealing_stop_temp_entry.pack(side=tk.TOP)
annealing_stop_temp_entry.insert(0, "10") #default

genetic_frame = tk.Frame(window)
genetic_population_label = tk.Label(genetic_frame, text="Population Size:")
genetic_population_label.pack(side=tk.TOP)
genetic_population_entry = tk.Entry(genetic_frame, width=10)
genetic_population_entry.pack(side=tk.TOP)
genetic_population_entry.insert(0, "50") #default
genetic_generations_label = tk.Label(genetic_frame, text="Generations:")
genetic_generations_label.pack(side=tk.TOP)
genetic_generations_entry = tk.Entry(genetic_frame, width=10)
genetic_generations_entry.pack(side=tk.TOP)
genetic_generations_entry.insert(0, "100") #default
genetic_mutation_label = tk.Label(genetic_frame, text="Mutation Rate:")
genetic_mutation_label.pack(side=tk.TOP)
genetic_mutation_entry = tk.Entry(genetic_frame, width=10)
genetic_mutation_entry.pack(side=tk.TOP)
genetic_mutation_entry.insert(0, "0.1") #default
genetic_elitism_label = tk.Label(genetic_frame, text="Elitism Percentage:")
genetic_elitism_label.pack(side=tk.TOP)
genetic_elitism_entry = tk.Entry(genetic_frame, width=10)
genetic_elitism_entry.pack(side=tk.TOP)
genetic_elitism_entry.insert(0, "1") #default

# Run button
run_button = tk.Button(window, text="Run Algorithm", command=run_algorithm)
run_button.pack(pady=20)

# Initialize parameters
update_parameters()

if __name__ == "__main__":
    window.mainloop()
