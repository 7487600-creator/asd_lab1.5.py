import random

class Student:
    def __init__(self, surname, name, group, avg_grade, plays_music):
        self.surname = surname
        self.name = name
        self.group = group
        self.avg_grade = avg_grade
        self.plays_music = plays_music

    def __str__(self):
        return f"{self.surname:<12} | {self.name:<10} | {self.group:<6} | {self.avg_grade:<3} | {'Так' if self.plays_music else 'Ні'}"

def interpolation_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high and target >= arr[low].avg_grade and target <= arr[high].avg_grade:
        if low == high:
            if arr[low].avg_grade == target:
                return low
            return -1
        
        pos = low + int(((target - arr[low].avg_grade) * (high - low)) / (arr[high].avg_grade - arr[low].avg_grade))

        if arr[pos].avg_grade == target:
            return pos
        if arr[pos].avg_grade < target:
            low = pos + 1
        else:
            high = pos - 1
            
    return -1

if __name__ == "__main__":
    students = []
    for i in range(20):
        students.append(Student(f"Студент_{i}", f"Ім'я_{i}", "Бст", 60 + i, i % 3 == 0))
    
    random.shuffle(students)
    
    students.sort(key=lambda s: s.avg_grade)

    for s in students:
        print(s)

    target_grade = 75
    
    index = interpolation_search(students, target_grade)
    
    if index != -1:
        if students[index].plays_music:
            students.pop(index)

    print("\n")
    for s in students:
        print(s)
