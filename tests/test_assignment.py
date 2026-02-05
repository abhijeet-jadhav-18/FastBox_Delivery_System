from delivery_simulator_oop import DeliverySystem

def test_nearest_agent():
    data = {
        "warehouses": {"W1": [0, 0]},
        "agents": {"A1": [1, 1], "A2": [10, 10]},
        "packages": []
    }
    system = DeliverySystem(data)
    assert system.nearest_agent([0, 0]) == "A1"
