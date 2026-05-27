# services/report_generator.py

import json


def generate_report(agents):
    report = {}

    best_agent = None
    best_efficiency = float("inf")

    # calculate efficiency of all agents delivered > 0 packages
    for agent in agents.values():

        if agent.packages_delivered > 0:
            efficiency = (
                agent.total_distance
                / agent.packages_delivered
            )
        else:
            efficiency = 0

        report[agent.id] = {
            "packages_delivered": agent.packages_delivered,
            "total_distance": round(
                agent.total_distance,
                2
            ),
            "efficiency": round(
                efficiency,
                2
            ),
            "Package delivered": agent.package_history
        }

        # check for the most efficient agent
        if (
            agent.packages_delivered > 0
            and efficiency < best_efficiency
        ):
            best_efficiency = efficiency
            best_agent = agent.id

    report["best_agent"] = best_agent

    return report


def save_report(
    report,
    file_path="report.json"
):
    with open(file_path, "w") as file:
        json.dump(
            report,
            file,
            indent=4
        )