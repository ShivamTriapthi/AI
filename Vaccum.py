COST_SUCK = 10
def vacuum_cleaner_agent(location, status):
    total_cost = 0

    print("\nInitial State:")
    print("Location:", location)
    print("Room Status:", status)
    print("-" * 30)

    while True:
        print(f"Checking Room {location}...")

        if status[location] == "DIRTY":
            print(f"Action: SUCK in Room {location}")
            status[location] = "CLEAN"
            total_cost += COST_SUCK
            print(f"Room {location} is now CLEAN.")
        else:
            print(f"Room {location} is already CLEAN.")

        if status["A"] == "CLEAN" and status["B"] == "CLEAN":
            print("Both rooms are CLEAN. Stopping vacuum.")
            break

        if location == "A":
            print("Action: MOVE RIGHT to Room B")
            location = "B"
        else:
            print("Action: MOVE LEFT to Room A")
            location = "A"

        print("-" * 30)

    print("Final Status:", status)
    print("Total Cost:", total_cost)


# Direct input (no main block)
roomA = input("Enter status of Room A (DIRTY/CLEAN): ").strip().upper()
roomB = input("Enter status of Room B (DIRTY/CLEAN): ").strip().upper()
start_location = input("Enter starting location (A/B): ").strip().upper()

room_status = {"A": roomA, "B": roomB}

vacuum_cleaner_agent(start_location, room_status)