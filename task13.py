scores = {
    "Aigerim": 85,
    "Timur": 52,
    "Nurlan": 60,
    "Dana": 47,
}

for name, score in scores.items():
    if score >= 60:
        print(f"{name}: Passed")
    else:
        print(f"{name}: Failed")