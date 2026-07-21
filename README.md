# Croissant Quality Control & SPC Dashboard

An automated **Statistical Process Control (SPC)** and multi-batch sampling web application designed for laminated dough production, developed with Python and Streamlit.

---

## Project Overview
This tool bridges the gap between industrial quality management and modern data science. It helps quality assurance (QA) engineers and operations managers evaluate production batches in real time, apply standardized sampling criteria, track dimensional consistency, and generate executive compliance reports.

---

## Key Features
* **MIL-STD-105E Sampling Simulation:** Automated acceptance/rejection batch verdicts based on Acceptable Quality Level (AQL) standards.
* **Multi-Batch Analysis:** Evaluates multiple production batches independently, calculating defect counts, pass/fail status, and process alerts.
* **Dimensional SPC Analytics:** Computes parameter averages (Weight in grams, Length in centimeters) per batch and visualizes overall defect distribution through interactive scatter plots.
* **Executive Summary & Reporting:** Generates dynamic operational conclusions and allows users to export full compliance reports instantly as CSV files.
* **Visual Inspection Gallery:** Built-in multi-image layout comparing ideal raw croissants, defective pieces, and side-by-side batch comparisons.

---

## Technologies Used
* **Python** (Core programming language)
* **Streamlit** (Web application framework & UI)
* **Pandas** (Data manipulation and multi-batch grouping)
* **Matplotlib** (Data visualization & defect mapping)

---

## How to Run Locally

1. Clone this repository or download the files.
2. Ensure you have Python installed, then install the required libraries:
   ```bash
   pip install streamlit pandas matplotlib
