import os
import utils


colored_text = utils.ColoredText()
colored_text = colored_text.colored_text

print("Welcome to EasyCrypt")

# Infinite loop to rerun the program if demanded by the user and to ask for input again if necessary
while True:
    print()
    mode = input(f"{colored_text('Enter 1 To Encrypt', 'yellow')} OR {colored_text('Enter 2 To Decrypt', 'dodgerblue')}: ")
    print()
    if mode not in ("1", "2"):
        print(colored_text("Invalid Input", "red"))
        # Loop again from start so to get correct input
        continue
    while True:
        if mode == "1":
            decrypt = False
            mode_text = colored_text('Encrypt', 'yellow')
            location = input(f"Enter File/Folder Location To {mode_text}: ").strip('"')
        else:
            decrypt = True
            mode_text = colored_text('Decrypt', 'dodgerblue')
            location = input(f"Enter File/Folder Location To {mode_text}: ").strip('"')
        print()
        selected_location_text = colored_text(location, "gray")
        if os.path.isfile(location):
            # The location given is of a file
            confirm = input(f"Do You Really Want To {mode_text} The File {selected_location_text} (Y): ")
            print()
            if confirm.upper() == "Y":
                key = utils.process_password()
                utils.encrypt_decrypt_file(location, key, decrypt)
            else:
                break
        elif os.path.isdir(location):
            # The location given is of a folder
            confirm = input(f"Do You Really Want To {mode_text} The Folder {selected_location_text} (Y): ")
            print()
            if confirm.upper() == "Y":
                key = utils.process_password()
                utils.encrypt_decrypt_folders(location, key, decrypt)
            else:
                break
        else:
            print(colored_text("Please Enter Correct File/Folder Location", "red"))
            print()
            continue
        print(colored_text("Successful!", "green"))
        print()
        break
    # Ask user for rerunning program or to quit
    exit_program = input("Press Y to Encrypt/Decrypt Others File/Folder OR Press Any Other Key To Exit: ")
    if exit_program.upper() != "Y":
        break
