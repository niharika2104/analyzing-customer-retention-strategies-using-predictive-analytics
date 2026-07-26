# Analyzing Customer Retention Strategies Using Predictive Analytics

**Author:** Niharika Nagoju  
**Submitted to:** Prof. Anshuman Rangaraj

## Overview

In the banking sector, customer acquisition is significantly more expensive than customer retention. This project applies **predictive analytics** to identify factors that influence customer churn and develop data-driven strategies to improve retention rates.

Using a Kaggle banking dataset, the study explores how complaints, satisfaction scores, product engagement, and demographic factors relate to customer attrition.

## Key Findings

- **Customer complaints** and **low satisfaction scores** are strongly associated with churn
- Customers with **fewer products** and **lower engagement** show higher exit rates
- **Age**, **balance**, and **tenure** patterns reveal distinct churn segments
- Proactive complaint resolution and personalized engagement can reduce attrition

## Dataset

| Attribute | Description |
|-----------|-------------|
| Rows | 10,000 |
| Columns | 18 |
| Source | Kaggle (Bank Customer Attrition) |

**Features include:** CreditScore, Geography, Gender, Age, Tenure, Balance, NumOfProducts, HasCrCard, IsActiveMember, EstimatedSalary, Exited, Complain, Satisfaction Score, Card Type, Point Earned

The dataset is located at: `data/Bank-Customer-Attrition-Insights-Data.csv`

## Methodology

1. **Data Preprocessing**
   - Missing value handling
   - Outlier detection (IQR method, box plots)
   - Categorical encoding
   - Feature scaling

2. **Exploratory Data Analysis (EDA)**
   - Distribution analysis
   - Correlation analysis
   - Churn pattern visualization

3. **Predictive Modeling**
   - Logistic Regression (baseline, interpretable)
   - Random Forest (feature importance, heterogeneous data)
   - XGBoost (structured data, regularization)

## Project Structure

```
.
├── README.md
├── requirements.txt
├── data/
│   └── Bank-Customer-Attrition-Insights-Data.csv
├── docs/
│   └── Analyzing Customer Retention Strategies Using Predictive Analytics.docx
└── notebooks/
    └── (analysis notebooks)
```

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
jupyter notebook
```

## Keywords

Customer retention · Predictive analytics · Churn prediction · Banking sector · Machine learning

## Future Work

- Hyperparameter tuning for improved model accuracy
- Additional models: SVM, Gradient Boosting, Neural Networks
- Real-time deployment with domain-specific features
- Integration of external data sources for better generalizability

## References

See the full research paper in `docs/` for a complete literature review and reference list.

## License

This project is for academic and educational purposes.
