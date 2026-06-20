class GardenError(Exception):
    def __init__(self, message="Unknown garden error"):
        super().__init__(message)

class PlantError(GardenError):
    def __init__(self, message="Unknown plant error"):
        super().__init__(message)


def raise_plant_error(plant_name: str) -> None:
    raise PlantError(f"Invalid plant name to water: '{plant_name}'")


def water_plant(plant_name: str) -> None:
    if plant_name == plant_name.capitalize():
        print(f"Watering {plant_name}: [OK]")
    else:
        raise_plant_error(plant_name)


def test_watering_system() -> None:
    valid_plants = ("Tomato", "Lettuce", "Carrots")
    print(f"\nTesting valid plants...")
    print("Opening watering system")
    try:
        for plant in valid_plants:
            water_plant(plant)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print(".. ending tests and returning to main")
    finally:
        print("Closing watering system")
    invalid_plants = ("Tomato", "lettuce", "Carrots")
    print(f"\nTesting invalid plants...")
    print("Opening watering system")
    try:
        for plant in invalid_plants:
            water_plant(plant)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print(".. ending tests and returning to main")
    finally:
        print("Closing watering system")
    print(f"\nCleanup always happens, even with errors!")


print("=== Garden Watering System ===")
test_watering_system()