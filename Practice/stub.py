def convert_to_score(letter):
    if letter == "A+":
        return 97
    elif letter == "A":
        return 93
    elif letter == "A-":
        return 90
    elif letter == "B+":
        return 87
    elif letter == "B":
        return 83
    elif letter == "B-":
        return 80
    else:
        return 60

def average_score(grades_list):
    sum = 0
    count = 0
    for grade in grades_list:
        sum += convert_to_score(grade)
        count += 1
    return sum / count

grades = ["B", "B+", "C", "A", "B-", "B", "A+", "A-", "C+", "C", "B"]
print("Average Score: ", round(average_score(grades), 2))