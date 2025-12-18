# 🧹 Advanced Data Cleaning & Integration Pipeline

## 🌟 Project Overview
This is a professional-grade Python automation tool designed to handle **Real-World, Messy Data**. The script processes multiple sales reports, filters out noise, handles missing values, and merges them into a clean, analysis-ready Excel dataset.

## 🛠️ Tech Stack
- **Python 3.11**
- **Pandas** (Advanced Data Cleaning)
- **OS Module** (File System Automation)

## 🧠 Advanced Features (Handling Errors)
- **Robust Error Handling:** Uses `try/except` blocks to skip empty or corrupted files without stopping the script.
- **Duplicate Removal:** Automatically detects and deletes redundant rows.
- **Null Value Imputation:** Fills missing financial data (`Amount`) with zeros to maintain report integrity.
- **Dynamic File Discovery:** Works perfectly whether you have 10 files or 1000.

## 📊 Business Impact
- **Accuracy:** Guaranteed 100% clean data for decision-making.
- **Resilience:** The script doesn't crash on bad data, it logs the error and continues.
- **Scalability:** Successfully processed 11 files with **609 rows** of cleaned data.