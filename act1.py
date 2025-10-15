def shutdown(response):
    if response.lower() == "yes":
        print("Shutting down...")
    elif response.lower() == "no":
        print("Shutdown aborted.")
    else:
        print("Sorry.")

user_input = input("Do you want to shut down the system? (Yes/No): ")
shutdown(user_input)