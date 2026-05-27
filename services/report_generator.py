import json
import csv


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


def save_report_csv(
    report,
    file_path="report.csv"
):
    fieldnames = [
        "agent_id",
        "packages_delivered",
        "total_distance",
        "efficiency",
        "packages_delivered_list",
        "is_best_agent"
    ]

    best_agent = report.get("best_agent")

    with open(file_path, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )
        writer.writeheader()

        for agent_id, agent_report in report.items():
            if agent_id == "best_agent":
                continue

            writer.writerow({
                "agent_id": agent_id,
                "packages_delivered": agent_report["packages_delivered"],
                "total_distance": agent_report["total_distance"],
                "efficiency": agent_report["efficiency"],
                "packages_delivered_list": ",".join(
                    agent_report["Package delivered"]
                ),
                "is_best_agent": agent_id == best_agent
            })
