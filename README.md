# ReseñaIA 2.0 | Customer Review Intelligence

<img src="Logo.jpg" alt="ReseñaIA logo" width="120" />

A Python application that turns Spanish-language customer feedback into actionable insights for local businesses. Developed as a collaborative academic project at Universidad Gerardo Barrios, El Salvador.

## Features

- Adaptive hybrid sentiment classification: TF-IDF and logistic regression combined with lexical rules.
- Four sentiment classes: positive, negative, neutral and mixed.
- Aspect-level analysis tailored to restaurants, retail, hotels, real estate and services.
- Business management, review history and human correction of predictions.
- Interactive dashboards and PDF, Excel and CSV reporting.
- Local SQLite persistence and a reusable trained model.

## Architecture

```mermaid
flowchart TD
    UI[Streamlit UI] --> S[Analysis service]
    S --> P[Text preprocessing]
    P --> ML[TF-IDF and logistic regression]
    P --> L[Lexical engine]
    ML --> H[Hybrid classifier]
    L --> H
    S --> A[Aspect analysis]
    H --> DB[(SQLite)]
    A --> DB
    DB --> R[Analytics and reports]
    R --> UI
```

| Directory | Responsibility |
| --- | --- |
| `src/` | Analysis, persistence, business logic and exports |
| `ui/` | Streamlit screens and components |
| `data/` | Labeled training dataset and initialized SQLite database |
| `models/` | Serialized trained model |
| `tests/` | Isolated backend smoke test |
| `docs/` | Spanish project documentation |

## Getting started

The original development environment used Python 3.14.6. Dependency versions are preserved from that environment to maintain compatibility with the trained model. Run the following commands from the repository root.

```bash
python -m venv .venv
```

Activate on Windows CMD: `.venv\Scripts\activate.bat`  
On Linux/macOS: `source .venv/bin/activate`

```bash
python -m pip install -r requirements.txt
python -m streamlit run ui/app.py
```

Open the local URL shown in the terminal (usually http://localhost:8501). The interface is in Spanish. The included database retains the schema, sentiment categories, vocabulary and configuration, but starts without historical customer reviews or businesses. No retraining is required with the original compatible environment.

## Example workflow

1. Register a business in **Negocios**.
2. Open **Analizar reseñas** and select the business.
3. Enter a review, such as `La comida estuvo deliciosa, pero el servicio fue lento`.
4. Analyze and optionally save the result.
5. Explore **Dashboard**, **Historial** and **Reportes**.

## Validation

```bash
python -m unittest discover -s tests -v
```

The smoke test uses a temporary database copy and exercises review analysis, persistence and report exports without changing the distributed database. The model is a trusted project artifact; never load Joblib files from untrusted sources.

## Limitations and future work

This is a local academic prototype, not a production multi-user service. Reviews are entered manually. Predictions can be wrong, especially for sarcasm or unfamiliar expressions. Hybrid scores are not calibrated accuracy estimates. Human corrections do not automatically retrain the model. Future work includes independent model evaluation, containerization, CI/CD and cloud deployment; these are not claimed as implemented features.

## Contributors

- Ingrid Patricia García
- Anderson Daniel Portillo Yesca
- William Josué González Lizama
- Christopher Obed García Zelaya

Universidad Gerardo Barrios — Systems and Computer Network Engineering technical program, 2026.

Original team repository: https://github.com/garciacamposingridpatricia-cmyk/ResenaALA-SV

This portfolio edition preserves the collaborative project's source code and credits. See [Spanish documentation](docs/README.es.md). No new software license is asserted.
