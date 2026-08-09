# ----------------------------------------------------------
# Smart Home Device Manager
# Bright Minds Academy
# ----------------------------------------------------------

# Dictionary used to store all smart devices.
devices = {}


def choose_status():
    """Ask the user to choose a valid device status."""
    valid_statuses = {
        "1": "Online",
        "2": "Offline",
        "3": "Under Maintenance"
    }

    while True:
        print("\nSelect Device Status:")
        print("1. Online")
        print("2. Offline")
        print("3. Under Maintenance")

        status_choice = input("Enter option (1-3): ").strip()

        if status_choice in valid_statuses:
            return valid_statuses[status_choice]

        print("Invalid status. Please select 1, 2 or 3.")


def add_device():
    """Add a new smart device to the system."""
    print("\n--- Add New Device ---")

    device_name = input("Enter device name: ").strip()

    if not device_name:
        print("Error: Device name cannot be empty.")
        return

    if device_name.lower() in [name.lower() for name in devices]:
        print("Error: A device with this name already exists.")
        return

    location = input("Enter device location: ").strip()

    if not location:
        print("Error: Location cannot be empty.")
        return

    status = choose_status()

    devices[device_name] = {
        "location": location,
        "status": status
    }

    print(f"\n'{device_name}' was added successfully.")


def update_device_status():
    """Update the status of an existing device."""
    print("\n--- Update Device Status ---")

    if not devices:
        print("There are currently no devices registered.")
        return

    device_name = input("Enter device name: ").strip()

    found_device = None

    for name in devices:
        if name.lower() == device_name.lower():
            found_device = name
            break

    if found_device is None:
        print("Error: Device not found.")
        return

    print(f"Current status: {devices[found_device]['status']}")

    new_status = choose_status()
    devices[found_device]["status"] = new_status

    print(f"{found_device} status successfully updated to {new_status}.")


def view_devices():
    """Display all registered devices."""
    print("\n--- Device List ---")

    if not devices:
        print("No devices are currently registered.")
        return

    print(f"{'Device Name':<25}{'Location':<25}{'Status':<20}")
    print("-" * 70)

    for device_name, information in devices.items():
        print(
            f"{device_name:<25}"
            f"{information['location']:<25}"
            f"{information['status']:<20}"
        )


def search_device():
    """Search for a device by name."""
    print("\n--- Search Device ---")

    if not devices:
        print("There are currently no devices registered.")
        return

    search_name = input("Enter device name: ").strip()

    if not search_name:
        print("Error: Device name cannot be empty.")
        return

    for device_name, information in devices.items():
        if device_name.lower() == search_name.lower():
            print("\nDevice Found")
            print("-" * 30)
            print(f"Device Name : {device_name}")
            print(f"Location    : {information['location']}")
            print(f"Status      : {information['status']}")
            return

    print("Device not found.")


def display_menu():
    """Display the main menu."""
    print("\n================================")
    print("   SMART HOME DEVICE MANAGER")
    print("      Bright Minds Academy")
    print("================================")
    print("1. Add New Device")
    print("2. Update Device Status")
    print("3. View Device List")
    print("4. Search Device")
    print("5. Exit")
    print("================================")


def main():
    """Main program loop."""
    while True:
        display_menu()

        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            add_device()
        elif choice == "2":
            update_device_status()
        elif choice == "3":
            view_devices()
        elif choice == "4":
            search_device()
        elif choice == "5":
            print("\nThank you for using the Smart Device Manager.")
            print("Program closed successfully.")
            break
        else:
            print("\nInvalid option. Please select a number between 1 and 5.")


if __name__ == "__main__":
    main()
