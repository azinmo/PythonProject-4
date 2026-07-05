parking_list = []

while True:
    print("1) Enter to parking")
    print("2) Exit from parking")
    print("3) Find by plate")
    print("4) Parking list")
    print("0) Exit")

    option = int(input("Enter your choice: "))
    print("-" * 20)

    match option:
        case 0:
            break
        case 1:
            for i in range(4):
                brand = input("Enter brand: ")
                model = int(input("Enter model: "))
                color = input("Enter color: ")
                plate = input("Enter plate: ")
                car_info = {
                    "brand": brand,
                    "model": model,
                    "color": color,
                    "plate": plate,
                }
                if car_info not in parking_list:
                    parking_list.append(car_info)
                    print("Your plate has been added to the parking list")
                    break
                else:
                    print("Your plate is already in the parking list!")
        case 2:
            plate_removed = input("Enter plate to remove: ")
            for car in parking_list:
                if car['plate'] == plate_removed:
                    parking_list.remove(car)
                    print("Your plate has been removed from the parking list!")
                    break
            else:
                print("Your plate is not in the parking list!")
        case 3:
            car_plate = input("Enter plate: ")
            found = False
            for car in parking_list:
                if car['plate'] == car_plate:
                    print(f"{car['plate']:10} has been found in the parking list!")
                    found = True
                    break
            if not found:
                print("Your plate is not in the parking list!")
        case 4:
            for car in parking_list:
                print(f"{car['plate']:10} - {car['brand']:10} ({car['model']:10}) - {car['color']:10}")
        case _:
            print("Invalid input!")
    print("-" * 20)