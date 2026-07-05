lesson_list = []

while True:
    print("1) Add a lesson")
    print("2) Print lessons' list")
    print("3) Find by teacher")
    print("0) Exit")

    option = int(input("Enter your option: "))
    print("-" * 20)

    if option == 1:
        code = int(input("Enter lesson's code: "))
        title = input("Enter lesson's title: ")
        teacher = input("Enter teacher's name: ")
        unit = int(input("Enter unit: "))

        if unit not in [1,2,3,5]:
            print("Error: Invalid unit!!!")
            continue
        total_unit = 0
        for lesson in lesson_list:
            total_unit +=lesson["unit"]
        if total_unit > 17:
            print("Error: The maximum number of units is 17!!!")
            print("Units obtained: ", total_unit)
            print("Maximum selectable units: ", 17-total_unit)
        else:
            lesson = {"code":code, "title":title, "teacher":teacher, "unit":unit}
            print("Lesson added: ", lesson)
            lesson_list.append(lesson)
            print("lesson added successfully!")

    elif option == 2:
        if len(lesson_list) == 0:
            continue

        print("Lesson list")
        print("-" * 20)
        total_units = 0
        for lesson in lesson_list:
            print(f"title: {lesson['title']:10} by teacher: {lesson['teacher']:10} - unit: {lesson['unit']:3}")
            total_units += lesson['unit']

        print("-" * 20)
        print(f"Total units: {total_units:15}")
    elif option == 3:
        teacher_name = input("Enter teacher's name: ")
        found = False
        for lesson in lesson_list:
            if lesson['teacher'] == teacher_name:
                lesson = {"code": lesson['code'], "title": lesson['title'], "teacher": lesson['teacher'], "unit": lesson['unit']}
                print(f"title: {lesson['title']:10}, by teacher: {lesson['teacher']:10}, - unit: {lesson['unit']:3}")
                found = True
        if not found:
            print("Error: Teacher not found!!!")
    elif option == 0:
        print("Exit")
        break
    else:
        print("Error: Invalid option!!!")
    print("-" * 20)