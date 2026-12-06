#CSP - Timetabling
classes = {
    "CN": ["Agn", "Bob"],
    "TOC": ["Agn", "Cia"],
    "AGA": ["Bob", "Deb"],
    "ML": ["Cia", "Deb"],
    "ANN": ["Agn", "Deb"]
}

times = ["9:00-10:00", "10:00-11:00", "11:00-12:00"]
rooms = ["A", "B", "C"]

schedule = {}

def solve(i):
    if i == len(classes):
        return True

    subject = list(classes.keys())[i]

    for time in times:
        for room in rooms:
            valid = True

            for old in schedule:
                old_time, old_room = schedule[old]

                if time == old_time and room == old_room:
                    valid = False

                if time == old_time:
                    for teacher in classes[subject]:
                        if teacher in classes[old]:
                            valid = False

            if valid:
                schedule[subject] = (time, room)

                if solve(i + 1):
                    return True

                del schedule[subject]

    return False


if solve(0):
    print("VALID TIMETABLE")
    print("-------------------------------")
    print("Class    Time             Room")

    for subject in schedule:
        time, room = schedule[subject]
        print(subject, "  ", time, "   ", room)
else:
    print("No valid timetable found.")
