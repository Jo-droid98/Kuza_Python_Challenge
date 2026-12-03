
scores = [95, 82, 67, 45, 20, -5, 105]

for score in scores:
    #Check whether the score is valid 
    if score < 0 or score > 100:
        print(f"Error: {score} is an invalid score. Must be between 0 and 100.")
        continue  # Skip to the next score

    #Print the letter equivalent to the grade
    if score >= 90:
        print(f"Score {score}: A — Excellent!")
    elif score >= 75:
        print(f"Score {score}: B — Good job!")
    elif score >= 60:
        print(f"Score {score}: C — Pass")
    elif score >= 40:
        print(f"Score {score}: D — Below average")
    else:
        print(f"Score {score}: F — Fail")

    # whether student has passed or failed
    if score >= 60:
        print("Status: Passed")
    else:
        print("Status: Failed")