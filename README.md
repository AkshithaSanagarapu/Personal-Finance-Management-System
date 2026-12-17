# Streamlined Personal Finance Management for Effective Budgeting

### Streamlined Personal Finance Management for Effective Budgeting

The Personal Finance Management System is a full-stack personal finance management application that helps users track income and expenses, manage budgets, automatically categorize spending using Natural Language Processing (NLP), and forecast future expenses using machine learning and time-series analysis.

Developed as a B.Tech major project at G. Narayanamma Institute of Technology and Science (GNITS), 2025. The associated research was presented at ICMISC 2025. This repository contains a restored implementation based on the original project documentation and application screenshots.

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
│   ├── ml.py             # NLP, classification and forecasting
│   ├── models.py         # Database models
│   ├── settings.py       # Django configuration
│   └── urls.py           # API routes and application logic
├── frontend/
│   ├── src/
│   │   ├── main.jsx      # React application
│   │   └── style.css     # Application styling
│   ├── package.json
│   └── vite.config.js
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

## Research and Credits

**Original project:** Streamlined Personal Finance Management for Effective Budgeting  
**Institution:** G. Narayanamma Institute of Technology and Science (GNITS)  
**Year:** 2025  
**Research presentation:** ICMISC 2025

### Original Project Team

- **[Akshitha Sainath Sanagarapu](https://github.com/AkshithaSanagarapu)**
- Vineela Sayam
- Chejarla Vikyathi Sai Chowdary

**Faculty guide:** Mrs. V. Usha

### Repository Maintainer

**[Akshitha Sainath Sanagarapu](https://github.com/AkshithaSanagarapu)**

This repository contains a reconstructed version of our original collaborative undergraduate major project, maintained by Akshitha Sainath Sanagarapu. Credit for the original project belongs to all three team members.

## Restoration Notes and Limitations

- This is a reconstructed version of the original academic project, not the recovered original source repository.
- The classifier uses illustrative seed examples and user history rather than the original research training dataset. Original experimental accuracy results have not been reproduced.
- Currency selection changes display labels only; exchange-rate conversion is not implemented. Use one consistent currency for transaction amounts.
- PDF reports use browser printing. XLSX export, email alerts, investment recommendations and JWT authentication are not implemented in this version.
- The application does not connect to banks or include original private financial records.
- This is a local development project; production deployment and comprehensive integration testing are outside the verified scope.

## Original Project Screenshots

These images are from the original 2025 project report, not the reconstructed application. Some features shown (such as XLSX export) may differ from the current implementation. Account identifiers in the dashboard have been obscured.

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

