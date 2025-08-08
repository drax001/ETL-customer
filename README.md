# 🧠 ETL Pipeline: Customer Personality Analysis (SQLite)

This project demonstrates a production-style ETL pipeline that:
- Extracts real-world customer data from the [Customer Personality Analysis](https://www.kaggle.com/datasets/imakash3011/customer-personality-analysis) dataset
- Cleans and transforms the data
- Loads it into a local SQLite warehouse

---

## 💾 Data Fields
- Demographics (age, education, marital status)
- Spending behavior across categories
- Campaign response history
- Total spend, average spend per deal, and more

---

## 🚀 How to Run

1. **Download dataset**  
   From [Kaggle](https://www.kaggle.com/datasets/imakash3011/customer-personality-analysis)  
   Place it as `data/customer_personality.csv`

2. **Install dependencies**
```bash
pip install -r requirements.txt
