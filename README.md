# Dataset Security Scanner for ML Pipelines

This project implements a security scanner that detects **data poisoning risks**
and **dataset integrity issues** before model training.

## Why this matters
Machine learning models inherit vulnerabilities from their training data.
Poisoned datasets lead to compromised models.

## What this tool does
- Computes dataset hash to detect tampering
- Detects abnormal label distributions
- Identifies feature outliers indicating poisoning or backdoors

## Where it fits in the ML pipeline
Raw Data → **Security Scanner (this tool)** → Training → Deployment

## How to run
```bash
pip install -r requirements.txt
python main.py
```
## Output
The tool produces a security report highlighting potential poisoning risks.

## Limitations
- Heuristic-based detection
- Cannot detect semantic or logic-based poisoning

## ▶️ How to run (step-by-step)

```bash
cd dataset-security
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```