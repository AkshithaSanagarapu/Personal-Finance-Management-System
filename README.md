# Streamlined Personal Finance Management for Effective Budgeting

We built this application as our B.Tech major project at G. Narayanamma Institute of Technology and Science (GNITS) in 2025. Our goal was to make everyday budgeting easier by bringing income tracking, expense management and spending predictions together in one place.

Instead of asking users to categorize every expense manually, we used natural language processing and machine learning to suggest categories from transaction descriptions. We also used ARIMA to estimate future spending based on past expenses. Our research was presented at ICMISC 2025.

## Features

- User registration, login and logout with session-based authentication.
- Add, view, edit and delete income and expense records.
- Automatic expense categorization from natural-language descriptions.
- Search, sorting and pagination of transaction records.
- Monthly budgets, daily expense limits and spending warnings.
- User profile, income sources and preferred currency settings.
- 30-day expense forecasting and category-wise predicted expenditure.
- Expense breakdown charts and income summaries.
- Date-based income and expense reports, CSV export and printable PDF reports.
- Persistent, user-specific financial records in SQLite.

## Technology Stack

| Layer | Technologies |
| --- | --- |
| Frontend | React, JavaScript, HTML, CSS, Vite |
| Backend | Python, Django, JSON APIs |
| Database | SQLite |
| Natural Language Processing | NLTK, TF-IDF, cosine similarity |
| Machine Learning | scikit-learn, Random Forest Classifier |
| Time-Series Forecasting | statsmodels, ARIMA |
| Data Processing | pandas |

## Natural Language Processing and Machine Learning

### Automatic Expense Categorization

The application processes expense descriptions to suggest categories such as Food, Transport, Housing, Utilities, Shopping, Health and Entertainment.

1. NLTK's `wordpunct_tokenize` splits descriptions into tokens.
2. TF-IDF converts descriptions into numerical feature vectors.
3. A Random Forest classifier learns from illustrative labeled examples and available user history.
4. Cosine similarity compares the new description with known examples. A similarity score of at least 0.5 selects the closest example's category; otherwise the classifier predicts the category. Unrecognized vocabulary returns Other.

For example, an expense description such as `Uber taxi` can be categorized as Transport.

### Expense Forecasting

The application aggregates historical expense records by date and category and uses ARIMA(1,1,0) to estimate spending over the next 30 days following the latest recorded expense. A historical-mean fallback is used when the available history is insufficient or model fitting fails. Category predictions are combined to produce the total predicted expenditure and forecast graph.

## Application Architecture

```mermaid
flowchart TD
    A[React frontend] --> B[Django JSON APIs]
    B --> C[(SQLite database)]
    B --> D[NLP and expense classification]
    D --> E[NLTK and TF-IDF]
    E --> F[Cosine similarity and Random Forest]
    B --> G[Expense forecasting]
    G --> H[pandas and ARIMA]
```

## Project Structure

```text
Personal-Finance-Management-System/
├── finance/
│   ├── classification.py  # NLP and expense classification
│   ├── forecasting.py     # Monthly and daily predictions
│   ├── ml.py              # Shared ML interfaces
│   ├── models.py          # Database models
│   ├── views.py           # API handlers
│   ├── urls.py            # API routing
│   ├── settings.py        # Django configuration
│   └── tests.py           # API and prediction tests
├── frontend/
│   ├── src/
│   │   ├── components/Line.jsx
│   │   ├── services/api.js
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── style.css
│   └── package.json
├── screenshots/
├── manage.py
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.11 or 3.12
- Node.js 20+ (Node.js 22 recommended)
- npm

Open a terminal in the extracted project directory containing `manage.py` and `requirements.txt`.

### Backend

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations finance
python manage.py migrate
python manage.py check
python manage.py runserver
```

### Frontend

Keep the backend running. Open another terminal in the project root and run:

```bash
cd frontend
npm install
npm run dev
```

Visit [http://localhost:5173](http://localhost:5173) and register an account. Use localhost consistently when accessing the frontend. The application is configured for local development.

## Running Tests

From the project root, with the virtual environment active:

```bash
python manage.py test finance
cd frontend
npm run build
```

## Project Team

- [Akshitha Sainath Sanagarapu](https://github.com/AkshithaSanagarapu)
- Vineela Sayam
- Chejarla Vikyathi Sai Chowdary

**Faculty guide:** Mrs. V. Usha

**Institution:** G. Narayanamma Institute of Technology and Science (GNITS)

**Research presentation:** ICMISC 2025

## About This Version

We originally developed this project in 2025. This repository recreates the application using our original report and screenshots, rather than the original source code.

The current classifier uses sample training examples and available user history. The original training dataset and research accuracy results have not been reproduced. Currency selection changes the display currency without converting amounts. PDF reports use browser printing; XLSX export, email alerts, investment recommendations and JWT authentication are not included in this version.

The application runs locally, does not connect to banks, and contains no original private financial records. Production deployment and comprehensive integration testing have not been verified.

## Application Screenshots

Screenshots from our 2025 project report. Some features shown, such as XLSX export, are not included in the current implementation. Account identifiers on the dashboard have been obscured.

### Login

![login](screenshots/login.png)

### Dashboard

![dashboard](screenshots/dashboard.png)

### Currency Expense Limit

![currency expense limit](screenshots/currency-expense-limit.png)

### Income

![income](screenshots/income.png)

### Expense Forecast

![expense forecast](screenshots/expense-forecast.png)

### Forecast Graph

![forecast graph](screenshots/forecast-graph.png)

### Income Summary

![income summary](screenshots/income-summary.png)

### Income Expense Report

![income expense report](screenshots/income-expense-report.png)

### Report Savings Export

![report savings export](screenshots/report-savings-export.png)

