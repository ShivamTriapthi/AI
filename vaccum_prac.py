# cost = 10


# def vaccum_Cleaner(location, status):
#     print("\nInitial state")
#     print(f"Location {location}")
#     print(f"Status {status}")
#     total_cost = 0

#     while True:
#         if status[location] == "DIRTY":
#             print(f"{location} is DIRTY")
#             print(f"Suck in room {location}")
#             print(f"room {location} is now cleans")
#             status[location] = "CLEAN"
#             total_cost += cost
#         else:
#             print(f"{location} is already clean")
#         if status["A"] == "CLEAN" and status["B"] == "CLEAN":
#             break

#         if location == "A":
#             print("Action : Move to right")
#             location="B"
#         else:
#             print("Action : Move to left")
#             location="A"
#     print("Status ",status)
#     print("Total Cost ",total_cost)

            


# roomA = input("Enter status of room A ").strip().upper()
# roomB = input("Enter status of room B ").strip().upper()

# lo = input("Enter start loaction ").strip().upper()
# status = {"A": roomA, "B": roomB}
# vaccum_Cleaner(lo, status)

rooms = {
  "A":input("Room A (clean/dirty) : ").lower(),
  "B":input("Room A (clean/dirty) : ").lower()
}

pos =input("Enter the start position (A/B): ")
cost=0

while True:
  print(f"AT {pos} | A:{rooms['A']} B:{rooms['B']}")
  if rooms[pos]!="clean":
    print(f"Claning {pos}")
    rooms[pos]="clean"
    cost+=1
  else:
    if pos=="A":
      pos="B"
    else:
      pos="A"
    print(f"Moving to {pos}")
  if rooms["A"]=="clean" and rooms["B"]=="clean":
    print("All Clean")
    print(f"Total Cost {cost}")
    break
  

# rooms = {
#     'A': input("Room A (clean/dirty): ").lower(),
#     'B': input("Room B (clean/dirty): ").lower()
# }

# pos = input("Enter vacuum position (A/B): ").upper()
# cost = 0

# while rooms['A'] != 'clean' or rooms['B'] != 'clean':
#     print(f"\nAt {pos} | A:{rooms['A']} B:{rooms['B']}")
    
#     if rooms[pos] == 'dirty':
#         print(f"Cleaning {pos}")
#         rooms[pos] = 'clean'
#         cost += 1
#     else:
#         pos = 'B' if pos == 'A' else 'A'
#         print(f"Moving to {pos}")

# print("\nAll clean ")
# print("Total Cost:", cost)