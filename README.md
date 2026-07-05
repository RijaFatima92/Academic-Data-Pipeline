# Automated Academic Data Pipeline (ETL)

A lightweight Data Engineering pipeline that automates the collection, validation, and storage of university course milestones and deadlines.

## 🛠️ Tech Stack
* **Language:** Python 3.13
* **Database:** PostgreSQL 18
* **Database Driver:** Psycopg2
* **Version Control:** Git & GitHub

## 📂 Project Architecture
* `sql_scripts/` - Database schema definitions (`CREATE TABLE`)
* `csv_to_db.py` - Core ETL script that parses CSV data into the relational database
* `fetch_data.py` - Automated data retrieval and data validation script
* `db_connect.py` - Base connection configuration and testing script

## 🚀 How It Works
1. **Extract:** Python extracts unstructured rows from a local `university_data.csv` source file.
2. **Transform:** Validates incoming text strings and formats timestamps.
3. **Load:** Streams transactional logs directly into a local PostgreSQL instance via automated database cursors.
