# ACE_3_Test
A [Streamlit](https://docs.streamlit.io/?utm_source=chatgpt.com) app that aids with the evaluation of the Addenbrooke's Cognitive Examination 3 (ACE-3) test for cognitive impairement. 
The users enter the scores for 5 different skill tests. 
The programme then takes the 5 scores and totals them. 
The total is then compared against a boundary, and message is displayed based on the total score. 

# User Documentation 
## Step 1 - Open the app 
Click [this link](https://ace3test-qjvdojgemlznzeuzwhqzam.streamlit.app/) to launch the app in your browser.
## Step 2 - enter the 5 different scores 
For each of the 5 questions enter the score. 
Custom boundaries are in place for each question. 
Users can enter the number manually or use the ➖ or ➕ buttons to adjust. 
## Step 3 - Calculate Results 
Once all 5 questions have been answered you should press the 'calculate results' button on the bottom of the page. 
This will then total the results and give a recommendation. 
## Step 4 - update Results
You can update the 5 score results, to refresh your calculations press the 'calculate results' button and it will refresh the calcualtion and recommendation. 
![User Screenshot](guide-assets/Ace3.png)
**Figure 1:** User Screenshot showing the app when first loaded

# Technical Documentation
## Requirements 
I used Visual Studio Code to write and edit the application using Python.
I used the Streamlit library to create the interactive web interface, allowing users to enter scores and view results.
The completed application can be accessed through a web browser.
To run the application locally, Python 3 and the Streamlit library must be installed.

## code flow 
### 1. Import streamlit
Firstly the app installs streamlist as st to use throughout the app, for app visualisation.
It creates the title and caption of the app. 

### 2. Question Function
Next, the programme uses a for loop to iterate through the five categories stored in the limits dictionary.
For each category, it calls the question function, passing through the category name and maximum score.
The user's answer is then stored in the user_answers dictionary.
Using a loop means I don't have to repeat the same code five times for each category.

### 3. Answer Function 
The answer function uses if, elif and else statements to compare the total score against the defined boundaries.
This is an example of selection because the programme chooses which message to display depending on the total score.

Streamlit displays the results using different coloured messages:
- Green (st.success) for scores between 89 and 100.
- Yellow (st.warning) for scores between 84 and 88.
- Red (st.error) for scores of 83 or below.

**89-100 - Results within normal range**

![Score in normal range](guide-assets/normal_range.png)

**Figure 2:** User Screenshot showing the message display when score is 89-100 - results within normal range

**84-88 - Results inconclusive** 

![Score inconclusive](guide-assets/inconclusive.png)

**Figure 3:** User Screenshot showing the message display when score is 84-88 - results inconclusive. 

**83 and below - Results below normal range**

![Score below normal range](guide-assets/below.png)

**Figure 4:** User Screenshot showing the message display when scores 83 or below - results below normal range.

### 4. Main Function 
The main part of the app sets out a dictionary that holds the five skill categories, and the upper limits that are used to determine the maximum user input for that category. 

It then creates an empty dictionary to store the users answers. 

Next it creates the 5 questions for the user to answer on the screen. 

Lastly it calculates the total of the five skill questions when the user presses the 'calculate results' button on the bottom of the page. 
Once the button is pressed the total score will be displayed, accompanied with the results interpretation set out in the answer function. 
