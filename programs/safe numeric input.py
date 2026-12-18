SECRET_PIN = 1707
MAX_TRIES = 3
tries = 0

while tries < MAX_TRIES:
    try:
        entry = input("Enter numeric PIN: ")
        if len(entry) > 8:
            raise ValueError("input too long")
        pin = int(entry)
    except ValueError:
        tries += 1
        print("Invalid input. Digits only.",
            MAX_TRIES - tries, "tries left")
        continue
    except (EOFError, KeyboardInterrupt):
        print("Input cancelled")
        break

    if pin == SECRET_PIN:
        print("Access granted")
        break
    tries += 1
    print("Wrong PIN.", MAX_TRIES - tries, "tries left")
else:
    print("Account locked")