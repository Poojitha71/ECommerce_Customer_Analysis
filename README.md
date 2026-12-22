# 🛒 E-Commerce Customer Analysis

## 📌 Project Overview

An end-to-end Data Analytics project focused on analyzing e-commerce sales performance, customer purchasing behaviour, and customer segmentation.

The project uses Python for data processing and analysis, Pandas for data manipulation, Plotly for interactive visualizations, and Streamlit to build an interactive business intelligence dashboard.

**Note:** This project uses a synthetic dataset created for educational and portfolio purposes.

## 🎯 Project Objectives

- Analyze overall e-commerce sales performance.
- Identify top-performing products and categories.
- Understand customer purchasing patterns.
- Analyze revenue across different cities.
- Evaluate payment method preferences.
- Perform RFM analysis and customer segmentation.
- Build an interactive business intelligence dashboard.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Git and GitHub

## 📂 Project Structure

```text
ECommerce_Customer_Analysis/
│
├── dataset/
│   ├── ecommerce_data.csv
│   ├── ecommerce_cleaned.csv
│   └── rfm_customer_segments.csv
│
├── notebooks/
│
├── src/
│   ├── generate_dataset.py
│   ├── data_cleaning.py
│   ├── analysis.py
│   ├── visualizations.py
│   └── rfm_analysis.py
│
├── screenshots/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 📊 Key Features

### 1. Data Generation and Cleaning
- Generated 2,000 synthetic e-commerce transaction records.
- Checked missing values and duplicate records.
- Validated transaction amounts and data types.

### 2. Exploratory Data Analysis
- Revenue analysis.
- Product and category performance.
- City-wise revenue analysis.
- Monthly sales trends.
- Payment method analysis.

### 3. RFM Customer Segmentation

Used Recency, Frequency, and Monetary metrics to classify customers into:

- Loyal Customers
- Big Spenders
- Recent Customers
- At Risk
- Lost Customers
- Potential Customers

### 4. Interactive Dashboard

Built using Streamlit with:

- Interactive filters.
- Business KPI cards.
- Dynamic business insights.
- Sales performance charts.
- Customer behaviour analysis.
- RFM segmentation.
- Downloadable CSV reports.

## 🚀 How to Run the Project

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the project

```bash
cd ECommerce_Customer_Analysis
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Launch the dashboard

```bash
streamlit run app.py
```

## 📈 Skills Demonstrated

- Data cleaning and preprocessing
- Exploratory Data Analysis (EDA)
- Data aggregation and transformation
- Customer segmentation
- Business performance analysis
- Interactive dashboard development
- Data visualization
- Python project organization

## 👩‍💻 Author
Padamati . Sri Poojitha
Created as part of a hands-on Data Analytics portfolio using Python and Streamlit.
