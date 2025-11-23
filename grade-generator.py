#!/usr/bin/env python3

# This is a grade calculator for students to input their assignments,
# compute their final grade, GPA, pass/fail status, and identify resubmissions.

import csv

class Assignment:
    def __init__(self, name: str, category: str, grade: float, weight: float):
        self.name = name
        self.category = category.upper() 
        self.grade = grade
        self.weight = weight

    def weighted_grade(self):
        """Return weighted grade for this assignment"""
        return (self.grade / 100.0) * self.weight


class Student:
    def __init__(self):
        self.assignments = []

    def add_assignment(self, assignment: Assignment):
        self.assignments.append(assignment)

    def total(self):
        fa_total = sa_total = 0
        fa_weight = sa_weight = 0
        for a in self.assignments:
            if a.category == "FA":
                fa_total += a.weighted_grade()
                fa_weight += a.weight
            elif a.category == "SA":
                sa_total += a.weighted_grade()
                sa_weight += a.weight
        return fa_total, sa_total, fa_weight, sa_weight

    def final_grade_gpa(self):
        fa_total, sa_total, _, _ = self.total()
        total_grade = fa_total + sa_total
        gpa = (total_grade / 100.0) * 5.0
        return total_grade, gpa

    def score(self):
        fa_total, sa_total, fa_weight, sa_weight = self.total()
        fa_required = 0.5 * fa_weight
        sa_required = 0.5 * sa_weight
        if fa_total >= fa_required and sa_total >= sa_required:
            return "PASS"
        else:
            return "FAIL"

    def resubmissions(self):
        """Return list of FA assignments with raw grade < 50"""
        return [a for a in self.assignments if a.category == "FA" and a.grade < 50]

    def save_csv(self, filename="grades.csv"):
        with open(filename, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Assignment", "Category", "Grade", "Weight"])
            for a in self.assignments:
                writer.writerow([a.name, a.category, f"{a.grade:.2f}", f"{a.weight:.2f}"])
        print(f"\nSaved assignments to {filename}")


def get_valid_float(prompt, min_val=None, max_val=None):
    while True:
        try:
            val = float(input(prompt))
            if (min_val is not None and val < min_val) or (max_val is not None and val > max_val):
                print(f"Value must be between {min_val} and {max_val}.")
                continue
            return val
        except ValueError:
            print("Enter a valid number.")

def get_category():
    while True:
        cat = input("Enter category (FA/SA): ").strip().upper()
        if cat in ["FA", "SA"]:
            return cat
        print("Invalid category. Use FA or SA.")

def collect_assignments(student: Student):
    print("======== Enter assignments ========")
    FA_CAP = 60.0
    SA_CAP = 40.0
    current_fa_weight = 0
    current_sa_weight = 0

    while True:
        name = input("Assignment Name: ").strip()
        if name.lower() == "done":
            break

        category = get_category()

        grade = get_valid_float("Grade (0-100): ", 0, 100)

        while True:
            weight = get_valid_float("Weight (positive number): ", 0.01)
            if category == "FA" and (current_fa_weight + weight) > FA_CAP:
                print(f"Adding this would exceed FA cap {FA_CAP}%. Current FA weight: {current_fa_weight}")
                continue
            if category == "SA" and (current_sa_weight + weight) > SA_CAP:
                print(f"Adding this would exceed SA cap {SA_CAP}%. Current SA weight: {current_sa_weight}")
                continue
            break

        assignment = Assignment(name, category, grade, weight)
        student.add_assignment(assignment)

        if category == "FA":
            current_fa_weight += weight
        else:
            current_sa_weight += weight

        cont = input("Add another assignment? (y/n): ").strip().lower()
        if cont != 'y':
            break

def print_summary(student: Student):
    fa_total, sa_total, fa_w, sa_w = student.total()
    total_grade, gpa = student.final_grade_gpa()
    status = student.score()
    resubs = student.resubmissions()

    print("\n========= RESULTS =========")
    print(f"Total Formative: {fa_total:.2f} / {fa_w}")
    print(f"Total Summative: {sa_total:.2f} / {sa_w}")
    print(f"Total Grade: {total_grade:.2f}")
    print(f"GPA: {gpa:.2f}")
    print(f"Status: {status}")

    if resubs:
        print("\nResubmissions (FA < 50):")
        for a in resubs:
            print(f"- {a.name} ({a.grade}%)")
    else:
        print("\nNo resubmissions needed.")


def main():
    student = Student()
    collect_assignments(student)
    print_summary(student)
    student.save_csv()


if __name__ == "__main__":
    main()
