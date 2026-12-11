# TransferPath

**Plan smarter. Transfer better.**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Render](https://img.shields.io/badge/Render-Deployed-success?style=flat-square)
![Status](https://img.shields.io/badge/Status-Functional%20MVP-success?style=flat-square)

## Overview

TransferPath is a full-stack, data-driven university transfer planning and decision-support platform designed to help community college students explore, evaluate, and compare four-year university transfer opportunities.

The platform integrates institution-level data from the U.S. Department of Education's College Scorecard with a transparent ranking algorithm, affordability analysis, and provisional academic readiness assessments.

**Developed by Kwame Amponsem Bremang**

## Live Demo

**[Launch TransferPath](https://transferpath.onrender.com)**

TransferPath is publicly deployed on Render.

Both Decision Mode and Target Mode have been tested against live College Scorecard data.

> Note: The application uses free-tier hosting. Initial loading may take approximately one minute or longer after periods of inactivity.

## Why I Built TransferPath

As a community college student navigating the university transfer process, I experienced the challenges of comparing institutions across academic requirements, affordability, graduation outcomes, and long-term career opportunities.

Relevant information is often distributed across university websites, government databases, and individual transfer guides.

I developed TransferPath to bring these resources together into a centralized, data-driven decision-support platform that makes institutional comparisons more accessible and transparent.

The project combines my interests in software engineering, data analytics, education, and quantitative decision-making.

## Key Features

### Decision Mode

Helps students discover potential transfer institutions based on:

- Geographic preferences
- Institutional ownership
- Annual education budget
- Average net price
- Historical completion rates
- Historical graduate earnings
- Weighted institutional value scores

The platform returns up to ten ranked institutions from the retrieved dataset.

### Target Mode

Allows students to compare up to three universities using:

- In-state and out-of-state tuition
- Average annual net price
- Institutional admission rates
- Completion rates
- Historical median earnings
- Median student debt
- Budget-based affordability assessments

### Transfer Readiness

Evaluates student-reported coursework against the limited program checklists currently modeled.

Coursework is categorized as:

- Completed
- In progress
- Planned
- Missing or not taken

The system calculates completed readiness and the percentage of modeled requirements accounted for.

### Data Processing Pipeline

- Retrieves institutional data through the College Scorecard API.
- Extracts relevant education and financial metrics.
- Cleans and normalizes institutional records.
- Handles missing data.
- Constructs structured datasets using pandas.
- Applies a transparent weighted ranking algorithm.
- Returns structured results through REST API endpoints.

## Application Preview

### Decision Mode

Students enter their preferences and receive ranked institutional recommendations using live education data.

![TransferPath Decision Mode](screenshots/decision-mode.png)

### Target Mode

Students compare selected universities and review institutional costs, outcomes, and provisional academic readiness.

![TransferPath Target Mode](screenshots/target-mode.png)

The screenshots illustrate example student profiles and do not represent official admission decisions.

## System Architecture

```mermaid
flowchart TD
    A[Student] --> B[Web Dashboard]
    B --> C[Flask REST API]

    C --> D[Dataset Builder]
    D --> E[College Scorecard API]
    E --> D

    D --> F[Data Cleaning and Normalization]
    F --> G[Weighted Ranking Engine]

    C --> H[Transfer Readiness Engine]

    G --> I[Structured JSON Results]
    H --> I

    I --> B
```

The application separates frontend presentation, API routing, external data retrieval, data transformation, ranking logic, and academic readiness analysis into modular components.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Flask |
| Frontend | HTML5, CSS3, JavaScript |
| Data processing | pandas |
| External data | U.S. Department of Education College Scorecard API |
| API architecture | REST, JSON |
| HTTP requests | Requests |
| Environment configuration | python-dotenv |
| Automated testing | pytest |
| Continuous integration | GitHub Actions |
| Production server | Gunicorn |
| Cloud deployment | Render |
| Version control | Git, GitHub |

## Ranking Methodology

TransferPath uses a weighted multi-criteria scoring model to evaluate institutional value.

Each institution receives a maximum score of 100 points.

| Evaluation factor | Maximum points | Weight |
|---|---:|---:|
| Affordability | 35 | 35% |
| Geographic preference | 20 | 20% |
| Completion rate | 20 | 20% |
| Historical median earnings | 25 | 25% |
| **Total** | **100** | **100%** |

The overall score is calculated as:

```text
Value Fit Score =
    Affordability Score
  + Location Score
  + Completion Score
  + Earnings Score
```

### Affordability

Institutional average net price is evaluated relative to the student's annual budget.

| Condition | Points |
|---|---:|
| Within budget | 35 |
| Up to 20% above budget | 20 |
| More than 20% above budget | 5 |
| Missing price or unspecified budget | 15 |

### Geographic Preference

Institutions matching the selected state receive 20 points.

When no geographic preference is specified, institutions receive the full location score.

### Completion Rate

Completion rates are converted proportionally into a maximum of 20 points.

### Historical Earnings

| Median earnings | Points |
|---|---:|
| $80,000 or higher | 25 |
| $65,000–$79,999 | 20 |
| $50,000–$64,999 | 15 |
| $40,000–$49,999 | 10 |
| Below $40,000 | 5 |

Missing completion or earnings data contributes zero points for the corresponding factor.

This model is an interpretable decision-support heuristic, not a machine learning model or admission probability estimator.

## API Reference

### Generate University Recommendations

```http
POST /api/recommend
```

Example request:

```json
{
  "gpa": 3.9,
  "credits": 40,
  "major": "data-science",
  "state": "VA",
  "budget": 25000,
  "schoolType": "public"
}
```

Returns ranked institutional records containing financial metrics, educational outcomes, and calculated value-fit scores.

### Compare Target Universities

```http
POST /api/targets
```

Example request:

```json
{
  "schools": [
    "Cornell University",
    "University of Virginia",
    "Virginia Tech"
  ],
  "gpa": 3.9,
  "credits": 40,
  "major": "data-science",
  "residencyState": "VA",
  "budget": 30000,
  "courseStatuses": {
    "calculus-1": "completed",
    "calculus-2": "completed",
    "calculus-3": "planned",
    "programming": "completed",
    "chemistry": "completed",
    "physics": "in-progress"
  }
}
```

Returns institutional comparisons, estimated tuition, affordability classifications, and available provisional coursework readiness assessments.

## Project Structure

```text
TransferPath/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── dashboard/
│   ├── index.html
│   ├── style.css
│   └── app.js
│
├── src/
│   ├── __init__.py
│   ├── scorecard_api.py
│   ├── data_cleaning.py
│   ├── school_dataset.py
│   ├── ranking.py
│   └── transfer_requirements.py
│
├── tests/
│   └── test_core.py
│
├── examples/
│
├── screenshots/
│   ├── decision-mode.png
│   └── target-mode.png
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Local Development

### Prerequisites

- Python 3.11 or newer
- Git
- College Scorecard API key

Request an API key at:

https://api.data.gov/signup/

### 1. Clone the repository

```bash
git clone https://github.com/kab56213/TransferPath.git
cd TransferPath
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env`.

Add your College Scorecard API key:

```env
COLLEGE_SCORECARD_API_KEY=your_api_key_here
```

Never commit your actual API credentials to version control.

### 5. Start the application

```bash
python app.py
```

Open the local application at:

http://127.0.0.1:5000

## Automated Testing

TransferPath includes offline automated tests covering core application logic.

```bash
python -m pip install pytest
python -m pytest -q
```

Test coverage includes:

- Institutional scoring
- University ranking
- Data cleaning
- Missing-value handling
- Coursework readiness calculations

GitHub Actions executes automated tests on pushes and pull requests.

The initial automated test workflow passed successfully.

The application has also undergone manual live testing of Decision Mode and Target Mode following its cloud deployment.

Scripts in the `examples/` directory require a valid API key and perform live API requests.

## Deployment

TransferPath is deployed as a Python web service on Render using Gunicorn.

### Build command

```bash
pip install -r requirements.txt gunicorn
```

### Start command

```bash
gunicorn app:app --bind 0.0.0.0:$PORT
```

API credentials are configured through private environment variables rather than embedded in the source code.

Production URL:

https://transferpath.onrender.com

## Data Source

Institutional data is obtained from the U.S. Department of Education's College Scorecard.

- [College Scorecard](https://collegescorecard.ed.gov/)
- [College Scorecard Data](https://collegescorecard.ed.gov/data/)
- [API Registration](https://api.data.gov/signup/)

TransferPath is an independent project and is not affiliated with or endorsed by the U.S. Department of Education or any university.

## Current Limitations

TransferPath is currently a functional minimum viable product (MVP).

- Institutional metrics are historical averages rather than individualized predictions.
- Average net price does not guarantee a student's actual financial aid package.
- Institutional admission rates are not transfer-specific admission probabilities.
- GPA, completed credits, and intended major are collected but do not currently influence the ranking score.
- The initial recommendation search is limited to the first 100 institutions returned by the API.
- Transfer-readiness coverage is currently limited to provisional program checklists.
- Cornell ISST and UVA Systems Engineering have preliminary coursework models.
- Virginia Tech CMDA readiness is pending verification.
- The selected intended major does not automatically determine the coursework checklist.
- Tuition residency estimates are not official residency determinations.
- A 100% readiness score indicates completion of the modeled checklist, not guaranteed transfer eligibility.

Students should always verify academic requirements, financial aid information, and admission policies directly with their intended universities.

## Future Development

- [x] College Scorecard API integration
- [x] Institutional data processing pipeline
- [x] Weighted ranking algorithm
- [x] University comparison dashboard
- [x] Provisional coursework readiness engine
- [x] Automated testing
- [x] Continuous integration with GitHub Actions
- [x] Public cloud deployment
- [ ] Comprehensive API pagination
- [ ] Program-specific transfer requirement verification
- [ ] Major-based recommendation filtering
- [ ] Course-equivalency mapping
- [ ] Interactive data visualizations
- [ ] Ranking sensitivity analysis
- [ ] Improved caching and API performance
- [ ] Expanded integration testing
- [ ] Downloadable university comparison reports

## Skills Demonstrated

This project demonstrates practical experience in:

- Full-stack software development
- REST API design and integration
- Data extraction and transformation
- Quantitative scoring and decision modeling
- Data-driven application development
- Modular software architecture
- Automated software testing
- Continuous integration
- Cloud deployment
- Secure environment configuration
- Technical documentation

## Author

### Kwame Amponsem Bremang

Computer Science student, Business Systems Apprentice, and independent software developer interested in data science, statistical modeling, machine learning, and software engineering.

- [GitHub Profile](https://github.com/kab56213)
- [TransferPath Live Application](https://transferpath.onrender.com)
- [BridgeLab Project](https://github.com/kab56213/bridgelab)

---

**TransferPath — Plan smarter. Transfer better.**

Built to make university transfer decisions more informed, accessible, and transparent.
