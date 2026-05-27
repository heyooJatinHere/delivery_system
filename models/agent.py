class Agent:
    def __init__(self, agent_id, location):
        self.id = agent_id
        self.location = tuple(location)

        self.packages_delivered = 0
        self.total_distance = 0.0

        self.package_history = []