#CSP - Flight Scheduling
flights = ["Flight 1", "Flight 2", "Flight 3"]
aircraft = ["Aircraft 1", "Aircraft 2"]
times = ["8:00 AM", "10:00 AM", "12:00 PM"]
crew = ["Crew 1", "Crew 2"]

maintenance = {
    "Aircraft 1": ["10:00 AM"],
    "Aircraft 2": []}

schedule = {}

def solve(i):
    if i == len(flights):
        return True

    flight = flights[i]

    for a in aircraft:
        for t in times:
            for c in crew:
                valid = True

                for x in schedule:
                    if schedule[x]["aircraft"] == a and schedule[x]["time"] == t:
                        valid = False

                    if schedule[x]["crew"] == c and schedule[x]["time"] == t:
                        valid = False

                if t in maintenance[a]:
                    valid = False

                if valid:
                    schedule[flight] = {
                        "aircraft": a,
                        "time": t,
                        "crew": c
                    }

                    if solve(i + 1):
                        return True

                    del schedule[flight]

    return False


if solve(0):
    print("FINAL FLIGHT SCHEDULE")
    print("---------------------")

    for f in flights:
        print(f, ":", schedule[f])
else:
    print("No valid schedule found.")
