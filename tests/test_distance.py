from delivery_simulator_oop import DeliverySystem

def test_distance():
    assert round(DeliverySystem.distance([0, 0], [3, 4]), 2) == 5.00
