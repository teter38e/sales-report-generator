# sales-report-generator
A Python tool for generating sales reports from Excel files using Pandas.
# Sales Report Generator

A Python tool for automatically generating sales reports from Excel files using Pandas.

## Features

- Reads sales data from Excel files.
- Calculates revenue for each sale.
- Calculates total revenue.
- Groups sales by product.
- Groups sales by city.
- Calculates total orders and units sold.
- Generates an Excel report with four worksheets.
- Handles missing and corrupted Excel files.

## Excel Report

The generated report contains four worksheets:

1. **Summary** — total revenue, total orders, and units sold.
2. **All Sales** — complete sales data with calculated revenue.
3. **By Product** — revenue grouped by product.
4. **By City** — revenue grouped by city.

## Project Structure

```text
Sales_Report_Generator/
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
└── Data/
    ├── Input/
    │   └── sales_data.xlsx
    └── Output/
        └── sales_report.xlsx
```

The Output folder is created automatically. Generated reports are excluded from Git.

## Installation

Clone the repository:

```bash
git clone https://github.com/teter38e/sales-report-generator.git
cd sales-report-generator
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

1. Place an Excel file named `sales_data.xlsx` inside `Data/Input/`.
2. Run the program:

```bash
python main.py
```

3. The generated report will be saved in `Data/Output/sales_report.xlsx`.

## Technologies

- Python
- Pandas
- OpenPyXL
- Git and GitHub

## Author

GitHub: https://github.com/teter38e