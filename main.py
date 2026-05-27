from services.loader import load_data
from services.simulator import run_simulation
from services.report_generator import (
    generate_report,
    save_report,
    save_report_csv
)
import os


def run_test_case(file_name):
    # print(f"\nRunning {file_name}")

    warehouses, agents, packages = load_data(file_name)

    run_simulation(
        warehouses,
        agents,
        packages
    )

    report = generate_report(agents)

    # print(report)

    # total_delivered = sum(
    #     agent.packages_delivered
    #     for agent in agents.values()
    # )

    # print(
    #     f"Delivered: {total_delivered}/{len(packages)}"
    # )

    report_name = (
        os.path.splitext(
            os.path.basename(file_name)
        )[0]
        + "_report.json"
    )

    report_path = os.path.join(
        "reports",
        report_name
    )

    csv_report_name = (
        os.path.splitext(
            os.path.basename(file_name)
        )[0]
        + "_report.csv"
    )

    csv_report_path = os.path.join(
        "reports",
        csv_report_name
    )

    save_report(
        report,
        report_path
    )

    save_report_csv(
        report,
        csv_report_path
    )


def main():
    # run_test_case("base_case.json")
    for i in range(1, 11):
        run_test_case(f"test/test_case_{i}.json")


if __name__ == "__main__":
    main()
