# ---------------------------------------------
# Project: Undo and Redo Using Stack
# Language: Python
# Data Structure Used: Stack (implemented using list)
# ---------------------------------------------

# Stack to store performed actions
undo_stack = []

# Stack to store undone actions
redo_stack = []

while True:
    print("\n===== UNDO & REDO SYSTEM =====")
    print("1. Perform New Action")
    print("2. Undo Action")
    print("3. Redo Action")
    print("4. Display Current Actions")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    # ---------------------------------
    # OPTION 1: Perform New Action
    # ---------------------------------
    if choice == 1:
        action = input("Enter action (e.g., Add Text, Delete Line): ")

        # Push action into undo stack
        undo_stack.append(action)

        # Clear redo stack because new action breaks redo history
        redo_stack.clear()

        print("Action performed successfully.")

    # ---------------------------------
    # OPTION 2: Undo Action
    # ---------------------------------
    elif choice == 2:
        if len(undo_stack) == 0:
            print("No action to undo.")
        else:
            # Remove last action from undo stack
            last_action = undo_stack.pop()

            # Push it into redo stack
            redo_stack.append(last_action)

            print("Undo performed:", last_action)

    # ---------------------------------
    # OPTION 3: Redo Action
    # ---------------------------------
    elif choice == 3:
        if len(redo_stack) == 0:
            print("No action to redo.")
        else:
            # Remove last undone action
            redo_action = redo_stack.pop()

            # Push it back into undo stack
            undo_stack.append(redo_action)

            print("Redo performed:", redo_action)

    # ---------------------------------
    # OPTION 4: Display Current Actions
    # ---------------------------------
    elif choice == 4:
        if len(undo_stack) == 0:
            print("No actions performed yet.")
        else:
            print("\nCurrent Actions (Latest First):")
            for action in reversed(undo_stack):
                print("-", action)

    # ---------------------------------
    # OPTION 5: Exit Program
    # ---------------------------------
    elif choice == 5:
        print("Exiting program...")
        break

    # ---------------------------------
    # Invalid Choice
    # ---------------------------------
    else:
        print("Invalid choice. Try again.")
