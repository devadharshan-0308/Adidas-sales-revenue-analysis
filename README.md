# Adidas US Sales & Revenue Analysis Dashboard

An interactive Business Intelligence (BI) dashboard and analysis workspace designed to track key sales performance metrics, operating profits, margins, and trends of Adidas US Sales.

## Project Structure
* 📊 **`dashboard.py`**: A wide-layout interactive web dashboard written in Python using `Streamlit` and `Plotly`.
* 📓 **`sales_revenue.ipynb`**: A Jupyter Notebook containing exploratory data analysis (EDA), data cleaning, static dashboard plotting (`matplotlib` & `seaborn`), and documented business insights.
* 📁 **`Adidas US Sales Datasets.xlsx`**: The underlying dataset containing 9,648 sales records (Retailer, Product, Region, Units Sold, Total Sales, Operating Margin, Method, etc.).
* 📋 **`requirements.txt`**: List of Python dependencies for local installation.

---

## Local Setup & Run

### 1. Prerequisites
Make sure you have Python (version 3.8 to 3.11 recommended) installed on your system.

### 2. Install Dependencies
Open a terminal in the project directory and run:
```bash
pip install -r requirements.txt
```

### 3. Run the Jupyter Notebook
Open the notebook in VS Code or Jupyter Lab:
```bash
jupyter notebook sales_revenue.ipynb
```
Select your Python kernel and click **Run All** to generate the static report and insights.

### 4. Run the Interactive Streamlit Web App
Launch the web dashboard server:
```bash
streamlit run dashboard.py
```
This will automatically launch the dashboard in your default browser at `http://localhost:8501`.

---

## Deploy to the Web (Streamlit Cloud)
To deploy this dashboard as a public website:
1. Push this repository to your GitHub account.
2. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/) with your GitHub.
3. Click **New App**, select your repository, branch, and specify `dashboard.py` as the main file.
4. Click **Deploy**!
