import tkinter as tk

from IO import *
from utils import *
from algorithms import *
from tkinter import filedialog, ttk

# Function to run the selected algorithm
def run_algorithm():
    # Fetch selected algorithm and dataset
    algorithm = algorithm_var.get()
    data_file = data_file_entry.get()

    # Parse the dataset
    dataTable = read_dataset(data_file)
    if dataTable is None:
        print("\nError reading the dataset.")
        return

    # Create a random initial solution
    solution = None
    initial_solution = createRandomSolution(dataTable)
    initial_solution_score = evaluateSolution(dataTable, initial_solution)

    # For each algorithm, get the parameters and run the algorithm
    print(f"\nRunning {algorithm} on {data_file}")

    if algorithm == "Hill Climbing":
        num_neighbors = int(hill_neighbors_entry.get())
        solution = hillClimbing(dataTable, initial_solution, num_neighbors)
        print(f"\nHill Climbing params: num_neighbors={num_neighbors}")

    elif algorithm == "Simulated Annealing":
        initial_temp = float(annealing_temp_entry.get())
        cooling_rate = float(annealing_alpha_entry.get())
        stopping_temp = float(annealing_stop_temp_entry.get())
        solution = simulatedAnnealing(dataTable, initial_solution, initial_temp, cooling_rate, stopping_temp)
        print(f"\nSimulated Annealing params: temp={initial_temp}, rate={cooling_rate}, stop={stopping_temp}")

    elif algorithm == "Local Search":
        max_iterations = int(local_iterations_entry.get())
        num_neighbors = int(local_neighbors_entry.get())
        first_accept = local_first_accept_var.get()
        random_restart = local_random_restart_var.get()

        # If random restart is enabled, get the number of restarts
        if random_restart:
            num_restarts = int(local_random_num_entry.get())
            solution = local_search_random_restart(dataTable, num_restarts, max_iterations, num_neighbors, first_accept)
            print(f"\nLocal Search with Random Restart params: restarts={num_restarts}, iterations={max_iterations}, neighbors={num_neighbors}, first_accept={first_accept}")
        else:
            solution = local_search(dataTable, initial_solution, max_iterations, num_neighbors, first_accept)
            print(f"\nLocal Search params: iterations={max_iterations}, neighbors={num_neighbors}, first_accept={first_accept}")

    elif algorithm == "Iterated Local Search":
        ls_iterations = int(ils_ls_iterations_entry.get())
        ils_iterations = int(ils_ils_iterations_entry.get())
        num_neighbors = int(ils_neighbors_entry.get())
        ils_perturbation = int(ils_perturbation_entry.get())
        solution = iterated_local_search(dataTable, initial_solution, ls_iterations, ils_iterations, num_neighbors, ils_perturbation)
        print(f"\nILS params: ls_iterations={ls_iterations}, ils_iterations={ils_iterations}, num_neighbors={num_neighbors}, perturbation={ils_perturbation}")

    elif algorithm == "Tabu Search":
        max_iterations = int(tabu_iterations_entry.get())
        tabu_size = int(tabu_size_entry.get())
        num_neighbors = int(tabu_neighbors_entry.get())
        solution = tabu_search(dataTable, initial_solution, max_iterations, tabu_size, num_neighbors)
        print(f"\nTabu Search params: iterations={max_iterations}, size={tabu_size}")

    elif algorithm == "Genetic Algorithm":
        population_size = int(genetic_population_entry.get())
        generations = int(genetic_generations_entry.get())
        mutation_rate = float(genetic_mutation_entry.get())
        elitism_percentage = float(genetic_elitism_entry.get())
        solution = genetic_algorithm(dataTable, population_size, generations, mutation_rate, elitism_percentage)
        print(f"\nGenetic Algorithm params: population_size={population_size}, generations={generations}, mutation_rate={mutation_rate}, elitism_percentage={elitism_percentage}")

    else: # Unknown algorithm
        print("Unknown algorithm selected.")

    # Evaluate the final solution, write to output file, and display results
    if solution is not None:
        final_score = evaluateSolution(dataTable, solution)
        result_label.config(text=f"Initial Score: {initial_solution_score:.2f}\nFinal Score: {final_score:.2f}")
        write_output("output.txt", solution)
        print(f"\nInitial Score: {initial_solution_score:.2f}")
        print(f"Final Score: {final_score:.2f}")
        print("\nSolution written to output.txt")
        print("Algorithm completed successfully.")
    else: # Algorithm failed to find a solution
        result_label.config(text="Algorithm failed to find a solution.")

# Function to select a data file
def select_file():
    file_path = filedialog.askopenfilename(initialdir="../data", title="Select a Data File")
    data_file_entry.delete(0, tk.END)
    data_file_entry.insert(0, file_path)

# Function to update the displayed parameters based on the selected algorithm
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

# Algorithm Selection
algorithm_label = tk.Label(window, text="Select Algorithm:")
algorithm_label.pack(side=tk.TOP)

algorithm_var = tk.StringVar(window)
algorithm_choices = ["Hill Climbing", "Simulated Annealing", "Local Search", "Tabu Search", "Iterated Local Search", "Genetic Algorithm"]
algorithm_dropdown = ttk.Combobox(window, textvariable=algorithm_var, values=algorithm_choices)
algorithm_dropdown.pack(side=tk.TOP)
algorithm_dropdown.set(algorithm_choices[0]) # Default selection

# Data File Selection
data_file_label = tk.Label(window, text="Select Data File:")
data_file_label.pack(side=tk.TOP)

data_file_entry = tk.Entry(window, width=50)
data_file_entry.pack(side=tk.TOP)

browse_button = tk.Button(window, text="Browse", command=select_file)
browse_button.pack(side=tk.TOP)

# Algorithm Parameters - Frames for each algorithm

# Hill Climbing
hill_frame = tk.Frame(window)
hill_neighbors_label = tk.Label(hill_frame, text="Number of Neighbors:")
hill_neighbors_label.pack(side=tk.TOP)
hill_neighbors_entry = tk.Entry(hill_frame, width=10)
hill_neighbors_entry.pack(side=tk.TOP)
hill_neighbors_entry.insert(0, "10") #default

# Simulated Annealing
annealing_frame = tk.Frame(window)
annealing_temp_label = tk.Label(annealing_frame, text="Initial Temperature:")
annealing_temp_label.pack(side=tk.TOP)
annealing_temp_entry = tk.Entry(annealing_frame, width=10)
annealing_temp_entry.pack(side=tk.TOP)
annealing_temp_entry.insert(0, "100") #default
annealing_alpha_label = tk.Label(annealing_frame, text="Cooling Rate (Alpha):")
annealing_alpha_label.pack(side=tk.TOP)
annealing_alpha_entry = tk.Entry(annealing_frame, width=10)
annealing_alpha_entry.pack(side=tk.TOP)
annealing_alpha_entry.insert(0, "0.9") #default
annealing_stop_temp_label = tk.Label(annealing_frame, text="Stopping Temperature:")
annealing_stop_temp_label.pack(side=tk.TOP)
annealing_stop_temp_entry = tk.Entry(annealing_frame, width=10)
annealing_stop_temp_entry.pack(side=tk.TOP)
annealing_stop_temp_entry.insert(0, "10") #default

# Local Search
local_frame = tk.Frame(window)
local_iterations_label = tk.Label(local_frame, text="Max Iterations:")
local_iterations_label.pack(side=tk.TOP)
local_iterations_entry = tk.Entry(local_frame, width=10)
local_iterations_entry.pack(side=tk.TOP)
local_iterations_entry.insert(0, "100") #default
local_neighbors_label = tk.Label(local_frame, text="Number of Neighbors:")
local_neighbors_label.pack(side=tk.TOP)
local_neighbors_entry = tk.Entry(local_frame, width=10)
local_neighbors_entry.pack(side=tk.TOP)
local_neighbors_entry.insert(0, "5") #default
local_first_accept_var = tk.BooleanVar(value=True)
local_first_accept_check = tk.Checkbutton(local_frame, text="Enable First Accept", variable=local_first_accept_var)
local_first_accept_check.pack(side=tk.TOP)
local_random_restart_var = tk.BooleanVar(value=False)
local_random_restart_check = tk.Checkbutton(local_frame, text="Enable Random Restart", variable=local_random_restart_var)
local_random_restart_check.pack(side=tk.TOP)
local_random_restart_var.set(False) #default
local_random_num_label = tk.Label(local_frame, text="Random Restart Number:")
local_random_num_label.pack(side=tk.TOP)
local_random_num_entry = tk.Entry(local_frame, width=10)
local_random_num_entry.pack(side=tk.TOP)
local_random_num_entry.insert(0, "5") #default
local_random_num_entry.config(state=tk.DISABLED)
local_random_restart_var.trace("w", lambda *args: local_random_num_entry.config(state=tk.NORMAL if local_random_restart_var.get() else tk.DISABLED))

# Tabu Search
tabu_frame = tk.Frame(window)
tabu_iterations_label = tk.Label(tabu_frame, text="Max Iterations:")
tabu_iterations_label.pack(side=tk.TOP)
tabu_iterations_entry = tk.Entry(tabu_frame, width=10)
tabu_iterations_entry.pack(side=tk.TOP)
tabu_iterations_entry.insert(0, "150") #default
tabu_size_label = tk.Label(tabu_frame, text="Tabu List Size:")
tabu_size_label.pack(side=tk.TOP)
tabu_size_entry = tk.Entry(tabu_frame, width=10)
tabu_size_entry.pack(side=tk.TOP)
tabu_size_entry.insert(0, "10") #default
tabu_neighbors_label = tk.Label(tabu_frame, text="Number of Neighbors:")
tabu_neighbors_label.pack(side=tk.TOP)
tabu_neighbors_entry = tk.Entry(tabu_frame, width=10)
tabu_neighbors_entry.pack(side=tk.TOP)
tabu_neighbors_entry.insert(0, "5") #default

# Iterated Local Search
ils_frame = tk.Frame(window)
ils_ls_iterations_label = tk.Label(ils_frame, text="LS Iterations:")
ils_ls_iterations_label.pack(side=tk.TOP)
ils_ls_iterations_entry = tk.Entry(ils_frame, width=10)
ils_ls_iterations_entry.pack(side=tk.TOP)
ils_ls_iterations_entry.insert(0, "100") #default
ils_ils_iterations_label = tk.Label(ils_frame, text="ILS Iterations:")
ils_ils_iterations_label.pack(side=tk.TOP)
ils_ils_iterations_entry = tk.Entry(ils_frame, width=10)
ils_ils_iterations_entry.pack(side=tk.TOP)
ils_ils_iterations_entry.insert(0, "20") #default
ils_neighbors_label = tk.Label(ils_frame, text="Number of Neighbors:")
ils_neighbors_label.pack(side=tk.TOP)
ils_neighbors_entry = tk.Entry(ils_frame, width=10)
ils_neighbors_entry.pack(side=tk.TOP)
ils_neighbors_entry.insert(0, "5") #default
ils_perturbation_label = tk.Label(ils_frame, text="Perturbation Strength:")
ils_perturbation_label.pack(side=tk.TOP)
ils_perturbation_entry = tk.Entry(ils_frame, width=10)
ils_perturbation_entry.pack(side=tk.TOP)
ils_perturbation_entry.insert(0, "3") #default

# Genetic Algorithm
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

# Bind the algorithm selection to update parameters
algorithm_var.trace("w", update_parameters)

# Run Algorithm Button
run_button = tk.Button(window, text="Run Algorithm", command=run_algorithm)
run_button.pack(side=tk.TOP)

# Result Display
result_label = tk.Label(window, text="Results will be displayed here.")
result_label.pack(side=tk.TOP)

if __name__ == "__main__":
    # Set default algorithm parameters
    algorithm_var.set(algorithm_choices[0])
    # Start the GUI main loop
    window.mainloop()
