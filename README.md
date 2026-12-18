# ACE_3_Test
A [Streamlit](https://docs.streamlit.io/?utm_source=chatgpt.com) app that aids with the evaluation of the Addenbrooke's Cognitive Examination 3 (ACE-3) test for cognitive impairement. 
Users enter scores for five different cognitive assessment categories.
The programme calculates the total of these five scores out of 100.
The total is then compared against predefined score boundaries, and a corresponding result message is displayed.

# User Documentation 
## Step 1 - Open the app 
Click [this link](https://ace3test-qjvdojgemlznzeuzwhqzam.streamlit.app/) to launch the app in your browser.
## Step 2 - Enter the five scores
For each of the 5 questions enter the score. 
Custom boundaries are in place for each question. 
Users can enter the number manually or use the ➖ or ➕ buttons to adjust. 
## Step 3 - Calculate Results 
Once all 5 questions have been answered you should press the 'calculate results' button on the bottom of the page. 
This will then total the results and give a recommendation. 
## Step 4 - Update Results
You can update the 5 score results, to refresh your calculations press the 'calculate results' button and it will refresh the calculation and recommendation. 
![User Screenshot](guide-assets/Ace3.png)
**Figure 1:** User Screenshot showing the app when first loaded

# Technical Documentation
## Requirements 
I used Visual Studio Code to write and edit the application using Python.
I used the Streamlit library to create the interactive web interface, allowing users to enter scores and view results.
The completed application can be accessed through a web browser.
To run the application locally, Python 3 and the Streamlit library must be installed.

## Code Flow 
### 1. Import streamlit
Firstly, the application imports the Streamlit library as st, allowing Streamlit functions to be used throughout the programme.
The application then uses st.title() and st.caption() to display the title and description at the top of the page.

### 2. Question Function
The question function, request_score(), creates the input fields for the five assessment categories.
It takes two parameters: the category name and the maximum score allowed for that category.
The function uses Streamlit's st.number_input() to allow users to enter their scores.
The minimum score is set to 0, while the maximum is determined by the category.
The step value is set to 1, restricting users to whole numbers.
The function then returns the score entered by the user.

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
The main function controls the overall flow of the application.
Firstly, it creates a dictionary called limits, which stores the five assessment categories and their maximum permitted scores.
It then creates an empty dictionary called user_answers to store the scores entered by the user.
Next, the programme uses a for loop to iterate through the five categories stored in the limits dictionary.
For each category, it calls the question function, passing through the category name and maximum score.
The user's answer is then stored in the user_answers dictionary.
Using a loop means I don't have to repeat the same code five times for each category.
Finally, when the user presses the 'Calculate Results' button, the programme uses the sum() function to add together the five scores.
The total is then passed to the answer function, which displays the score and corresponding interpretation.

## Running the application locally 
To run the application locally:
1. Ensure Python 3 is installed.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Install Streamlit using pip install streamlit. if not already installed]
5. Run the application using streamlit run streamlit_app.py 
6. The application should automatically open in a web browser.
Once running, users can enter their scores and calculate the results.

