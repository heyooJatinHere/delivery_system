# services/simulator.py

from services.assignment import find_nearest_agent
from services.distance import calculate_distance


def run_simulation(
    warehouses,
    agents,
    packages
):
    for package in packages:

        warehouse = warehouses[
            package.warehouse_id
        ]

        # find nearest agent
        agent = find_nearest_agent(
            warehouse.location,
            agents
        )

        # distance between agents current location -> warehouse
        distance_to_warehouse = (
            calculate_distance(
                agent.location,
                warehouse.location
            )
        )

        # distance warehouse -> destination
        distance_to_destination = (
            calculate_distance(
                warehouse.location,
                package.destination
            )
        )

        # total distance covered by agent to deliver the package
        trip_distance = (
            distance_to_warehouse
            + distance_to_destination
        )

        # update agent stats

        agent.total_distance += trip_distance

        agent.packages_delivered += 1

        # update agent position
        # dynamic assignment

        agent.location = package.destination

        agent.package_history.append(
            package.id
        )

        # mark package delivered

        package.delivered = True