# TransferPath

**Plan smarter. Transfer better.**

TransferPath is a full-stack, data-driven prototype for community college students exploring four-year university transfer options. It combines institution-level data from the U.S. Department of Education's College Scorecard with a transparent ranking model and provisional course-readiness checklists.

## Features

- **Decision Mode:** Discover up to ten institutions ranked by affordability, location, completion rate, and historical earnings.
- **Target Mode:** Compare up to three universities using tuition, average net price, admission and completion rates, historical earnings, and debt.
- **Transfer readiness:** Track completed, in-progress, planned, and missing coursework for the limited programs currently modeled.
- **Data pipeline:** Retrieve, normalize, and rank institution records using Python and pandas.

## Architecture

```mermaid
flowchart LR
    A[HTML / CSS / JavaScript] --> B[Flask REST API]
    B --> C[Dataset builder]
    C --> D[College Scorecard API]
    C --> E[Data cleaning]
    E --> F[Ranking engine]
    B --> G[Course readiness engine]
    F --> B
    G --> B
```

## Run locally

Requires Python 3.11 or newer and a College Scorecard API key. Request a key at [api.data.gov](https://api.data.gov/signup/).

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell with `.\.venv\Scripts\Activate.ps1`, or on macOS/Linux with `source .venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env`, then fill in your own API key. Never commit `.env`.

```bash
python app.py
```

Open [(https://transferpath.onrender.com)](https://transferpath.onrender.com/?utm_source=chatgpt.com) in a browser.

## Ranking methodology

| Factor | Maximum points |
|---|---:|
| Affordability relative to annual budget | 35 |
| Preferred state | 20 |
| Completion rate | 20 |
| Historical median earnings ten years after entry | 25 |
| Total | 100 |

The score is a heuristic, not a machine learning model or probability of admission. GPA, credits, and intended major are collected but do not affect the current ranking. Missing net price receives 15 points; missing completion or earnings data receives zero for that factor. The initial search is limited to the first 100 returned institutions; results are not a comprehensive national ranking.

## API

- `POST /api/recommend`: accepts a student profile with state, budget and school type; returns ranked institutions.
- `POST /api/targets`: accepts `schools` (up to three names), `budget`, `residencyState`, and `courseStatuses`; returns comparisons and provisional readiness data.

Example recommendation request:

```json
{"gpa":3.8,"credits":40,"major":"data-science","state":"VA","budget":30000,"schoolType":"public"}
```

## Tests

```bash
python -m pip install pytest
python -m pytest -q
```

Core tests cover scoring, ranking, data cleaning, missing values and readiness. The scripts in `examples/` require a real API key and make live requests; they are not automated tests. GitHub Actions runs the offline tests on pushes and pull requests.

## Project structure

```text
TransferPath/
├── app.py
├── dashboard/       # Browser interface
├── src/             # API client, cleaning, ranking and readiness
├── tests/           # Offline automated tests
├── examples/        # Live API examples
├── .github/workflows/
├── .env.example
├── .gitignore
└── requirements.txt
```

## Data and limitations

Source: [College Scorecard](https://collegescorecard.ed.gov/data/). Net price is an institutional average, not an individual financial aid estimate. Earnings and debt are historical aggregate metrics, not predictions. Admission rates are not transfer-specific probabilities. The readiness engine currently has provisional Cornell ISST and UVA Systems Engineering checklists; Virginia Tech CMDA is marked as unavailable pending verification. Other programs are not modeled. The intended major does not select a checklist automatically; always verify the displayed program and consult official transfer requirements. In-state tuition is a residency-state approximation, not a determination of eligibility. No actual student records are required.

## Roadmap

- Verify and cite program-specific transfer roadmaps, including Virginia public universities.
- Match readiness checklists to selected majors and add course-equivalency mapping.
- Add pagination, caching, and explicit school-name disambiguation.
- Add integration tests, accessible comparison charts, and a hosted demonstration.
- Evaluate ranking sensitivity and missing-data handling.

## Author

Kwame Amponsem Bremang — Computer Science student and developer.
