def check_voting_eligibility():
    age = int(input("Enter your age: "))

    if age >= 18:
        print("You are eligible to vote.")
    else:
        print(f"You will be eligible to vote in {18 - age} years.")

check_voting_eligibility()

