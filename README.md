# Delivery System Simulator

This project simulates how delivery packages are assigned to agents from different warehouses. It reads test case data from JSON files, assigns each package to the nearest available agent, updates the agent's location after each delivery, and generates a report showing delivery performance.

## What the project does

- Loads warehouses, agents, and packages from a JSON file
- Finds the nearest agent for each package's warehouse
- Calculates travel distance using Euclidean distance
- Updates the selected agent's location after delivery
- Tracks packages delivered and total distance covered by each agent
- Generates JSON and CSV reports for every test case

## Project structure

```text
delivery_system/
|-- main.py
|-- base_case.json
|-- report.json
|-- README.md
|-- models/
|   |-- agent.py
|   |-- package.py
|   `-- warehouse.py
|-- services/
|   |-- assignment.py
|   |-- distance.py
|   |-- loader.py
|   |-- report_generator.py
|   `-- simulator.py
|-- test/
|   |-- test_case_1.json
|   |-- ...
|   `-- test_case_10.json
`-- reports/
    |-- test_case_1_report.json
    |-- ...
    `-- test_case_10_report.json
```

## How it works

1. `main.py` loops through the files inside `test/`.
2. `services/loader.py` reads warehouses, agents, and packages from a JSON file.
3. `services/assignment.py` selects the nearest agent to the package's warehouse.
4. `services/distance.py` calculates the distance between two points.
5. `services/simulator.py` performs the package delivery simulation.
6. `services/report_generator.py` creates and saves JSON and CSV reports in the `reports/` folder.

## Input format

Each test file should contain:

```json
{
  "warehouses": {
    "W1": [34, 29]
  },
  "agents": {
    "A1": [89, 16]
  },
  "packages": [
    {
      "id": "P1",
      "warehouse": "W1",
      "destination": [12, 7]
    }
  ]
}
```

Notes:

- `warehouses` maps warehouse IDs to coordinates
- `agents` maps agent IDs to coordinates
- `packages` is a list of package objects
- Each package must include:
  - `id`
  - `warehouse` or `warehouse_id`
  - `destination`

## Output format

After running the program, JSON and CSV report files are created in `reports/` for each test case.

Example:

```json
{
  "A1": {
    "packages_delivered": 4,
    "total_distance": 75.83,
    "efficiency": 18.96,
    "Package delivered": ["P2", "P4", "P6", "P10"]
  },
  "best_agent": "A1"
}
```

### Report fields

- `packages_delivered`: total packages delivered by the agent
- `total_distance`: total distance covered by the agent
- `efficiency`: average distance per delivered package
- `Package delivered`: list of delivered package IDs
- `best_agent`: agent with the lowest distance-per-package ratio

### CSV report columns

- `agent_id`: delivery agent ID
- `packages_delivered`: total packages delivered by the agent
- `total_distance`: total distance covered by the agent
- `efficiency`: average distance per delivered package
- `packages_delivered_list`: delivered package IDs joined into one field
- `is_best_agent`: `True` for the most efficient agent in that test case

## Requirements

- Python 3.10 or newer recommended
- No external libraries are required

## How to run

Open a terminal in the project folder and run:

```powershell
python main.py
```

This will:

- read `test/test_case_1.json` to `test/test_case_10.json`
- run the simulation for each test case
- save `.json` and `.csv` output files in the `reports/` directory

## How to run a single test case

By default, `main.py` runs all 10 test cases. If you want to run just one file, you can update `main.py` and call:

```python
run_test_case("test/test_case_1.json")
```

## Important behavior

- Agent assignment is dynamic
- After delivering a package, the agent's location becomes the package destination
- The next package assignment uses the updated agent locations
- Distances are calculated with the Euclidean formula
