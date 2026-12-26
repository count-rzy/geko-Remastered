import unittest
from main import (add_student, add_grade, average, best_students, below_average,
                  delete_grade, delete_student, sorted_students, statistics)


class StudentTests(unittest.TestCase):
    def setUp(self):
        self.students = {"Արամ": [90, 85, 100], "Աննա": [75, 88], "Կարեն": []}

    def test_statistics_match_example(self):
        result = statistics(self.students)
        self.assertEqual(result["count"], 3)
        self.assertAlmostEqual(result["group_average"], 86.5833333333)
        self.assertEqual(result["excellent"], 1)
        self.assertEqual(result["without_grades"], 1)

    def test_add_and_duplicate(self):
        add_student(self.students, " Նոր ")
        self.assertEqual(self.students["Նոր"], [])
        with self.assertRaises(ValueError):
            add_student(self.students, "Նոր")
        with self.assertRaises(ValueError):
            add_student(self.students, "  ")

    def test_grade_boundaries(self):
        add_grade(self.students, "Կարեն", 0)
        add_grade(self.students, "Կարեն", 100)
        self.assertEqual(average(self.students["Կարեն"]), 50)
        for grade in [-1, 101, float("nan"), float("inf")]:
            with self.assertRaises(ValueError):
                add_grade(self.students, "Կարեն", grade)
        with self.assertRaises(ValueError):
            add_grade(self.students, "missing", 70)

    def test_delete_position(self):
        self.assertEqual(delete_grade(self.students, "Արամ", 2), 85)
        self.assertEqual(self.students["Արամ"], [90, 100])
        for position in [0, 3]:
            with self.assertRaises(ValueError):
                delete_grade(self.students, "Արամ", position)
        with self.assertRaises(ValueError):
            delete_grade(self.students, "Կարեն", 1)
        delete_student(self.students, "Աննա")
        self.assertNotIn("Աննա", self.students)

    def test_ties_sort_and_filter(self):
        tied = {"A": [100], "B": [100], "C": [], "D": [0]}
        self.assertEqual([name for name, _ in best_students(tied)], ["A", "B"])
        self.assertEqual([name for name, _ in sorted_students(tied)], ["A", "B", "D", "C"])
        self.assertEqual([name for name, _ in below_average(tied, 50)], ["C", "D"])

    def test_empty(self):
        self.assertIsNone(average([]))
        self.assertEqual(best_students({}), [])
        self.assertIsNone(statistics({})["group_average"])


if __name__ == "__main__":
    unittest.main()
