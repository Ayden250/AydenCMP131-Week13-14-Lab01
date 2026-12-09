#Ayden Suarez
#Course: CMP 131
#Weeks: 13 and 14
#Lab: 1
#Assignment: Grocery List Manager
#Date: December 9, 2026

def main():
    grocery_list = []
    print("GROCERY LIST MANAGER")

    while True:
        print("\n1. Add an item")
        print("2. View the list")
        print("3. Remove an item")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        try:
            choice = int(choice)
        except ValueError:
            print("Invalid menu selection. Please enter a number from 1 through 4.")
            continue

        if choice < 1 or choice > 4:
            print("Invalid menu selection. Please enter a number from 1 through 4.")

  
        elif choice == 1:
            item = input("Enter the grocery item: ").strip()

            if item == "":
                print("Error: Grocery item cannot be empty.")
            else:
                grocery_list.append(item)
                print(item + " was added to the grocery list.")

        elif choice == 2:
            if len(grocery_list) == 0:
                print("The grocery list is currently empty.")
            else:
                print("\nGROCERY LIST")

                for number, item in enumerate(grocery_list, start=1):
                    print(f"{number}. {item}")

        elif choice == 3:
            if len(grocery_list) == 0:
                print("The grocery list is empty. There are no items to remove.")
            else:
                print("\nGROCERY LIST")

                for number, item in enumerate(grocery_list, start=1):
                    print(f"{number}. {item}")

                try:
                    item_number = int(
                        input("\nEnter the number of the item to remove: ")
                    )

                    if item_number < 1 or item_number > len(grocery_list):
                        print(
                            f"Invalid item number. Please enter a number "
                            f"from 1 through {len(grocery_list)}."
                        )
                    else:
                        removed_item = grocery_list.pop(item_number - 1)
                        print(
                            removed_item +
                            " was removed from the grocery list."
                        )

                except ValueError:
                    print("Invalid entry. Please enter a valid item number.")

        elif choice == 4:
            print("Thank you for using the Grocery List Manager.")
            break


if __name__ == "__main__":
    main()
