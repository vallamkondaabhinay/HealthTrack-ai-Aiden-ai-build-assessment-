# HealthTrack AI – AI-Powered Healthcare Prediction Web Application

**Live Application:** [https://jeevwzwgyp5eblnjttpppz.streamlit.app/](https://jeevwzwgyp5eblnjttpppz.streamlit.app/)

**GitHub Repository:** [https://github.com/vallamkondaabhinay/HealthTrack-ai-Aiden-ai-build-assessment-](https://github.com/vallamkondaabhinay/HealthTrack-ai-Aiden-ai-build-assessment-)

## 1. Project Overview

HealthTrack AI is a machine-learning-powered healthcare demonstration web application. Users enter symptoms and receive a ranked list of possible health conditions with confidence scores.

The application uses a Scikit-learn classification model trained on a synthetic mock dataset.

**Important:** This project is for educational and demonstration purposes only. It is not a medical device and does not provide medical advice or diagnosis. Its predictions are not clinically validated.

## 2. Features

- Patient information input.
- Symptom selection and custom symptom entry.
- Symptom validation and synonym handling.
- Machine-learning-based condition predictions.
- Top five possible conditions with confidence percentages.
- Multicolour semicircular confidence gauges.
- Save prediction results using SQLite.
- View previously saved results.
- Error handling for invalid or unsupported symptoms.
- Medical disclaimer.

## 3. Technology Stack

| Technology                | Purpose                            |
| ------------------------- | ---------------------------------- |
| Python                    | Main programming language          |
| Streamlit                 | Web application interface          |
| Scikit-learn              | Machine learning                   |
| Multinomial Naive Bayes   | Classification algorithm           |
| SQLite                    | Local result storage               |
| Pandas                    | Dataset processing                 |
| Joblib                    | Model persistence                  |
| Pytest                    | Automated testing                  |
| Git and GitHub            | Version control and source hosting |
| Streamlit Community Cloud | Application deployment             |

## 4. Project Structure

```text
healthtrack-ai/
│
├── app.py
├── requirements.txt
├── README.md
│
├── core/
│   ├── config.py
│   ├── errors.py
│   ├── predictor.py
│   ├── profile.py
│   ├── service.py
│   ├── storage.py
│   └── symptoms.py
│
├── ml/
│   ├── data/
│   │   └── symptoms.csv
│   ├── generate_dataset.py
│   ├── train.py
│   └── metrics.json
│
├── ui/
│   ├── common.py
│   ├── input_page.py
│   ├── results_page.py
│   └── saved_page.py
│
└── tests/
    ├── test_app.py
    ├── test_model.py
    ├── test_profile.py
    ├── test_storage.py
    └── test_symptoms.py
```

## 5. Installation and Setup

### Requirements

- Python 3.10 or newer
- Git
- VS Code or another Python IDE

### Clone the repository

```bash
git clone https://github.com/vallamkondaabhinay/HealthTrack-ai-Aiden-ai-build-assessment-.git
```

### Navigate to the application folder

```bash
cd HealthTrack-ai-Aiden-ai-build-assessment-/healthtrack-ai
```

### Create a virtual environment

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 6. Machine Learning Approach

### Dataset

The application uses a synthetic dataset containing:

- 1,040 generated records.
- 13 possible condition labels.
- 29 symptoms.

The dataset is generated using predefined symptom probabilities and random noise. It is not real patient or clinical data.

### Feature Engineering

`MultiLabelBinarizer` converts the symptoms into binary feature vectors.

Each symptom is represented by its presence or absence in the input.

### Classification

The project uses the Multinomial Naive Bayes classifier from Scikit-learn.

The model uses `predict_proba()` to calculate class probability scores and rank possible conditions.

### Model Evaluation

The existing evaluation results are:

| Metric                           | Result |
| -------------------------------- | -----: |
| Hold-out accuracy                |  95.2% |
| Top-3 accuracy                   |  99.5% |
| Top-3 accuracy with two symptoms |  93.1% |

These results are based on synthetic data generated using the same underlying process as the training data. They do not demonstrate real-world medical accuracy.

## 7. Application Workflow

1. The user enters patient information.
2. The user selects or types symptoms.
3. The application validates the submitted symptoms.
4. The machine-learning model processes the symptom features.
5. The application displays up to five ranked possible conditions.
6. Confidence scores are displayed using multicolour semicircular gauges.
7. The user can save the prediction results.
8. Saved results can be accessed from the Saved Results page.

## 8. Running Automated Tests

Install pytest:

```bash
python -m pip install pytest
```

Run the complete test suite:

```bash
python -m pytest tests -v
```

**Verified test result:** 24 tests passed.

The tests cover:

- Application input validation.
- Model prediction and evaluation.
- Patient profile validation.
- Symptom parsing and validation.
- SQLite storage operations.
- Error handling.

## 9. Key Technical Decisions

**Streamlit:** Selected to build and demonstrate the machine-learning web application quickly using Python.

**Scikit-learn:** Provides reliable, lightweight machine-learning tools for training and prediction.

**Multinomial Naive Bayes:** Selected as a simple and efficient classification algorithm for symptom-presence features.

**SQLite:** Used for lightweight local storage of saved prediction results.

**Modular architecture:** Separated UI, business logic, machine learning and storage into different modules to improve maintainability and testing.

**Input validation:** Added symptom validation, limits and error handling to handle invalid user input safely.

## 10. Limitations

- Uses a small synthetic dataset rather than real clinical data.
- Predictions are not medically validated.
- The model supports a limited symptom vocabulary.
- Confidence scores are not calibrated clinical probabilities.
- The model does not replace professional medical evaluation.

## 11. AI Usage

- **Tool:** Claude (Anthropic) – used as a learning and problem-solving assistant during development.
- **Areas of assistance:**
  - Clarifying doubts about Python, Streamlit and Scikit-learn.
  - Understanding machine learning concepts and model evaluation.
  - Getting suggestions for debugging errors.
  - Exploring approaches for UI improvements.
  - Clarifying testing and deployment steps.
- **What I personally verified / changed:**
  - Ran the application locally and checked its functionality.
  - Executed the automated test suite and verified all 24 tests passed.
  - Tested symptom submission and prediction results.
  - Verified saving and viewing prediction results.
  - Debugged and checked the final confidence gauge display.
  - Deployed the application and verified the live version.

AI was used to clarify doubts and support problem-solving. I was responsible for integrating, testing and verifying the final application.


## 12. Deployment

The application is deployed using Streamlit Community Cloud.

**Live application:** [https://jeevwzwgyp5eblnjttpppz.streamlit.app/](https://jeevwzwgyp5eblnjttpppz.streamlit.app/)

## 13. Disclaimer

HealthTrack AI is an educational machine-learning demonstration built using synthetic data. It is not a medical device, does not provide medical advice or diagnosis, and must not be used to make healthcare decisions. Always consult a qualified healthcare professional regarding medical concerns.
