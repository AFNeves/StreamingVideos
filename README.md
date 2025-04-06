# Streaming Videos Algorithm Runner

### Prerequisites

* Python 3.x installed.
* Required Python packages: tkinter. Install using pip:
    ```bash
    pip install tk
    ```

### Running the Application

1.  **Navigate to the `src` directory:** Open a terminal or command prompt and change the current directory to the `src` directory of the project:
    ```bash
    cd src
    ```
2.  **Run the main script:** Execute the `main.py` script:
    ```bash
    python main.py
    ``` 

3.  **Use the GUI:**
    * A graphical user interface will appear.
    * **Algorithm Selection:** Choose the algorithm to run from the dropdown.
    * **Data File Selection:** Enter the path to the data file or use the "Browse" button. (Data files are in the `data` directory).
    * **Algorithm Parameters:** Input the parameters for the selected algorithm. Default values are provided.
    * **Run Algorithm:** Click "Run Algorithm" to execute the algorithm.
    * **Results:** The initial and final solution scores will be displayed.

### Running Tests (Optional)

**WARNING:** This is a very costly operation. It will take a long time to complete.

1.  **Navigate to the `test` directory:** In the terminal, change the current directory to the `test` directory:
    ```bash
    cd test
    ```
2.  **Run the test script:** Execute the `test.py` script:
    ```bash
    python test.py
    ```
3.  **View Test Results:**
    * Algorithm output data is written to text files in the `test/results/data` directory.
    * Statistics on the algorithm results are written to text files in the `test/results/statistics` directory.
