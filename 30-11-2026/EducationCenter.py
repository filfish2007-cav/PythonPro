import re

import copy
from abc import ABC, abstractmethod


class ValidAge:
    def __init__(self, min_age, max_age):
        self.min_age = min_age
        self.max_age = max_age

    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("Вік має бути цілим числом")
        if not (self.min_age <= value <= self.max_age):
            raise ValueError(f"Вік має бути в межах від {self.min_age} до {self.max_age} років")
        setattr(instance, self.private_name, value)


class ValidEmail:
    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        if not isinstance(value, str):
            raise TypeError("Email має бути рядком")
        pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not re.match(pattern, value):
            raise ValueError(f"Некоректний формат email: '{value}'")
        setattr(instance, self.private_name, value)


class ValidAvgGrade:
    def __init__(self, min_grade=0, max_grade=100):
        self.min_grade = min_grade
        self.max_grade = max_grade

    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("Середній бал має бути числом")
        if not (self.min_grade <= value <= self.max_grade):
            raise ValueError(f"Середній бал має бути від {self.min_grade} до {self.max_grade}")
        setattr(instance, self.private_name, value)


class ValidHourlyRate:
    def __init__(self, min_rate=0):
        self.min_rate = min_rate

    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("Погодинна ставка має бути числом")
        if value <= self.min_rate:
            raise ValueError(f"Погодинна ставка має бути більшою за {self.min_rate}")
        setattr(instance, self.private_name, value)


class Person:
    age = ValidAge(min_age=16, max_age=100)
    email = ValidEmail()

    def __init__(self, name, surname, age, email):
        self._name = name
        self._surname = surname
        self.age = age      # без "_", щоб спрацював дескриптор ValidAge
        self.email = email  # без "_", щоб спрацював дескриптор ValidEmail

    def __str__(self):
        return f"Person(name={self._name}, surname={self._surname}, age={self.age}, email={self.email})"


class Student(Person):
    avg_grade = ValidAvgGrade(min_grade=0, max_grade=100)

    def __init__(self, name, surname, age, email, group_id, courses: list, avg_grade):
        super().__init__(name, surname, age, email)
        self.group_id = group_id
        self.courses = courses
        self.avg_grade = avg_grade

    def __lt__(self, other):
        if isinstance(other, Student):
            return self.avg_grade < other.avg_grade
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Student):
            return self.avg_grade > other.avg_grade
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.avg_grade == other.avg_grade
        return NotImplemented


class Teacher(Person):
    per_hour_rate = ValidHourlyRate(min_rate=0)

    def __init__(self, name, surname, age, email, specialty, experience_years, per_hour_rate):
        super().__init__(name, surname, age, email)
        self.specialty = specialty
        self.experience_years = experience_years
        self.per_hour_rate = per_hour_rate

    def __lt__(self, other):
        if isinstance(other, Teacher):
            return self.experience_years < other.experience_years
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Teacher):
            return self.experience_years > other.experience_years
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Teacher):
            return self.experience_years == other.experience_years
        return NotImplemented

class Administrator(Person):
    def __init__(self, name, surname, age, email, position, access_level):
        super().__init__(name, surname, age, email)
        self.position = position
        self.access_level = access_level

class Prototype(ABC):
    @abstractmethod
    def clone(self):
        pass


class CourseTemplate(Prototype):
    def __init__(self, title: str, credits: int, topics: list):
        self.title = title
        self.credits = credits
        self.topics = topics

    def clone(self):
        return copy.deepcopy(self)

    def __str__(self):
        return f"Course(title='{self.title}', credits={self.credits}, topics={self.topics})"


class StudyGroup(Prototype):
    def __init__(self, group_id: str, students: list[Student]):
        self.group_id = group_id
        self.students = students

    def clone(self):
        return copy.deepcopy(self)

    def __str__(self):
        names = [f"{s._name} {s._surname}" for s in self.students]
        return f"StudyGroup(id='{self.group_id}', students={names})"


class Curriculum(Prototype):
    def __init__(self, specialty: str, year: int, courses: list[CourseTemplate]):
        self.specialty = specialty
        self.year = year
        self.courses = courses

    def clone(self):
        return copy.deepcopy(self)

    def __str__(self):
        course_titles = [c.title for c in self.courses]
        return f"Curriculum(specialty='{self.specialty}', year={self.year}, courses={course_titles})"


### tests:
## valid objects:
s1 = Student("Іван", "Петренко", 20, "ivan@gmail.com", "CS-1", ["Python"], 85.5)
s2 = Student("Марія", "Коваль", 21, "maria@gmail.com", "CS-1", ["Python", "ООП"], 92.0)
t1 = Teacher("Олег", "Мельник", 42, "oleg@gmail.com", "Програмування", 12, 600)
t2 = Teacher("Анна", "Бондар", 35, "anna@gmail.com", "Бази даних", 7, 450)
admin = Administrator("Дмитро", "Ткач", 38, "admin@gmail.com", "Декан", 5)

print(s1)
print(t1)
print(s1 < s2)
print(t1 > t2)


## demonstration of validation errors through descriptors:

# ValueError: Вік має бути в межах від 16 до 100 років
# bad_person = Person("Тарас", "Шевченко", 12, "taras@gmail.com")

# ValueError: Некоректний формат email: 'taras_gmail.com'
# bad_email = Person("Тарас", "Шевченко", 25, "taras_gmail.com")

# ValueError: Середній бал має бути від 0 до 100
# bad_student = Student("Максим", "Сидоров", 19, "max@gmail.com", "CS-2", ["Math"], 150)

# ValueError: Погодинна ставка має бути більшою за 0
# bad_teacher = Teacher("Віктор", "Лисенко", 50, "viktor@gmail.com", "Фізика", 20, -100)


## setting attributes to trigger descriptor validation errors:

# TypeError: Середній бал має бути числом
# s1.avg_grade = "відмінно"

# ValueError: Вік має бути в межах від 16 до 100 років
# t1.age = 150

# ValueError: Погодинна ставка має бути більшою за 0
# t1.per_hour_rate = 0


# example of using the Prototype pattern to clone objects:
course_orig = CourseTemplate("Python Pro", 5, ["ООП", "Дескриптори"])
course_copy = course_orig.clone()
course_copy.topics.append("Патерни")

print("Оригінал курсу:", course_orig.topics)
print("Копія курсу:", course_copy.topics)


group_orig = StudyGroup("CS-1", [s1, s2])
group_copy = group_orig.clone()
group_copy.group_id = "CS-1-COPY"
group_copy.students.pop()

print("Оригінал групи:", len(group_orig.students))
print("Копія групи:", len(group_copy.students))

plan_orig = Curriculum("Інженерія ПЗ", 2025, [course_orig])
plan_copy = plan_orig.clone()
plan_copy.year = 2026
plan_copy.courses[0].credits = 8

print("Оригінал плану (кредити):", plan_orig.courses[0].credits)
print("Копія плану (кредити):", plan_copy.courses[0].credits)




