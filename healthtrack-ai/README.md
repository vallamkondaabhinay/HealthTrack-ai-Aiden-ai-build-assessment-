# HealthTrack AI

A Streamlit web app where a patient enters their symptoms and gets a ranked list of
**possible health conditions with confidence scores**, produced by a small scikit-learn model
trained on a **mock dataset**.

> **Disclaimer:** this is a demo built on made-up data. It is not medical advice or a diagnosis.

## Features (mapped to the requirements)

| Requirement | Where |
|---|---|
| Symptom form; error `Please enter at least one symptom` when empty | `ui/input_page.py`, `core/symptoms.py` |
| ML model on a mock dataset returning conditions + confidence | `ml/train.py`, `core/predictor.py` |
| Results page with >= 3 conditions, confidence bars and **Save results** | `ui/results_page.py`, `core/storage.py` |
| Graceful failure: `Unable to predict conditions at this time` | `core/errors.py`, `core/service.py`, `ui/input_page.py` |
| README with run steps, model overview, examples | this file |

## Run it

Requires Python 3.10+.

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The model is trained automatically on first launch if `ml/model.joblib` does not exist.
To train (and evaluate) explicitly:

```bash
python -m ml.generate_dataset   # optional: regenerate ml/data/symptoms.csv (seeded, reproducible)
python -m ml.train              # trains, prints metrics, writes ml/model.joblib + ml/metrics.json
```

Run the tests:

```bash
python -m unittest discover -s tests -t . -v     # or: pip install pytest && pytest
```

## How to use the app

1. Pick symptoms from the dropdown and/or type extra ones, comma-separated
   (some synonyms work, e.g. "high temperature" -> fever, "stomach ache" -> abdominal pain).
2. Click **Predict conditions**.
3. The **Results** page lists the top 5 conditions with confidence percentages.
   Click **Save results** to store them; view them later under **Saved results**.

**Example**

Input: `fever`, `cough` (selected) + `body aches` (typed)

Output:

```
Influenza      63.6%
COVID-19       32.0%
Pneumonia       3.4%
Dengue Fever    0.5%
Common Cold     0.2%
```

Submitting with nothing entered shows: `Please enter at least one symptom`.
If the model cannot produce a prediction (model file unusable, or none of the symptoms are known
to the model) the app shows: `Unable to predict conditions at this time`.

## Model

- **Data:** `ml/data/symptoms.csv` - 1,040 synthetic records, 13 conditions, 29 symptoms. Generated
  by `ml/generate_dataset.py` from hand-written per-condition symptom probabilities plus random noise.
  It is not real clinical data.
- **Features:** a binary symptom-presence vector (`MultiLabelBinarizer`).
- **Classifier:** `MultinomialNB` (Naive Bayes). `predict_proba` gives the confidence score.
- **Evaluation:** stratified 80/20 split, then the shipped model is refit on all data.

| Metric (hold-out, 208 rows) | Value |
|---|---|
| Accuracy | 95.2% |
| Top-3 accuracy | 99.5% |
| Top-3 accuracy with only 2 symptoms given | 93.1% |

These numbers are optimistic: the test data comes from the same synthetic generator as the
training data, so they show the pipeline works, not clinical performance.

## Key decisions

- **Streamlit** for the UI: fastest way to ship an ML demo. The UI is deliberately thin; all
  logic lives in `core/` (validation, prediction, storage) and `ml/`, so it is unit-testable and
  could be put behind an API later.
- **Multinomial Naive Bayes over Bernoulli:** users usually enter 1-3 symptoms. Bernoulli NB also
  models *absent* symptoms, which would unfairly penalise conditions with many symptoms. Multinomial
  NB only uses the symptoms that were entered. It is also fast, simple and explainable.
- **Validation before model loading** (`core/service.py`) so empty input never touches the model.
- **Typed exceptions** (`ValidationError`, `PredictionError`) keep error handling out of the
  business logic; the UI maps them to the exact required messages.
- **Input safety:** symptoms are whitelisted (letters, spaces, `-`, `'`), length-limited and
  count-limited; SQLite uses parameterised queries only.
- **Security note:** `joblib` models are pickles - only load model files you trained yourself.

## Project structure

```
app.py                 Streamlit entrypoint + navigation
ui/                    input, results and saved-results pages
core/                  config, errors, symptom parsing, predictor, service, SQLite storage
ml/                    dataset generator, training + evaluation, dataset, metrics
tests/                 unit tests (+ a Streamlit AppTest UI test)
```

## Limitations

Mock data, single-label output, no age/sex/duration/severity, vocabulary limited to 29 symptoms,
and Naive Bayes confidence scores tend to be over-confident (not calibrated probabilities).

## AI usage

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
