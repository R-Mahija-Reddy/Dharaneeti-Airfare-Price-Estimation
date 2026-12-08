# Dharaneeti – Airfare Price Estimation and Revenue Management

### A Machine Learning-Based Flight Price Prediction and Analysis Web Application

## Live Application

**Try Dharaneeti here:** 
https://dharaneeti.onrender.com/

## About the Project

Dharaneeti is a web-based application developed to estimate flight ticket prices using machine learning.

The application takes flight-related details as input and predicts an estimated airfare. It also provides a dashboard to explore flight price information and prediction records.

## Key Features

- **Flight Price Prediction:** Estimates airfare based on user-provided flight details.
- **Interactive Web Interface:** Allows users to enter flight information and obtain predictions.
- **Analytics Dashboard:** Displays flight price statistics and insights.
- **Database Integration:** Stores and retrieves relevant application records.
- **Machine Learning Integration:** Uses a trained XGBoost model for price estimation.

## Technology Stack

| Component | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| Machine Learning | XGBoost |
| Database | MySQL / TiDB Cloud |
| Model Storage | Pickle |

## Project Architecture

The application follows a frontend–backend architecture.

1. Users enter flight details through the web interface.
2. The frontend communicates with the backend through APIs.
3. The backend processes the input and invokes the trained machine learning model.
4. The predicted airfare is returned to the frontend.
5. Relevant application records are stored and retrieved through the database.

## Project Structure

```text
Dharaneeti/
│
├── frontend/
├── model/
├── main.py
├── dashboard_api.py
├── database.py
├── check_db.py
├── test_simple.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## Future Scope

- Integration with live airfare data sources.
- Enhanced prediction accuracy through model improvements.
- Additional analytical features for understanding airfare trends.
- Integration with platforms that support revenue management.

## Developed By

**R. Mahija Reddy**
**M. Prachitha**
**Zainab Begum**
**G. Bhavya Sree**


Academic Machine Learning and Web Development Project.

---

*Dharaneeti – Making airfare estimation more accessible through machine learning.*
