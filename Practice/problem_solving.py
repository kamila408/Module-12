def main():
    grade_dictionary = {
        "Alice": ["85", "90", "78"],
        "Bob": ["92", "88", "95"],
        "Charlie": ["70", "75", "80"],
        "Diana": ["100", "98", "95"],
        "Ethan": ["60", "65", "70"]
    }
    for student, grades in grade_dictionary.items():
        average = calculate_average(grades)
        letter = get_letter_grade(average)
        print(f"{student}'s average grade is: {round(average, 2)} ({letter})")

def calculate_average(grade_list):
    total = 0
    for grade in grade_list:
        total += int(grade)
    return total / len(grade_list)

def get_letter_grade(average):
    if average >= 97:
        return "A+"
    elif average >= 93:
        return "A"
    elif average >= 90:
        return "A-"
    elif average >= 87:
        return "B+"
    elif average >= 83:
        return "B"
    elif average >= 80:
        return "B-"
    elif average >= 77:
        return "C+"
    elif average >= 73:
        return "C"
    elif average >= 70:
        return "C-"
    elif average >= 67:
        return "D+"
    elif average >= 63:
        return "D"
    elif average >= 60:
        return "D-"
    else:
        return "F"

if __name__ == "__main__":
    main()