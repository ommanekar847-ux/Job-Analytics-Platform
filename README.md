# 🧠 Job Analytics Platform

### Job Market Analytics & Career Intelligence System

**Python | PostgreSQL | Streamlit | Plotly | Pandas | Scikit-learn | REST API**

## 📌 Project Overview

Tech Talent Intelligence Platform is an end-to-end data analytics and data engineering platform designed to analyze technology job market trends using historical datasets and live job postings.

The platform provides actionable insights into skill demand, salary trends, hiring patterns, geographical opportunities, experience requirements, and career recommendations.

Unlike a standalone visualization dashboard, this platform integrates data extraction, transformation, validation, database management, analytics, and interactive visualization.

## 📊 Project Statistics

| Parameter | Details |
|---|---|
| Last confirmed job records | 11,404 |
| Historical job records | 11,364 |
| Live job records | 40 |
| Skill dictionary | 146 skills |
| Database tables | 7 |
| Dashboard modules | 7 |
| Experience categories | 4 |
| Live API | Himalayas Jobs API |
| Database | PostgreSQL |

*Record counts reflect the last confirmed database snapshot and may increase with subsequent data ingestion.*

## 🎯 Project Objectives

- Analyze current technology job market trends.
- Identify the most in-demand technical skills.
- Compare salary trends across skills and locations.
- Understand experience-level requirements.
- Integrate historical and live job market data.
- Provide personalized career recommendations.
- Automate data processing through an ETL pipeline.

## 🏗️ System Architecture

```text
Historical Kaggle CSVs     Live Himalayas API
          |                        |
          +-----------+------------+
                      |
               Data Extraction
                      |
              Data Transformation
                      |
               Data Validation
                      |
             PostgreSQL Database
                      |
               Analytics Engine
                      |
          +-----------+------------+
          |                        |
   Streamlit Dashboard      Career Advisor
```

## ✨ Key Features

### 1. Multi-Source Data Integration

- Historical job market datasets
- Live job postings through REST API
- Unified data structure
- Support for additional data sources

### 2. Automated ETL Pipeline

- Data extraction
- Data cleaning
- Duplicate handling
- Salary normalization
- Skill extraction
- Location standardization
- Data validation
- PostgreSQL data loading

### 3. Live Job Market Integration

The platform integrates the Himalayas Jobs API to retrieve current job postings.

Available information may include:

- Job title
- Company name
- Job location
- Salary information
- Job description
- Application URL
- Work mode

Live records are processed through the ETL pipeline and stored in PostgreSQL. Dashboard insights reflect the latest successfully ingested data.

### 4. Normalized Database

The PostgreSQL database contains seven interconnected tables:

| Table | Purpose |
|---|---|
| companies | Company information |
| locations | Geographic information |
| experience_levels | Experience categories |
| skills | Technical skill information |
| jobs | Job posting records |
| salaries | Salary information |
| job_skills | Job and skill relationships |

### 5. Interactive Dashboard

The platform contains seven interactive dashboard modules.

| Module | Function |
|---|---|
| Executive Dashboard | Overall job market summary |
| Skill Intelligence | Skill demand and relationships |
| Salary Intelligence | Salary comparison and distribution |
| Location Intelligence | Geographic hiring trends |
| Experience Intelligence | Experience-level analysis |
| Technology Trends | Technology demand comparison |
| Career Advisor | Skill gap and career recommendations |

### 6. Machine Learning Component

The project includes a Random Forest-based salary prediction component.

The model is designed to estimate salaries using relevant job characteristics and technical skills.

Salary prediction requires sufficient training data and a successfully trained model.

### 7. Career Recommendation System

- User skill profile analysis
- Market demand comparison
- Skill gap identification
- Recommended skills
- Salary insights where available

## 🛠️ Technology Stack

| Layer | Technology |
|---|---|
| Programming Language | Python |
| Database | PostgreSQL |
| Data Processing | Pandas, NumPy |
| Data Visualization | Plotly |
| Frontend | Streamlit |
| Machine Learning | Scikit-learn |
| Data Validation | Pydantic |
| Database Connectivity | SQLAlchemy |
| API Integration | REST API, Requests |
| Containerization | Docker, Docker Compose |
| Version Control | Git and GitHub |
| Development Environment | VS Code |

## 📂 Project Structure

```text
Job-Analytics-Platform/
├── .streamlit/
├── analytics/
├── app/
│   ├── components/
│   ├── views/
│   ├── main.py
│   └── theme.py
├── config/
├── data/
│   └── dictionaries/
├── database/
├── etl/
│   ├── extractor.py
│   ├── transformer.py
│   ├── validators.py
│   ├── loader.py
│   ├── pipeline.py
│   └── live_job_extractor.py
├── ml/
├── scripts/
├── tests/
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## 🚀 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/ommanekar847-ux/Job-Analytics-Platform.git
cd Job-Analytics-Platform
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```cmd
venv\Scripts\activate
```

Activate on Linux or macOS:

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

On Windows:

```cmd
copy .env.example .env
```

Configure the PostgreSQL database connection and any required API credentials in the `.env` file.

Never publish private credentials to GitHub.

### Step 5: Start PostgreSQL

Use an existing PostgreSQL installation or start the database using Docker:

```bash
docker-compose up -d db
```

### Step 6: Initialize the Database

```bash
python scripts/setup_database.py
```

### Step 7: Prepare Historical Datasets

Create the `data/raw/` directory and place the supported CSV datasets inside it.

Supported datasets include:

- India Tech Jobs 2024–26
- Global AI Job Market 2025
- Software Engineer Jobs and Salaries 2024

Raw datasets are excluded from the GitHub repository and must be obtained separately.

### Step 8: Run the ETL Pipeline

```bash
python scripts/run_etl.py
```

### Step 9: Train the ML Model (Optional)

```bash
python scripts/train_model.py
```

### Step 10: Launch the Dashboard

```bash
python -m streamlit run app/main.py
```

Open the application in your browser:

http://localhost:8501

## 📈 Dashboard Visualizations

- KPI cards
- Interactive bar charts
- Salary distribution histograms
- Box plots
- Donut charts
- Skill co-occurrence heatmaps
- Technology treemaps
- Scatter plots
- Comparative analytics

## 🔍 How This Project Differs from a Standalone BI Dashboard

| Feature | Tech Talent Intelligence Platform |
|---|---|
| Custom ETL pipeline | Python-based |
| Database | Normalized PostgreSQL |
| Live data | REST API integration |
| Data validation | Pydantic |
| Machine learning | Salary prediction component |
| Career recommendations | Rule-based analysis |
| User interface | Custom Streamlit application |
| Source code | Version-controlled Python modules |

## 🧪 Testing

Run the available test suite:

```bash
pytest tests/ -v
```

## 🔐 Data Security

- Environment-based configuration
- Private credentials excluded from Git tracking
- Raw datasets excluded from the repository
- Database connection configuration
- Structured data validation

## 🔮 Future Enhancements

- Expand live job data coverage
- Integrate additional job market APIs
- Automated scheduled data ingestion
- Advanced salary prediction
- Resume-based skill gap analysis
- Job recommendation engine
- Historical trend forecasting
- Cloud deployment


**Domain:** Data Science, Data Engineering, Job Market Analytics and Machine Learning

## 🔗 GitHub Repository

https://github.com/ommanekar847-ux/Job-Analytics-Platform

---

**Job Analytics — Transforming Job Market Data into Career Intelligence.**
