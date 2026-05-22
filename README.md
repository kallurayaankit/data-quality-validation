# Data Quality Validation

![CI](https://github.com/kallurayaankit/data-quality-validation/actions/workflows/ci.yml/badge.svg)

A lightweight data quality test suite using **pandas** and **pytest**.  
It validates CSV data against common quality rules – proving that **any dataset can be tested like code**.

## What it checks
- No missing values in critical columns (`id`, `email`)
- Unique IDs (no duplicates)
- Age values between 0 and 120

If any rule is broken, the test fails and writes a report.

## Why it matters
Data pipelines often break silently. This project shows how to build automated quality gates around raw data – a skill every modern SDET should have.

## Setup (local)

```bash
git clone https://github.com/kallurayaankit/data-quality-validation.git
cd data-quality-validation
python -m venv venv
venv\Scripts\activate.bat   # or `source venv/bin/activate` on Mac/Linux
pip install -r requirements.txt
pytest