def main():
    age=int(input("What is your age?"))
    is_ticket=bool(input("If you have ticket say True if not False"))
    # is_ticket=True
    if (age>15 and is_ticket):
        print("You can travel now!")
    else:
        print("You cannot enter!")


main()    