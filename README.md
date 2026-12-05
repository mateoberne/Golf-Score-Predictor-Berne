# Golf Score Predictor

**CIS 3400 – Advanced Programming**  
**Project 2 – Deliverable 1: Proposal & Design**  
**Chosen Option:** Option 1 – Machine Learning Predictive Web Application

**Prototype Due:** November 23, 2026

## 1. Problem and Intended Users

Golf can be difficult, especially for beginners (like me). Many golfers want to know what score they might shoot based on their playing statistics.

For my project, I want to create a simple application that predicts a golfer's score for 18 holes.

The intended users are beginner and amateur golfers who want to understand their game and see how different statistics can affect their scores.

## 2. Chosen Project Option

I chose Option 1 – Machine Learning Predictive Web Application.

I will use Python and machine learning to predict golf scores. I will create a simple web application using Streamlit where users can enter their golf statistics and receive a predicted score.

## 3. Planned Features and Technologies

The application will allow users to:

- Enter their average driving distance.
- Enter how many fairways they hit.
- Enter how many greens in regulation they hit.
- Enter their total number of putts.
- Enter their golf handicap.
- Click a button to predict their 18-hole score.
- View previous predictions.

### Technologies

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| pandas | Organize the data |
| scikit-learn | Train the prediction model |
| Streamlit | Create the web application |
| joblib | Save the trained model |
| SQLite | Save previous predictions |
| Jupyter Notebook | Train and test the model |

## 4. Data, Model, and Application Architecture

I plan to find a golf dataset with information about player statistics and final scores.

If I cannot find a suitable dataset, I will create sample data for this project. Predictions using sample data will only be for demonstration.

I will use pandas to prepare the data and scikit-learn to train a Random Forest regression model.

The application will work like this:

1. The user enters their golf statistics.
2. The application checks the inputs.
3. The machine learning model predicts a score.
4. The predicted score appears on the screen.
5. The user can save and view previous predictions.

### Planned Project Files

- `train_model.ipynb` – Train the prediction model.
- `golf_predictor.py` – Python class that makes predictions.
- `app.py` – Streamlit web application.
- `database.py` – Save and load previous predictions.
- `golf_model.joblib` – Saved machine learning model.
- `README.md` – Project information and instructions.

## 5. Preliminary Interface Sketch

### Golf Score Predictor

**Average driving distance:** 230 yards

**Fairways hit:** 6

**Greens in regulation:** 4

**Total putts:** 36

**Golf handicap:** 25

**[ PREDICT SCORE ]**

**Predicted 18-hole score: 98**

*This is only an example result.*

**[ VIEW PREVIOUS PREDICTIONS ]**

## 6. Implementation Sequence and Milestones

| Date | Planned Work |
|---|---|
| November 16 | Submit project proposal |
| November 17–19 | Find or create data and train model |
| November 20–22 | Build the Streamlit application |
| November 23 | Show working prototype |
| November 24–30 | Add prediction history |
| December 1–7 | Test and fix errors |
| December 8 | Submit final project |

For the prototype, I want users to be able to enter their statistics and receive a predicted score.

For the final project, I want a complete application with a simple interface and prediction history.

## 7. Anticipated Challenges

Some challenges I might face are:

- Finding good golf data.
- Training the machine learning model.
- Connecting the model to Streamlit.
- Saving previous predictions.
- Fixing errors in the code.

I will test the application while building it and try to fix any problems.

## 8. AI Development Plan and Disclosure

I plan to use AI to help me understand Python code, fix errors, and build parts of my application.

I will review and test the code to make sure I understand how it works. I will also explain how I used AI in my final submission.




## DELIVERABLE 2 – WORKING PROTOTYPE

### Completed and Working

- Created a sample golf dataset.
- Trained a Random Forest machine learning model.
- Created a Streamlit web application.
- Connected the application to the prediction model.
- Successfully tested the score prediction feature.

### Prototype Screenshot

![Working Prototype](prototype.png)

### How to Run

Install the required libraries:

`python3 -m pip install -r requirements.txt`

Run the application:

`python3 -m streamlit run app.py`

### Remaining Work

- Add an SQLite database.
- Save and display previous predictions.
- Improve the application design and loading speed.
- Complete additional testing.

### AI Disclosure

I used AI to help develop the code, create sample data, and build the application. I tested the prototype on my computer. The model currently uses synthetic data for demonstration purposes.



# ⛳ Golf Performance Analyzer

### CIS 3400 – Advanced Programming
### Deliverable 3 – Final Project
**Developer:** Mateo Berne  
**College:** Catawba College

## Live Application

Try the completed application here:

https://golfperformanceapp.streamlit.app

The application is available on computers, tablets, and smartphones. No installation is required to use the online version.

## 1. Project Description

The Golf Performance Analyzer is a web application that uses machine learning to predict an 18-hole golf score based on a player's statistics.

I recently started playing golf, and I wanted to create an application that helps me understand my performance and identify which areas of my game need improvement.

The application is designed for beginner and amateur golfers who want to improve their scores, understand their statistics, and explore different ways to reach their scoring goals.

## 2. Main Features

- Predict an 18-hole golf score.
- Analyze individual golf statistics.
- Receive personalized practice recommendations.
- Simulate changes using the What-If Simulator.
- Compare original and simulated scores.
- Identify which statistical improvement has the biggest impact.
- Set scoring goals, such as breaking 100, 90, or 80.
- Save predictions using a SQLite database.
- View prediction history and charts.
- Download prediction history as a CSV file.
- View information about the machine learning model.
- Access the application from a smartphone.
- Keep prediction history separated between visitor sessions.

## 3. Application Architecture

The following diagram shows how the different parts of the application work together.

```mermaid
flowchart TD
    A[Golf Dataset] --> B[Data Preparation]
    B --> C[Random Forest Training]
    C --> D[Saved Machine Learning Model]
    E[User Inputs] --> F[Streamlit Interface]
    F --> G[Python GolfPredictor]
    D --> G
    G --> H[Score Prediction]
    H --> I[Performance Analysis]
    H --> J[What-If Simulator]
    H --> K[SQLite Database]
    K --> L[Prediction History]
    L --> M[Charts and CSV Export]
```

The user enters golf statistics into the Streamlit interface. Python sends these statistics to the trained machine learning model.

The model returns a predicted score. The application then displays performance information, recommendations, and improvement opportunities.

The original prediction is saved in a SQLite database so the user can review and download previous predictions.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| Pandas | Data processing and analysis |
| NumPy | Numerical calculations |
| Scikit-learn | Machine learning model |
| Random Forest | Golf score prediction |
| Joblib | Saving and loading the trained model |
| SQLite | Storing prediction history |
| GitHub | Code storage and documentation |
| VS Code | Application development |
| Streamlit Community Cloud | Online deployment |

## 5. Dataset and Machine Learning

The project uses a synthetic dataset containing 2,000 golf rounds.

Synthetic data is artificially generated data rather than information collected from actual golf rounds.

The machine learning model uses five input features:

1. Driving distance
2. Fairways hit
3. Greens in regulation
4. Total putts
5. Golf handicap

The model uses Random Forest Regression. Random Forest combines multiple decision trees to produce a prediction.

The prototype reported a Mean Absolute Error (MAE) of approximately 2.59 strokes on synthetic test data.

This means the predictions were approximately 2.59 strokes away from the synthetic target scores on average.

This result does not guarantee the same accuracy for real golf rounds.

## 6. What-If Simulator

The What-If Simulator allows users to change their golf statistics and see how those changes affect their predicted score.

For example, a golfer can explore what might happen if they hit more fairways, reach more greens, or reduce their total number of putts.

The application displays:

- Original predicted score
- New predicted score
- Estimated strokes saved
- Percentage improvement
- Individual statistical impact
- Explanations of why each change matters
- Recommended practice areas

This feature helps golfers decide which parts of their game they should focus on improving.

## 7. Project Files

| File | Description |
|---|---|
| app.py | Main Streamlit application |
| golf_predictor.py | Machine learning prediction logic |
| golf_data.csv | Synthetic golf dataset |
| golf_model.joblib | Saved machine learning model |
| train_model.ipynb | Model training notebook |
| requirements.txt | Required Python libraries |
| .streamlit/config.toml | Application theme settings |
| README.md | Final project documentation |

The SQLite database is created automatically when the application runs.

## 8. Installation and Execution

The easiest way to access the application is through the public website:

https://golfperformanceapp.streamlit.app

To run the application locally, follow these steps.

### Step 1: Clone the repository

```bash
git clone https://github.com/mateoberne/Golf-Score-Predictor-Berne.git
```

### Step 2: Open the project folder

```bash
cd Golf-Score-Predictor-Berne
```

### Step 3: Install the required libraries

Python 3.12 is recommended to match the successful cloud deployment environment.

```bash
python3 -m pip install -r requirements.txt
```

### Step 4: Run the application

```bash
python3 -m streamlit run app.py
```

The application should open in your web browser.

## 9. Application Testing

Several tests were completed to check that the application works correctly.

### Test 1: Standard Score Prediction

Input:

- Driving distance: 230 yards
- Fairways hit: 6
- Greens in regulation: 4
- Total putts: 36
- Handicap: 25

Result:

- Predicted score: 97
- Relative to par: +25
- Strokes needed to break 90: 8

Status: PASSED

### Test 2: What-If Simulator

The original golf statistics were changed to simulate better performance.

| Statistic | Original | Improved |
|---|---:|---:|
| Driving distance | 230 | 250 |
| Fairways hit | 6 | 9 |
| Greens in regulation | 4 | 8 |
| Total putts | 36 | 30 |

Result:

- Original prediction: 97
- New prediction: 89
- Estimated strokes saved: 8
- Predicted improvement: 8.2%

The application also displayed explanations and comparison charts.

Status: PASSED

### Test 3: Extreme Input Values

This test checked how the application handles extreme values.

Input:

- Driving distance: 100 yards
- Fairways hit: 0
- Greens in regulation: 0
- Total putts: 60
- Handicap: 54

Result:

- Predicted score: 128
- No visible errors or crashes

The application successfully handled the extreme input values.

Status: PASSED

### Test 4: Simulation Without Changes

The What-If Simulator was tested without changing any statistics.

Result:

- Original prediction: 128
- New prediction: 128
- Strokes saved: 0

The application correctly explained that no statistics were changed.

Status: PASSED

### Test 5: Prediction History

The prediction history was checked after completing multiple predictions.

The application successfully saved and displayed previous predictions using the SQLite database.

Status: PASSED

### Test 6: CSV Export

The prediction history was downloaded as a CSV file.

The exported file contained the saved golf statistics and predicted scores.

Status: PASSED

### Test 7: Mobile Functionality

The public application was opened on an iPhone using a QR code.

The website loaded successfully and was accessible from a mobile device.

Status: PASSED

### Test 8: Prediction History Privacy

The application was opened on a computer and an iPhone using the same player nickname.

The prediction histories were checked on both devices. Neither device displayed the other device's predictions.

Status: PASSED

## 10. Input Validation

The application uses sliders and number inputs with minimum and maximum values.

For example:

- Fairways hit: 0 to 14
- Greens in regulation: 0 to 18
- Driving distance: 100 to 350 yards
- Total putts: 18 to 60

These restrictions help prevent users from entering unexpected or unsupported values.

The application also displays helpful messages when users try to use the What-If Simulator before making an original prediction.

## 11. Technical Challenges

One of the biggest challenges was connecting the machine learning model, the web interface, and the database into one working application.

Another challenge was improving application speed. Model caching was added so the application does not need to reload the machine learning model every time a user changes something.

There was also a problem during online deployment. The first deployment used Python 3.14 and experienced dependency installation errors.

The application was deployed again using Python 3.12, which successfully resolved the startup problem.

Another issue was that some text was difficult to read in dark mode. A custom Streamlit configuration was added to provide a light theme with green and white colors.

These challenges helped me learn more about debugging, library compatibility, application performance, and online deployment.

## 12. AI Use Disclosure

I used ChatGPT as a generative AI tool during the development of this project.

AI helped me with:

- Generating and improving Python code.
- Developing the Streamlit interface.
- Understanding machine learning concepts.
- Debugging errors.
- Improving application performance.
- Developing the What-If Simulator.
- Preparing project documentation.
- Troubleshooting online deployment.

I reviewed and tested the application throughout development. When problems appeared, I worked with AI to understand the errors and make the necessary changes.

I also tested the application using normal inputs, extreme values, different simulations, CSV exports, and multiple devices.

This project helped me understand how AI can support programming while still requiring human testing, decision-making, and problem-solving.

## 13. Model Limitations

The machine learning model was trained using synthetic golf data rather than actual recorded golf rounds.

Golf scores can also be affected by factors that are not included in the current model, such as:

- Weather conditions
- Course difficulty
- Penalty strokes
- Short-game performance
- Playing conditions

The application is designed as an educational tool and performance simulator. It does not guarantee an exact golf score.

Prediction history is session-based and may not remain available after a visitor reconnects. Users can download their prediction history before leaving the application.

## 14. Future Improvements

If I had more time to develop this project, I would:

- Train the model using real golf statistics.
- Include more golf performance variables.
- Add individual player accounts.
- Allow golfers to record actual rounds.
- Compare predicted scores with actual scores.
- Improve personalized practice recommendations.
- Add more detailed performance charts.

## 15. Conclusion

This project helped me combine Python, machine learning, databases, and web development into one complete application.

I learned how to develop an idea, train a machine learning model, build a user interface, test different situations, solve technical problems, and deploy an application online.

The Golf Performance Analyzer combines my personal interest in golf with the programming skills I developed during this course.

## Try the Application

https://golfperformanceapp.streamlit.app

**Predict. Analyze. Improve.**
