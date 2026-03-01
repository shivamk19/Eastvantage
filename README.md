# Data Engineer Assignment – Company XYZ

## Objective
Extract total quantities of each item purchased per customer aged 18–35.

Two solutions implemented:
1. Pure SQL
2. Pandas

Both produce identical CSV output.

---

## Setup Instructions

### 1. Clone Repository
git clone <your-repo-url>
cd data-engineer-assignment

### 2. Create Virtual Environment
python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

### 3. Install Dependencies
pip install -r requirements.txt

### 4. Place Database
Put the provided SQLite database inside:
data/xyz_sales.db

---

## Run Solutions

### SQL Solution
python src/sql_solution.py

### Pandas Solution
python src/pandas_solution.py

### Validate Outputs
python src/validate_outputs.py

---

## Output Format

Customer;Age;Item;Quantity

Semicolon delimiter.
No decimal values.
Items with zero total are omitted.
NULL quantities are excluded.
