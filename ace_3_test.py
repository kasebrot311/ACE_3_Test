#score dictionary with upper limits
limits = {
    "Attention"     : 18,
    "Memory"        : 26,
    "Fluency"       : 14,
    "Language"      : 26,
    "Visospatial"   : 16 
    }

#empty dictionary to store answers 
user_answers = {}

#loop through the categories with maximums 
for category, maximum in limits.items():

    while True:
        try:
            limits = int(input(f"What is the {category} score? (0-{maximum}): "))

            if 0 <= limits <= maximum:
                user_answers[category] = limits
                break

            else:
                print(f"Please enter a score between 0 and {maximum}.")

        except ValueError:
            print("Not an integer! Please enter an integer.")

#calculate the total 
ace_score = sum(user_answers.values())

# Display the result
print("The ACE score is:", ace_score)

if ace_score > 88:
    print("The ACE score is within the normal range.")

elif ace_score > 83:
    print("The ACE score is borderline or inconclusive. Further evaluation is needed.")

else:
    print("The ACE score is below the normal range. Further clinical assessment may be needed.")
