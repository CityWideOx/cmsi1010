def show_help():
    print("Type 'help' to get a list of all the things you can do")
    print("Type 'see' to get a list of all the animals")
    print("Type 'pet' followed by the animal's name to pet a particular animal")
    print("Type 'feed' followed by the animal's name to feed a particular animal")
    print("Type 'bye' to leave the zoo and exit the program")


def show_all_animals():
    print("The animals in the zoo are:")
    print("• Clover the Bunny 🐇")
    print("• Coco the Baby Goat 🐐")
    print("• Arno the Alligator 🐊")
    print("• Daisy the Duck 🦆")


def pet_animal(animal):
    if animal == "Clover":
        print("Clover is so happy! ❤️")
    elif animal == "Coco":
        print("Coco the Baby Goat thanks you! 🥰")
    elif animal == "Arno":
        print("Actually, we cannot allow you to pet Arno. ⛔️")
    elif animal == "Daisy":
        print("Daisy quacks with delight! 🦆")
    else:
        print("Sorry, I don't know that animal")


def feed_animal(animal):
    if animal == "Clover":
        print("Clover munches on some carrots! 🥕")
    elif animal == "Coco":
        print("Coco gobbles up some hay! 🌾")
    elif animal == "Arno":
        print("Actually, we cannot allow you to feed Arno. ⛔️")
    elif animal == "Daisy":
        print("Daisy happily eats the bread crumbs! 🍞")
    else:
        print("Sorry, I don't know that animal")


print("Welcome to the Petting Zoo!")
print("Type 'help' to get a list of all the things you can do")
print()
while True:
    response = input("What would you like to do? ").strip().lower()
    if response == "help":
        show_help()
    elif response == "see":
        show_all_animals()
    elif response.startswith("pet "):
        animal = response[4:].strip()
        pet_animal(animal)
    elif response.startswith("feed "):
        animal = response[5:].strip()
        feed_animal(animal)
    elif response == "bye":
        print("Goodbye!")
        break
    else:
        print("Sorry, I don't understand that command.")