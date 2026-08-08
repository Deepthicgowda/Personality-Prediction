# 🧠 PersonalityAI — Django Project
### Karunadu Technologies Pvt. Ltd. | Internship Project

---

## ✅ All PDF Requirements Covered

| Requirement                     | Status |
|---------------------------------|--------|
| Python + Django Framework       | ✅     |
| Scikit-learn ML                 | ✅     |
| HTML + CSS + Bootstrap 5        | ✅     |
| Django Templates                | ✅     |
| User Registration               | ✅     |
| Login Authentication            | ✅     |
| Session Management              | ✅     |
| Data Input Form                 | ✅     |
| Predict Button                  | ✅     |
| Load & Run ML Models            | ✅     |
| Display Prediction Result       | ✅     |
| Accuracy of Each Algorithm      | ✅     |
| Best Performing Algorithm       | ✅     |
| Confusion Matrix                | ✅     |
| Logistic Regression             | ✅     |
| Decision Tree                   | ✅     |
| Random Forest                   | ✅     |
| SVM                             | ✅     |
| KNN                             | ✅     |
| Naive Bayes                     | ✅     |
| Prediction History Page         | ✅     |
| Django Admin Panel              | ✅     |

---

## 📁 Project Structure

```
personality_final/
├── manage.py
├── requirements.txt
├── personality_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── predictor/
│   ├── views.py          ← All page logic
│   ├── models.py         ← PredictionHistory DB model
│   ├── admin.py          ← Django admin setup
│   ├── urls.py           ← URL routes
│   ├── templates/predictor/
│   │   ├── base.html     ← Navbar + Bootstrap (shared)
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── predict.html  ← 29-slider input form
│   │   ├── result.html   ← Results + charts
│   │   └── history.html
│   └── static/predictor/
│       ├── css/style.css
│       └── js/main.js
└── ml_model/
    ├── dataset.csv       ← 20,000 rows, 29 features
    ├── train_model.py
    ├── models.pkl        ← Pre-trained ✅
    ├── accuracies.pkl    ✅
    ├── scaler.pkl        ✅
    └── encoder.pkl       ✅
```

---

## 🚀 How to Run

### Step 1 — Install libraries
```bash
pip install -r requirements.txt
```

### Step 2 — Setup database
```bash
python manage.py migrate
```

### Step 3 — Start server
```bash
python manage.py runserver
```

### Step 4 — Open browser
```
http://127.0.0.1:8000
```

---

## 🔑 Django Admin Panel
Create a superuser to access /admin/:
```bash
python manage.py createsuperuser
```
Then visit: http://127.0.0.1:8000/admin/

---

## 🤖 Model Accuracies

| Model               | Accuracy |
|---------------------|----------|
| SVM                 | 99.85% ⭐|
| Naive Bayes         | 99.85%   |
| Logistic Regression | 99.80%   |
| KNN                 | 99.75%   |
| Random Forest       | 99.62%   |
| Decision Tree       | 93.77%   |

---
*Karunadu Technologies Pvt. Ltd. | Bengaluru, Karnataka 560090*
