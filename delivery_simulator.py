import json
import math


def euclidean_distance(p1, p2):
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])


# Read JSON input
with open("data.json", "r") as file:
    data = json.load(file)

warehouses = data["warehouses"]
agents = data["agents"]
packages = data["packages"]

# Initialize report
agent_report = {
    agent: {
        "packages_delivered": 0,
        "total_distance": 0.0
    }
    for agent in agents
}

# Assign packages & simulate delivery
for package in packages:
    warehouse_location = warehouses[package["warehouse"]]

    nearest_agent = min(
        agents,
        key=lambda agent: euclidean_distance(
            agents[agent], warehouse_location
        )
    )

    total_distance = (
        euclidean_distance(agents[nearest_agent], warehouse_location)
        + euclidean_distance(
            warehouse_location, package["destination"]
        )
    )

    agent_report[nearest_agent]["packages_delivered"] += 1
    agent_report[nearest_agent]["total_distance"] += total_distance

# Calculate efficiency & best agent
best_agent = None
best_efficiency = float("inf")

for agent, stats in agent_report.items():
    if stats["packages_delivered"] > 0:
        stats["total_distance"] = round(stats["total_distance"], 2)
        stats["efficiency"] = round(
            stats["total_distance"] / stats["packages_delivered"], 2
        )

        if stats["efficiency"] < best_efficiency:
            best_efficiency = stats["efficiency"]
            best_agent = agent
    else:
        stats["efficiency"] = 0

agent_report["best_agent"] = best_agent

# Save report
with open("report.json", "w") as file:
    json.dump(agent_report, file, indent=4)

print("Report generated successfully!")
