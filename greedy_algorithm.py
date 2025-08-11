# Definition of Teacher class
class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = set(can_teach_subjects)
        self.assigned_subjects = set()  

def create_schedule(subjects, teachers):
    """
    Create a schedule using a greedy algorithm to cover all subjects with a minimal number of teachers.
    
    Args:
        subjects (set): Set of subjects to cover.
        teachers (list of Teacher): List of available teachers.
        
    Returns:
        list of Teacher with assigned_subjects filled, or None if coverage is impossible.
    """
    uncovered = set(subjects)
    selected_teachers = []

    while uncovered:
        # Choose the teacher who covers the most uncovered subjects
        # If tie, choose the youngest teacher
        best_teacher = None
        best_covered = set()

        for teacher in teachers:
            can_cover = teacher.can_teach_subjects.intersection(uncovered)
            if len(can_cover) > len(best_covered):
                best_teacher = teacher
                best_covered = can_cover
            elif len(can_cover) == len(best_covered) and len(can_cover) > 0:
                if teacher.age < best_teacher.age:
                    best_teacher = teacher
                    best_covered = can_cover

        if not best_teacher or not best_covered:
            # No teacher can cover any of the remaining subjects
            return None

        # Assign subjects to the chosen teacher
        best_teacher.assigned_subjects.update(best_covered)
        uncovered.difference_update(best_covered)
        selected_teachers.append(best_teacher)

        # Remove chosen teacher from the list to avoid reuse
        teachers.remove(best_teacher)

    return selected_teachers


if __name__ == '__main__':
    subjects = {'Mathematics', 'Physics', 'Chemistry', 'Computer Science', 'Biology'}

    teachers = [
        Teacher('Oleksandr', 'Ivanenko', 45, 'o.ivanenko@example.com', {'Mathematics', 'Physics'}),
        Teacher('Maria', 'Petrenko', 38, 'm.petrenko@example.com', {'Chemistry'}),
        Teacher('Serhii', 'Kovalenko', 50, 's.kovalenko@example.com', {'Computer Science', 'Mathematics'}),
        Teacher('Natalia', 'Shevchenko', 29, 'n.shevchenko@example.com', {'Biology', 'Chemistry'}),
        Teacher('Dmytro', 'Bondarenko', 35, 'd.bondarenko@example.com', {'Physics', 'Computer Science'}),
        Teacher('Olena', 'Hrytsenko', 42, 'o.grytsenko@example.com', {'Biology'}),
    ]

    schedule = create_schedule(subjects, teachers.copy())

    if schedule:
        print("Class Schedule:")
        for teacher in schedule:
            assigned = ', '.join(teacher.assigned_subjects)
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} years old, email: {teacher.email}")
            print(f"   Teaches subjects: {assigned}\n")
    else:
        print("It is impossible to cover all subjects with the available teachers.")
