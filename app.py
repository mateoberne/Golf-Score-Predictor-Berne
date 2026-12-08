
import streamlit as st
import pandas as pd
import sqlite3
from uuid import uuid4
from pathlib import Path
from datetime import datetime
from golf_predictor import GolfPredictor

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Golf Performance Analyzer",
    page_icon="⛳",
    layout="wide"
)

# --------------------------------------------------
# MACHINE LEARNING MODEL
# --------------------------------------------------

@st.cache_resource
def load_predictor():
    return GolfPredictor()

predictor = load_predictor()

# --------------------------------------------------
# SQLITE DATABASE
# --------------------------------------------------

DB = Path(__file__).with_name("golf_history.db")

if "history_session_id" not in st.session_state:
    st.session_state["history_session_id"] = uuid4().hex

history_session_id = st.session_state["history_session_id"]


def initialize_database():
    with sqlite3.connect(DB) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS session_predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                date TEXT,
                player TEXT,
                distance REAL,
                fairways INTEGER,
                greens INTEGER,
                putts INTEGER,
                handicap REAL,
                score INTEGER
            )
        """)


def save_prediction(player, stats, score):
    with sqlite3.connect(DB) as conn:
        conn.execute("""
            INSERT INTO session_predictions
            (session_id, date, player, distance, fairways,
             greens, putts, handicap, score)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            history_session_id,
            datetime.now().strftime("%Y-%m-%d %H:%M"),
            player,
            *stats,
            int(score)
        ))


def get_history(player):
    with sqlite3.connect(DB) as conn:
        return pd.read_sql_query(
            """
            SELECT id, date, player, distance, fairways, greens,
                   putts, handicap, score FROM session_predictions
            WHERE player = ? AND session_id = ?
            ORDER BY id
            """,
            conn,
            params=(player, history_session_id)
        )


initialize_database()

# --------------------------------------------------
# VISUAL DESIGN
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: var(--background-color);
}

[data-testid="stMetric"] {
    background-color: #e0eee3;
    padding: 20px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #176b36;
}

h1, h2, h3 {
    color: #194d33;
}

.stButton > button,
.stFormSubmitButton > button {
    background-color: #176b36;
    color: white;
    border-radius: 8px;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 20px;
}

.stTabs [aria-selected="true"] {
    color: #176b36;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("⛳ Golf Analytics")

player = st.sidebar.text_input(
    "Player nickname",
    "Guest"
).strip() or "Guest"

target = st.sidebar.selectbox(
    "Your scoring goal",
    [100, 90, 80, 72]
)

st.sidebar.divider()

st.sidebar.write("### About This Project")
st.sidebar.write("CIS 3400 – Advanced Programming")
st.sidebar.write("Developed by Mateo Berne")
st.sidebar.caption("Machine Learning Project")

st.sidebar.divider()

st.sidebar.markdown(
    "[View GitHub Repository]"
    "(https://github.com/mateoberne/"
    "Golf-Score-Predictor-Berne)"
)

# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.title("⛳ Golf Performance Analyzer")

st.write(
    "Predict your score, analyze your game "
    "and discover how to improve."
)

tab1, tab2, tab3, tab4 = st.tabs([
    "🏌️ Score Predictor",
    "🎯 What-if Simulator",
    "📈 Prediction History",
    "🧠 About the Model"
])

# --------------------------------------------------
# TAB 1: SCORE PREDICTOR
# --------------------------------------------------

with tab1:

    st.header("Predict Your Next Round")

    st.write(
        "Enter your expected or average golf statistics "
        "to estimate your next 18-hole score."
    )

    with st.form("golf_form"):

        left, right = st.columns(2)

        with left:

            distance = st.slider(
                "Driving distance (yards)",
                100,
                350,
                230
            )

            fairways = st.slider(
                "Fairways hit",
                0,
                14,
                6
            )

            greens = st.slider(
                "Greens in regulation",
                0,
                18,
                4
            )

        with right:

            putts = st.slider(
                "Total putts",
                18,
                60,
                36
            )

            handicap = st.number_input(
                "Golf handicap",
                -5.0,
                54.0,
                25.0,
                step=0.1
            )

        submitted = st.form_submit_button(
            "Analyze My Game",
            width="stretch"
        )

    if submitted:

        stats = (
            distance,
            fairways,
            greens,
            putts,
            handicap
        )

        score = int(predictor.predict(*stats))

        st.session_state["result"] = {
            "stats": stats,
            "score": score,
            "player": player
        }

        st.session_state.pop("simulation", None)

        save_prediction(
            player,
            stats,
            score
        )

    result = st.session_state.get("result")

    if result and result["player"] == player:

        score = result["score"]
        d, f, g, p, h = result["stats"]

        st.divider()

        st.header("Your Performance Dashboard")

        a, b, c = st.columns(3)

        a.metric(
            "Predicted Score",
            score
        )

        b.metric(
            "Relative to Par",
            f"{score - 72:+d}"
        )

        c.metric(
            "Strokes to Break Goal",
            max(0, score - target + 1)
        )

        if score < target:

            st.success(
                f"Your predicted score of {score} "
                f"breaks {target}!"
            )

        else:

            st.info(
                f"Your current goal is to break {target}. "
                f"You need to reduce your predicted score "
                f"by {score - target + 1} strokes."
            )

        st.caption(
            "Relative-to-par calculations assume a par-72 course."
        )

        # PERFORMANCE RATING

        st.subheader("Predicted Performance Level")

        if score < 72:
            level = "Below Par"
        elif score < 80:
            level = "Advanced Performance"
        elif score < 90:
            level = "Strong Amateur Performance"
        elif score < 100:
            level = "Developing Amateur Performance"
        else:
            level = "Beginner Performance"

        st.write(f"**Performance category:** {level}")

        st.caption(
            "These are informal score categories, "
            "not official handicap classifications."
        )

        # PERFORMANCE BREAKDOWN

        st.subheader("Performance Breakdown")

        st.write(
            f"**Driving distance:** {d} yards"
        )

        st.write(
            f"**Fairway accuracy:** {f / 14:.0%}"
        )

        st.progress(f / 14)

        st.write(
            f"**Greens in regulation:** {g / 18:.0%}"
        )

        st.progress(g / 18)

        st.write(
            f"**Average putts per hole:** {p / 18:.2f}"
        )

        st.caption(
            "Fairway accuracy assumes 14 eligible fairways."
        )

        # PERSONALIZED RECOMMENDATIONS

        st.subheader(
            "Personalized Practice Recommendations"
        )

        recommendations = []

        if p > 36:

            recommendations.append(
                "Putting: Practice distance control, "
                "short putts and avoiding three-putts."
            )

        if f < 7:

            recommendations.append(
                "Driving accuracy: Focus on finding "
                "more fairways instead of maximizing distance."
            )

        if g < 6:

            recommendations.append(
                "Approach shots: Practice iron shots "
                "and improve distance control to hit more greens."
            )

        if d < 220:

            recommendations.append(
                "Driving distance: Work on consistent "
                "contact and swing efficiency."
            )

        if not recommendations:

            recommendations.append(
                "Focus on consistency, short-game skills "
                "and course management."
            )

        for recommendation in recommendations:

            st.write("• " + recommendation)

        st.caption(
            "Practice recommendations use simple golf "
            "performance rules rather than a separate AI model."
        )

        st.info(
            "Open the What-if Simulator to explore "
            "which statistical changes could lower your score."
        )

# --------------------------------------------------
# TAB 2: WHAT-IF SIMULATOR
# --------------------------------------------------

with tab2:

    st.header("What If You Improved Your Game?")

    result = st.session_state.get("result")

    if not result or result["player"] != player:

        st.info(
            "Make a prediction in the Score Predictor "
            "tab before using the simulator."
        )

    else:

        d, f, g, p, h = result["stats"]
        original = result["score"]

        st.write(
            "Change your golf statistics to explore "
            "how your predicted score could improve."
        )

        st.metric(
            "Current Predicted Score",
            original
        )

        simulator_key = str(result["stats"])

        with st.form("simulator_form"):

            new_d = st.slider(
                "New driving distance",
                100,
                350,
                int(d),
                key="distance_" + simulator_key
            )

            new_f = st.slider(
                "New fairways hit",
                0,
                14,
                int(f),
                key="fairways_" + simulator_key
            )

            new_g = st.slider(
                "New greens in regulation",
                0,
                18,
                int(g),
                key="greens_" + simulator_key
            )

            new_p = st.slider(
                "New total putts",
                18,
                60,
                int(p),
                key="putts_" + simulator_key
            )

            st.caption(
                "Your handicap remains unchanged "
                "during this simulation."
            )

            simulate = st.form_submit_button(
                "Simulate Improvement",
                width="stretch"
            )

        if simulate:

            new_score = int(predictor.predict(
                new_d,
                new_f,
                new_g,
                new_p,
                h
            ))

            changes = [
                (
                    "Driving Distance",
                    d,
                    new_d,
                    "yards",
                    (new_d, f, g, p, h),
                    "Longer drives can leave shorter "
                    "approach shots, making it easier "
                    "to reach the green.",
                    "Shorter drives can leave longer "
                    "and more difficult approach shots.",
                    False
                ),
                (
                    "Fairways Hit",
                    f,
                    new_f,
                    "fairways",
                    (d, new_f, g, p, h),
                    "Hitting more fairways provides "
                    "better lies and more controlled "
                    "approach shots.",
                    "Missing more fairways can create "
                    "difficult lies and increase the "
                    "need for recovery shots.",
                    False
                ),
                (
                    "Greens in Regulation",
                    g,
                    new_g,
                    "greens",
                    (d, f, new_g, p, h),
                    "Reaching more greens in regulation "
                    "creates additional birdie and par "
                    "opportunities and reduces the need "
                    "for difficult recovery shots.",
                    "Missing more greens increases "
                    "pressure on your short game.",
                    False
                ),
                (
                    "Putting",
                    p,
                    new_p,
                    "putts",
                    (d, f, g, new_p, h),
                    "Taking fewer putts reduces the "
                    "number of strokes needed to "
                    "complete each hole. Better putting "
                    "can also help avoid three-putts.",
                    "Taking more putts generally "
                    "makes it harder to achieve "
                    "a lower overall score.",
                    True
                )
            ]

            analysis = []

            for (
                name,
                old,
                new,
                unit,
                stats,
                positive,
                negative,
                lower_better
            ) in changes:

                if old == new:
                    continue

                individual_score = int(
                    predictor.predict(*stats)
                )

                impact = original - individual_score

                better = (
                    new < old
                    if lower_better
                    else new > old
                )

                analysis.append({
                    "name": name,
                    "old": old,
                    "new": new,
                    "unit": unit,
                    "impact": impact,
                    "explanation": (
                        positive if better else negative
                    )
                })

            st.session_state["simulation"] = {
                "player": player,
                "baseline": result["stats"],
                "original": original,
                "new_score": new_score,
                "analysis": analysis
            }

        simulation = st.session_state.get("simulation")

        if (
            simulation
            and simulation["player"] == player
            and simulation["baseline"] == result["stats"]
        ):

            original = simulation["original"]
            new_score = simulation["new_score"]
            analysis = simulation["analysis"]

            improvement = original - new_score

            st.divider()

            st.header("Simulation Results")

            a, b, c = st.columns(3)

            a.metric(
                "Original Prediction",
                original
            )

            b.metric(
                "New Prediction",
                new_score
            )

            c.metric(
                "Strokes Saved",
                improvement
            )

            comparison = pd.DataFrame({
                "Scenario": [
                    "Original",
                    "Simulated"
                ],
                "Score": [
                    original,
                    new_score
                ]
            })

            st.bar_chart(
                comparison.set_index("Scenario")
            )

            # OVERALL ANALYSIS

            st.divider()

            st.header("Your Performance Analysis")

            if improvement > 0:

                st.success(
                    f"Your simulated performance improved "
                    f"by {improvement} predicted strokes. "
                    f"Your score decreased from "
                    f"{original} to {new_score}."
                )

                percentage = (
                    improvement / original * 100
                    if original != 0 else 0
                )

                st.write(
                    f"This represents a "
                    f"**{percentage:.1f}% reduction** "
                    f"in your predicted total score."
                )

            elif improvement < 0:

                st.warning(
                    f"Your simulated score increased "
                    f"by {abs(improvement)} strokes. "
                    f"Some of these changes may have "
                    f"negatively affected your performance."
                )

            else:

                st.info(
                    "Your predicted score remained "
                    "the same after these changes."
                )

            # INDIVIDUAL STATISTICS ANALYSIS

            st.subheader(
                "What Changed and Why It Matters"
            )

            if not analysis:

                st.info(
                    "You did not change any statistics. "
                    "Adjust the sliders and simulate again."
                )

            for item in analysis:

                name = item["name"]
                old = item["old"]
                new = item["new"]
                unit = item["unit"]
                impact = item["impact"]
                explanation = item["explanation"]

                st.markdown(f"### {name}")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Before",
                    f"{old} {unit}"
                )

                col2.metric(
                    "After",
                    f"{new} {unit}"
                )

                col3.metric(
                    "Change",
                    f"{new - old:+g}"
                )

                st.write(
                    f"**Why it matters:** {explanation}"
                )

                if impact > 0:

                    st.success(
                        f"The machine learning model "
                        f"estimates that changing only "
                        f"this statistic could reduce "
                        f"your predicted score by "
                        f"{impact} strokes."
                    )

                elif impact < 0:

                    st.warning(
                        f"Changing only this statistic "
                        f"increased your predicted score "
                        f"by {abs(impact)} strokes."
                    )

                else:

                    st.info(
                        "Changing this statistic alone "
                        "did not affect the predicted score."
                    )

                st.divider()

            # BIGGEST IMPROVEMENT

            st.header(
                "What Made the Biggest Difference?"
            )

            positive_impacts = [
                item for item in analysis
                if item["impact"] > 0
            ]

            if positive_impacts:

                best = max(
                    positive_impacts,
                    key=lambda item: item["impact"]
                )

                best_name = best["name"]
                best_impact = best["impact"]

                st.success(
                    f"{best_name} produced the largest "
                    f"individual improvement, reducing "
                    f"your predicted score by "
                    f"{best_impact} strokes."
                )

                practice_advice = {
                    "Driving Distance": (
                        "Practice solid contact, swing "
                        "efficiency and consistent ball striking."
                    ),
                    "Fairways Hit": (
                        "Practice controlled tee shots "
                        "and prioritize accuracy over distance."
                    ),
                    "Greens in Regulation": (
                        "Practice your iron shots, "
                        "distance control and approach accuracy."
                    ),
                    "Putting": (
                        "Practice putts from different "
                        "distances, especially short putts "
                        "and longer putts that help "
                        "prevent three-putts."
                    )
                }

                st.write("### Recommended Practice Focus")

                st.write(
                    practice_advice.get(
                        best_name,
                        "Focus on consistency."
                    )
                )

                st.write(
                    f"Based on the changes you tested, "
                    f"{best_name.lower()} produced "
                    f"the greatest estimated benefit."
                )

            else:

                st.info(
                    "None of the individual changes "
                    "produced a lower predicted score."
                )

            # INDIVIDUAL IMPACT CHART

            if analysis:

                st.subheader(
                    "Individual Impact by Statistic"
                )

                impact_chart = pd.DataFrame([
                    {
                        "Statistic": item["name"],
                        "Strokes Saved": item["impact"]
                    }
                    for item in analysis
                ])

                st.bar_chart(
                    impact_chart.set_index("Statistic")
                )

                st.caption(
                    "Positive values represent fewer "
                    "predicted strokes. Negative values "
                    "represent additional predicted strokes."
                )

            # GOAL ANALYSIS

            st.divider()

            st.header("Your Scoring Goal")

            if new_score < target:

                st.success(
                    f"Your simulated score of {new_score} "
                    f"breaks your goal of {target}!"
                )

            else:

                remaining = new_score - target + 1

                st.write(
                    f"Your goal is to break {target}."
                )

                st.write(
                    f"With your simulated score of "
                    f"{new_score}, you still need to "
                    f"improve by **{remaining} strokes**."
                )

                st.write(
                    "Continue adjusting your statistics "
                    "to explore different ways to reach "
                    "your target."
                )

            st.caption(
                "Individual impacts are calculated "
                "by changing one statistic at a time. "
                "They may not add up to the total "
                "improvement because Random Forest "
                "models can capture interactions "
                "between statistics."
            )

            st.caption(
                "These predictions are based on "
                "synthetic training data and do not "
                "guarantee actual real-world improvement."
            )

# --------------------------------------------------
# TAB 3: PREDICTION HISTORY
# --------------------------------------------------

with tab3:

    st.header("Your Prediction History")

    st.write(
        "Review your previous predictions "
        "and compare your expected performance."
    )

    history = get_history(player)

    if history.empty:

        st.info(
            "No predictions have been saved yet."
        )

    else:

        a, b, c = st.columns(3)

        a.metric(
            "Total Predictions",
            len(history)
        )

        b.metric(
            "Best Prediction",
            int(history["score"].min())
        )

        c.metric(
            "Average Prediction",
            round(history["score"].mean(), 1)
        )

        if len(history) > 1:

            first_score = int(
                history["score"].iloc[0]
            )

            last_score = int(
                history["score"].iloc[-1]
            )

            change = first_score - last_score

            if change > 0:

                st.success(
                    f"Your latest predicted score is "
                    f"{change} strokes lower than "
                    f"your first prediction."
                )

            elif change < 0:

                st.warning(
                    f"Your latest predicted score is "
                    f"{abs(change)} strokes higher "
                    f"than your first prediction."
                )

            else:

                st.info(
                    "Your first and latest predicted "
                    "scores are the same."
                )

        st.subheader(
            "Predicted Scores Over Time"
        )

        chart = history[["score"]].copy()

        chart.index = range(
            1,
            len(chart) + 1
        )

        chart.index.name = "Prediction"

        st.line_chart(chart)

        st.subheader("Average Golf Statistics")

        a, b, c, d = st.columns(4)

        a.metric(
            "Driving Distance",
            f"{history['distance'].mean():.0f} yds"
        )

        b.metric(
            "Fairways Hit",
            f"{history['fairways'].mean():.1f}"
        )

        c.metric(
            "Greens in Regulation",
            f"{history['greens'].mean():.1f}"
        )

        d.metric(
            "Total Putts",
            f"{history['putts'].mean():.1f}"
        )

        st.subheader("Saved Statistics")

        display_history = history.drop(
            columns=["id", "player"]
        ).rename(columns={
            "date": "Date",
            "distance": "Driving Distance",
            "fairways": "Fairways Hit",
            "greens": "Greens in Regulation",
            "putts": "Putts",
            "handicap": "Handicap",
            "score": "Predicted Score"
        })

        st.dataframe(
            display_history,
            width="stretch"
        )

        st.download_button(
            "Download History as CSV",
            history.to_csv(index=False),
            "golf_prediction_history.csv",
            "text/csv"
        )

        st.caption(
            "These records are predicted scores, "
            "not verified scores from completed golf rounds."
        )

        st.caption(
            "History is limited to your current browser session and nickname. "
            "Download your CSV before refreshing or leaving. This is not a permanent account, "
            "so do not enter sensitive information."
        )

# --------------------------------------------------
# TAB 4: ABOUT THE MACHINE LEARNING MODEL
# --------------------------------------------------

with tab4:

    st.header(
        "How Does the Application Work?"
    )

    st.write("""
    This application uses a Random Forest regression
    model to predict an 18-hole golf score based on
    five golf performance statistics.

    The goal is to help beginner and amateur golfers
    better understand their expected performance
    and explore opportunities for improvement.
    """)

    a, b, c = st.columns(3)

    a.metric(
        "Training Dataset",
        "2,000 rounds"
    )

    b.metric(
        "Input Features",
        5
    )

    c.metric(
        "Prototype MAE",
        "2.59 strokes"
    )

    st.caption(
        "MAE stands for Mean Absolute Error. "
        "The prototype evaluation was performed "
        "using synthetic test data."
    )

    # MACHINE LEARNING EXPLANATION

    st.subheader("Random Forest Regression")

    st.write("""
    Random Forest is a machine learning algorithm
    that combines multiple decision trees.

    Each tree makes a prediction based on the
    input statistics. The model combines their
    predictions to estimate the final golf score.

    This allows the application to learn patterns
    between golf statistics and predicted scores.
    """)

    # APPLICATION ARCHITECTURE

    st.subheader("Application Architecture")

    st.code(
        "User Input\n"
        "    ↓\n"
        "Streamlit Web Interface\n"
        "    ↓\n"
        "Python GolfPredictor Class\n"
        "    ↓\n"
        "Random Forest Machine Learning Model\n"
        "    ↓\n"
        "Score Prediction & Performance Analysis\n"
        "    ↓\n"
        "SQLite Database\n"
        "    ↓\n"
        "Prediction History & Visualization"
    )

    st.subheader("Application Features")

    st.write("""
    - Interactive golf score predictions
    - Machine learning integration
    - Personalized practice recommendations
    - What-if performance simulations
    - Individual statistical impact analysis
    - Scoring goal analysis
    - SQLite database integration
    - Historical performance visualization
    - CSV data export
    - Cached model for faster performance
    """)

    # TRAINING DATA

    st.subheader("Training Dataset")

    data_path = Path(__file__).with_name(
        "golf_data.csv"
    )

    if data_path.exists():

        data = pd.read_csv(data_path)

        a, b = st.columns(2)

        a.metric(
            "Dataset Rows",
            len(data)
        )

        b.metric(
            "Dataset Columns",
            len(data.columns)
        )

        st.write(
            "Preview of the data used "
            "to train the machine learning model:"
        )

        st.dataframe(
            data.head(20),
            width="stretch"
        )

        with st.expander(
            "View Dataset Summary"
        ):

            st.dataframe(
                data.describe(),
                width="stretch"
            )

        st.download_button(
            "Download Training Dataset",
            data.to_csv(index=False),
            "golf_data.csv",
            "text/csv"
        )

    else:

        st.warning(
            "The training dataset file could not be found."
        )

    # MODEL LIMITATIONS

    st.subheader("Model Limitations")

    st.warning(
        "The current model was trained on synthetic "
        "golf data. The reported prediction error "
        "was measured on synthetic test data, "
        "not actual recorded golf rounds."
    )

    st.write("""
    Golf scores can also be affected by factors
    such as weather, course difficulty, penalties,
    short-game performance and playing conditions.

    These factors are not currently included
    in the machine learning model.

    The application is designed as an educational
    tool and performance simulator rather than
    a guaranteed prediction of actual golf scores.
    """)

    # TECHNOLOGIES

    st.subheader("Technologies Used")

    st.write("""
    **Python:** Application logic and calculations.

    **Streamlit:** Interactive web interface.

    **Scikit-learn:** Random Forest machine learning model.

    **Pandas:** Dataset processing and analysis.

    **Joblib:** Loading the trained machine learning model.

    **SQLite:** Storing previous score predictions.

    **GitHub:** Source code and project documentation.
    """)

    st.subheader("Project Repository")

    st.markdown(
        "[View Project on GitHub]"
        "(https://github.com/mateoberne/"
        "Golf-Score-Predictor-Berne)"
    )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Golf Performance Analyzer | "
    "CIS 3400 – Advanced Programming | "
    "Developed by Mateo Berne | 2026"
)
