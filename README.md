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

## Application Screenshots

### 1. Dashboard

<img width="1920" height="1080" alt="Screenshot (503)" src="https://github.com/user-attachments/assets/89be7d4c-51b6-4066-bd3a-214139572d31" />

<img width="1920" height="1080" alt="Screenshot (504)" src="https://github.com/user-attachments/assets/bdcd69b6-5d84-43d6-aa18-c7a76027e935" />

<img width="1920" height="1080" alt="Screenshot (505)" src="https://github.com/user-attachments/assets/86c86061-1af2-4b23-b996-4ae8cb4b9073" />

<img width="1920" height="1080" alt="Screenshot (506)" src="https://github.com/user-attachments/assets/385fc84a-f0c5-47fc-a6c7-4f75457cbc4f" />


### 2. Flight Price Prediction

<img width="1920" height="1080" alt="Screenshot (507)" src="https://github.com/user-attachments/assets/719a1864-c18b-40a6-9a14-a44797874167" />

### 3. Pricing Recommendation and Analysis

<img width="1920" height="1080" alt="Screenshot (508)" src="https://github.com/user-attachments/assets/0bc410f1-417c-4f7b-adb0-39d7adbffa80" />

### 4. My Flights – What-if Revenue Calculator

<img width="1920" height="1080" alt="Screenshot (509)" src="https://github.com/user-attachments/assets/643bfcb5-8336-4d31-a496-80cde2a82ecf" />

### 5. Saved Flight Scenarios

<img width="1920" height="1080" alt="Screenshot (510)" src="https://github.com/user-attachments/assets/bd87e98b-bc6a-43a6-9af7-749fcb50d1fd" />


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
