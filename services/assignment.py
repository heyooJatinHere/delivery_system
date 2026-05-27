from services.distance import calculate_distance


def find_nearest_agent(warehouse_location, agents):
    nearest_agent = None
    min_distance = float("inf")

    # among all agents pick the nearest one
    for agent in agents.values():
        distance = calculate_distance(
            agent.location,
            warehouse_location
        )

        if distance < min_distance:
            min_distance = distance
            nearest_agent = agent

    return nearest_agent