#set up for app
import streamlit as st 

st.title("ACE-3 Test")
st.caption("Enter the scores for the ACE-3 test to find out the results of the test and get a recommendation")

#Validate score function 
def validate_score(value, maximum):

    if not value.isdigit():
        raise ValueError("Not an integer! Please enter an integer.")
    else:
        value = int(value)

    if not (0 <= value <= maximum):
        raise ValueError(f"Please enter a score between 0 and {maximum}. ")

    return value

#question function
def request_score(category, maximum):
    while True:
        value = st.number_input(
            "Enter score",
            label=f"What is the {category} score? (0-{maximum})"
            step=1
        )
        try:
            vvalue = validate_score(value, maximum)
            return vvalue
        except ValueError as error:
            print(error)

#answer function
def evaluate_score(ace_score):
    print("The ACE score is:", ace_score)

    if ace_score > 88:
        print("The ACE score is within the normal range.")

    elif ace_score > 83:
        print("The ACE score is borderline or inconclusive. Further evaluation is needed.")

    else:
        print("The ACE score is below the normal range. Further clinical assessment may be needed.")

#define main function
def main():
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
        user_answers[category] = request_score(category, maximum)

    #calculate the total 
    ace_score = sum(user_answers.values())

    evaluate_score(ace_score)

main()
