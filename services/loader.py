import json

from models.warehouse import Warehouse
from models.agent import Agent
from models.package import Package


def load_data(file_path):
    with open(file_path, "r") as file:
        data = json.load(file)

    warehouses = {}
    agents = {}
    packages = []

    # Load Warehouses

    warehouse_data = data.get("warehouses", {})

    # for base_case.json
    if isinstance(warehouse_data, list):
        for warehouse in warehouse_data:
            warehouse_obj = Warehouse(
                warehouse["id"],
                warehouse["location"]
            )

            warehouses[warehouse_obj.id] = warehouse_obj

    # for tests
    elif isinstance(warehouse_data, dict):
        for warehouse_id, location in warehouse_data.items():
            warehouse_obj = Warehouse(
                warehouse_id,
                location
            )

            warehouses[warehouse_obj.id] = warehouse_obj

    # Load Agents

    agent_data = data.get("agents", {})

    # for base_case.json
    if isinstance(agent_data, list):
        for agent in agent_data:
            agent_obj = Agent(
                agent["id"],
                agent["location"]
            )

            agents[agent_obj.id] = agent_obj

    # for tests
    elif isinstance(agent_data, dict):
        for agent_id, location in agent_data.items():
            agent_obj = Agent(
                agent_id,
                location
            )

            agents[agent_obj.id] = agent_obj

    # Load Packages
    
    package_data = data.get("packages", [])

    for package in package_data:

        warehouse_id = (
            package.get("warehouse_id")
            or package.get("warehouse")
        )

        package_obj = Package(
            package["id"],
            warehouse_id,
            package["destination"]
        )

        packages.append(package_obj)

    return warehouses, agents, packages