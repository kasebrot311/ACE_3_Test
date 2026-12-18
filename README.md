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

## Technical Documentation
Technical documentation explains how the project works behind the scenes. It focuses on the technologies used, the structure of the code, and the steps required to install, run, and maintain the app. This section is written for developers.
### Clone the repo
To start working with the existing app, you can clone it. 
It allows you to view, edit, and run the app locally just as it exists online, while keeping your own changes separate, on your computer.
Use the copy button in the top-right corner of the code block below to copy the entire command, then paste it into your terminal to create a local copy of the project.

```bash
git clone https://github.com/kasebrot311/ACE_3_Test/.git
```
You can also open [Visual Studio Code](https://code.visualstudio.com/) manually and select `File/Open Folder' to find your cloned app.
