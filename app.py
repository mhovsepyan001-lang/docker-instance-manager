from docker_logic import *

def menu():
    print("\n==== Docker Instance Manager ====")
    print("1. List instances")
    print("2. Create instance")
    print("3. Start instance")
    print("4. Stop instance")
    print("5. Delete instance")
    print("0. Exit")
    return input("Choose option: ")


while True:
    choice = menu()

    if choice == "1":
        instances = list_instances()
        for ins in instances:
            print(ins)

    elif choice == "2":
        name = input("Name: ")
        cpu = input("CPU limit (cores): ")
        ram = input("RAM (MB): ")
        create_instance(name, cpu, ram)
        print("Instance created!")

    elif choice == "3":
        name = input("Container name: ")
        start_instance(name)
        print("Started!")

    elif choice == "4":
        name = input("Container name: ")
        stop_instance(name)
        print("Stopped!")

    elif choice == "5":
        name = input("Container name: ")
        delete_instance(name)
        print("Deleted!")

    elif choice == "0":
        break

    else:
        print("Invalid input!")

