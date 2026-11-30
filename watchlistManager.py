
movies = []

while True:
    print("===== MOVIE MANAGER =====")
    print("1. Add Movie")
    print("2. Remove Movie")
    print("3. Show Movies")
    print("4. Sort Movies Alphabetically")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter movie name: ")
        year = int(input("Enter release year: "))
        rating = float(input("Enter movie rating: "))

        movie = (name, year, rating)

        movies.append(movie)

        print("Movie added successfully!")

    elif choice == "2":
        name = input("Enter movie name to remove: ")

        found = False

        for movie in movies:
            if movie[0].lower() == name.lower():
                movies.remove(movie)
                found = True
                print("Movie removed successfully!")
                break

        if not found:
            print("Movie not found!")

    elif choice == "3":
        if len(movies) == 0:
            print("Movie list is empty!")

        else:
            for movie in movies:
                print("Name:", movie[0])
                print("Year:", movie[1])
                print("Rating:", movie[2])
                print("----------------")

    elif choice == "4":
        movies.sort(key=lambda movie: movie[0].lower())
        print("Movies sorted alphabetically!")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid option!")
