from delivery_simulator_oop import DeliverySystem

def test_simulation():
    data = {
        "warehouses": {"W1": [0, 0]},
        "agents": {"A1": [1, 1]},
        "packages": [
            {"id": "P1", "warehouse": "W1", "destination": [3, 4]}
        ]
    }

    system = DeliverySystem(data)
    system.simulate()
    report = system.generate_report()

    assert report["A1"]["packages_delivered"] == 1
    assert report["best_agent"] == "A1"
