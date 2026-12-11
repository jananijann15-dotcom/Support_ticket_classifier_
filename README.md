
# TicketAI - Support Ticket Classifier

TicketAI is an interactive support intelligence application that classifies customer tickets, estimates prediction confidence, detects urgency, and provides support analytics through a Streamlit dashboard.

The classifier combines TF-IDF text features with Logistic Regression. Urgency is assigned separately using keyword-based rules.

## Features

- Classify support ticket descriptions into ticket categories
- Display prediction confidence and category probability breakdowns
- Detect high, medium, or low urgency using keyword rules
- Explore ticket categories, priorities, statuses, products, and satisfaction ratings
- Review, search, filter, download, and clear prediction history
- View model evaluation metrics, classification reports, and confusion matrices
- Use sample tickets for quick testing

## Technology Stack

- Python
- Streamlit
- pandas
- scikit-learn
- joblib
- Plotly

## Project Structure

```text
support_ticket_classifier/
|-- app.py                         # Streamlit home page
|-- pages/
|   |-- 1_Dashboard.py            # Dataset overview and charts
|   |-- 2_Ticket_Classifier.py    # Ticket prediction interface
|   |-- 3_Analytics.py            # Filterable support analytics
|   |-- 4_Prediction_History.py   # Saved predictions
|   `-- 5_About_Model.py          # Model details and evaluation
|-- src/
|   |-- preprocessing/clean_text.py
|   |-- urgency.py
|   `-- prepare_training_data.py
|-- dataset/
|   |-- raw/                       # Source datasets
|   `-- processed/                 # Cleaned training data
|-- models/                        # Saved model and TF-IDF vectorizer
|-- reports/                       # Evaluation and prediction history
|-- assets/style.css               # Application styling
|-- train.py                       # Train and save the model
|-- evaluate.py                    # Generate evaluation results
|-- predict.py                     # Command-line prediction
`-- requirements.txt
```

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd support_ticket_classifier
```

### 2. Create and activate a virtual environment

Windows:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install streamlit pandas scikit-learn joblib plotly
```

## Run the Application

From the project root, run:

```bash
streamlit run app.py
```

Open the local URL shown by Streamlit in a browser. The sidebar provides access to:

- Dashboard
- Ticket Classifier
- Analytics
- Prediction History
- About Model

## Train the Model

The training script expects the cleaned dataset at:

```text
dataset/processed/cleaned_tickets.csv
```

To create the cleaned dataset from the raw input:

```bash
python src/preprocessing/clean_text.py
```

Then train and save the model:

```bash
python train.py
```

This creates:

- `models/ticket_model.pkl`
- `models/tfidf_vectorizer.pkl`

## Evaluate the Model

```bash
python evaluate.py
```

Evaluation output is saved to `reports/evaluation_results.json`.

## Command-Line Prediction

```bash
python predict.py
```

Enter a ticket description when prompted to receive a predicted category and confidence score.

## How It Works

1. Ticket subject and description text are combined for training.
2. Text is cleaned and converted to TF-IDF features.
3. Logistic Regression predicts the ticket category.
4. The highest predicted probability is displayed as confidence.
5. A separate keyword-based ruleset assigns urgency.

## Data and Privacy

The analytics pages use the processed dataset for visualization and export. The application hides personal details from dashboard previews and analytics exports. Prediction history is stored locally in `reports/prediction_history.csv`.

Do not upload sensitive customer information to a public deployment without appropriate access controls, privacy review, and data protection measures.

## Model Limitations

- Predictions depend on the quality and representativeness of the training data.
- Confidence scores are model estimates and should not be treated as guarantees.
- Urgency detection uses predefined keywords rather than a trained urgency model.
- The current evaluation results should be reviewed before using the system for production decisions.

## License

Add a license file and specify the project license here before distributing the application.
