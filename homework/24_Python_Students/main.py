import math


def average(grades):
    return sum(grades) / len(grades) if grades else None


def average_text(grades):
    value = average(grades)
    return f"{value:.1f}" if value is not None else "N/A"


def add_student(students, name):
    name = name.strip()
    if not name:
        raise ValueError("Անունը չի կարող դատարկ լինել")
    if name in students:
        raise ValueError(f"{name} արդեն կա")
    students[name] = []


def add_grade(students, name, grade):
    if name not in students:
        raise ValueError(f"Ուսանող {name} չի գտնվել")
    if not math.isfinite(grade) or not 0 <= grade <= 100:
        raise ValueError("Գնահատականը պետք է 0–100 լինի")
    students[name].append(grade)


def delete_student(students, name):
    if name not in students:
        raise ValueError(f"Ուսանող {name} չի գտնվել")
    del students[name]


def delete_grade(students, name, position):
    if name not in students:
        raise ValueError(f"Ուսանող {name} չի գտնվել")
    if not students[name]:
        raise ValueError(f"{name} չունի գնահատականներ")
    if not 1 <= position <= len(students[name]):
        raise ValueError("Գնահատականի համարը սխալ է")
    return students[name].pop(position - 1)


def statistics(students):
    averages = [average(grades) for grades in students.values() if grades]
    return {
        "count": len(students),
        "group_average": sum(averages) / len(averages) if averages else None,
        "excellent": sum(value > 90 for value in averages),
        "without_grades": sum(not grades for grades in students.values()),
    }


def best_students(students):
    graded = [(name, average(grades)) for name, grades in students.items() if grades]
    if not graded:
        return []
    highest = max(value for _, value in graded)
    return [(name, value) for name, value in graded if math.isclose(value, highest)]


def sorted_students(students):
    return sorted(students.items(), key=lambda item: (
        average(item[1]) is None,
        -(average(item[1]) if item[1] else 0),
        item[0],
    ))


def below_average(students, threshold):
    if not math.isfinite(threshold) or not 0 <= threshold <= 100:
        raise ValueError("Շեմը պետք է 0–100 լինի")
    # N/A students are included, matching the assignment example.
    return [(name, grades) for name, grades in students.items()
            if not grades or average(grades) < threshold]


def show_students(entries):
    if not entries:
        print("Ուսանողներ չկան")
    for name, grades in entries:
        print(f"{name} → {grades} → Միջին: {average_text(grades)}")


MENU = """
1 — Ավելացնել ուսանող
2 — Ավելացնել գնահատական
3 — Ցույց տալ բոլոր ուսանողներին
4 — Ցույց տալ վիճակագրությունը
5 — Նշել լավագույն ուսանողին
6 — Ջնջել ուսանող
7 — Ջնջել գնահատական
8 — Սորտավորել ուսանողներին ըստ միջինի
9 — Փնտրել միջինը ցածր ուսանողներ
0 — Ելք
"""


def main():
    students = {"Արամ": [90, 85, 100], "Աննա": [75, 88], "Կարեն": []}
    while True:
        try:
            print(MENU)
            choice = input("Ընտրեք գործողությունը: ").strip()
            if choice == "0":
                print("Ցտեսություն")
                break
            if choice == "1":
                name = input("Անուն: ").strip()
                add_student(students, name)
                print(f"Նոր ուսանող {name} ավելացվեց")
            elif choice == "2":
                name = input("Անուն: ").strip()
                grade = float(input("Գնահատական (0–100): "))
                add_grade(students, name, grade)
                print(f"{name}ին ավելացվեց գնահատական {grade:g}")
            elif choice == "3":
                show_students(list(students.items()))
            elif choice == "4":
                stats = statistics(students)
                mean = f"{stats['group_average']:.1f}" if stats['group_average'] is not None else "N/A"
                print(f"Ընդհանուր ուսանողներ: {stats['count']}")
                print(f"Խմբի միջին գնահատականը: {mean}")
                print(f"Գերազանցիկներ: {stats['excellent']}")
                print(f"Ուսանողներ առանց գնահատականի: {stats['without_grades']}")
            elif choice == "5":
                best = best_students(students)
                if not best:
                    print("Գնահատականներ չկան")
                for name, value in best:
                    print(f"Լավագույն ուսանող՝ {name} (միջին {value:.1f})")
            elif choice == "6":
                name = input("Անուն: ").strip()
                delete_student(students, name)
                print(f"{name} ջնջվեց")
            elif choice == "7":
                name = input("Անուն: ").strip()
                if name not in students or not students[name]:
                    raise ValueError("Ուսանողը չի գտնվել կամ գնահատականներ չունի")
                for index, grade in enumerate(students[name], 1):
                    print(f"{index} — {grade:g}")
                position = int(input("Ջնջվող գնահատականի համարը: "))
                deleted = delete_grade(students, name, position)
                print(f"{name}ից ջնջվեց գնահատական {deleted:g}")
            elif choice == "8":
                show_students(sorted_students(students))
            elif choice == "9":
                threshold = float(input("Միջինը ցածր քան (0–100): "))
                show_students(below_average(students, threshold))
            else:
                print("Ընտրեք 0–9 գործողություն")
        except ValueError as error:
            print(f"Սխալ: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nՑտեսություն")
            break


if __name__ == "__main__":
    main()
