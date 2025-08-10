stack = []
queue = []

while True:
    print("\n=== Stack & Queue Operations ===")
    print("1. Push (Stack)")
    print("2. Pop (Stack)")
    print("3. Enqueue (Queue)")
    print("4. Dequeue (Queue)")
    print("5. Display Stack")
    print("6. Display Queue")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == "1":  # Push
        item = input("Enter item to push: ")
        stack.append(item)
        print(f"{item} pushed to stack.")

    elif choice == "2":  # Pop
        if stack:
            item = stack.pop()
            print(f"Popped item: {item}")
        else:
            print("Stack is empty!")

    elif choice == "3":  # Enqueue
        item = input("Enter item to enqueue: ")
        queue.append(item)
        print(f"{item} enqueued to queue.")

    elif choice == "4":  # Dequeue
        if queue:
            item = queue.pop(0)
            print(f"Dequeued item: {item}")
        else:
            print("Queue is empty!")

    elif choice == "5":  # Display stack
        print("Stack (Top -> Bottom):", stack[::-1])

    elif choice == "6":  # Display queue
        print("Queue (Front -> Rear):", queue)

    elif choice == "7":  # Exit
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 7.")
