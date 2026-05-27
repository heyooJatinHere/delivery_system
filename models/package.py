class Package:
    def __init__(self, package_id, warehouse_id, destination):
        self.id = package_id
        self.warehouse_id = warehouse_id
        self.destination = tuple(destination)
        self.delivered = False