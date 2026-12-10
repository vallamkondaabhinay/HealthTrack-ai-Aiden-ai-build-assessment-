"""Generate the MOCK symptom -> condition dataset (reproducible, seeded).

Each condition has a profile: symptom -> probability that the symptom appears
in a patient record. A little random noise (an unrelated extra symptom) is
added so the problem is not trivially separable. This is NOT real medical data.
"""
import csv
import random
from pathlib import Path

DATASET_PATH = Path(__file__).resolve().parent / "data" / "symptoms.csv"
ROWS_PER_CONDITION = 80
NOISE_PROBABILITY = 0.2

PROFILES: dict[str, dict[str, float]] = {
    "Common Cold": {"runny nose": .9, "sneezing": .8, "sore throat": .7, "cough": .7,
                    "headache": .3, "fatigue": .4, "fever": .15},
    "Influenza": {"fever": .9, "chills": .7, "body aches": .85, "fatigue": .8,
                  "headache": .6, "cough": .75, "sore throat": .4, "loss of appetite": .5},
    "COVID-19": {"fever": .7, "cough": .8, "fatigue": .75, "loss of smell": .6,
                 "loss of taste": .6, "shortness of breath": .35, "body aches": .5,
                 "headache": .5, "sore throat": .4},
    "Migraine": {"headache": .98, "sensitivity to light": .8, "nausea": .65,
                 "dizziness": .35, "vomiting": .3, "fatigue": .3},
    "Gastroenteritis": {"diarrhea": .9, "vomiting": .75, "nausea": .8, "abdominal pain": .8,
                        "fever": .4, "loss of appetite": .5, "fatigue": .4},
    "Food Poisoning": {"vomiting": .85, "nausea": .85, "abdominal pain": .7, "diarrhea": .8,
                       "chills": .3, "fever": .3},
    "Allergic Rhinitis": {"sneezing": .9, "runny nose": .8, "itchy eyes": .85,
                          "headache": .2, "cough": .3, "fatigue": .2},
    "Pneumonia": {"cough": .9, "fever": .8, "shortness of breath": .75, "chest pain": .6,
                  "fatigue": .6, "chills": .5, "loss of appetite": .4},
    "Asthma": {"wheezing": .9, "shortness of breath": .9, "cough": .7, "chest pain": .4,
               "fatigue": .2},
    "Urinary Tract Infection": {"burning urination": .9, "frequent urination": .85,
                                "abdominal pain": .5, "fever": .25, "nausea": .2},
    "Dengue Fever": {"fever": .95, "headache": .8, "pain behind eyes": .7, "joint pain": .75,
                     "rash": .5, "nausea": .5, "fatigue": .7, "body aches": .6, "vomiting": .3},
    "Strep Throat": {"sore throat": .98, "fever": .7, "swollen glands": .75, "headache": .4,
                     "rash": .15, "nausea": .2},
    "Anemia": {"fatigue": .95, "pale skin": .85, "dizziness": .65, "headache": .4,
               "shortness of breath": .4, "chest pain": .1},
}


def generate(seed: int = 42) -> list[tuple[str, str]]:
    rng = random.Random(seed)
    all_symptoms = sorted({s for p in PROFILES.values() for s in p})
    rows: list[tuple[str, str]] = []
    for condition, profile in PROFILES.items():
        for _ in range(ROWS_PER_CONDITION):
            symptoms: list[str] = []
            while not symptoms:  # every record has at least one symptom
                symptoms = [s for s, p in profile.items() if rng.random() < p]
                if rng.random() < NOISE_PROBABILITY:
                    extra = rng.choice(all_symptoms)
                    if extra not in symptoms:
                        symptoms.append(extra)
            rng.shuffle(symptoms)
            rows.append((";".join(symptoms), condition))
    rng.shuffle(rows)
    return rows


def main(path: Path = DATASET_PATH) -> None:
    rows = generate()
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["symptoms", "condition"])
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {path}")


if __name__ == "__main__":
    main()
