# Olist E-Commerce Sales & Delivery Performance Analysis

## Project Overview
In this project, I analyzed the **Brazilian E-Commerce Public Dataset by Olist**, which contains around **100,000 orders** placed between 2016 and 2018 across 9 relational tables. The main goal of this analysis was to clean and merge the raw data using Python and build an interactive Power BI dashboard to understand sales trends, logistics bottlenecks, and customer satisfaction.

---

## Tools & Technologies Used
* **Python (Pandas & NumPy):** Data cleaning, handling missing values, merging multiple tables, and creating new features like delivery duration, late delivery flags, and review sentiment categories.
* **Microsoft Power BI:** Data modeling, KPI tracking, and multi-page interactive dashboard visualization.

---

## Files in This Repository
* `olist_data_cleaning.py` — Complete Python script used for cleaning, merging, and preparing the dataset.
* `olist_cleaned_powerbi.csv` — Processed and cleaned sample dataset ready for Power BI reporting.
* `Olist_PowerBI_Complete_Charts.pdf` — 3-page interactive Power BI dashboard report covering Sales, Logistics, and Customer Reviews.

---

## Key Business Insights
1. **Sales & Revenue Performance:**
   * Total Orders analyzed: **99,441** (with **96,478** successfully delivered).
   * Total Revenue generated: **$15.84M** with an Average Order Value (AOV) of **$159.33**.
   * **Credit Card** is the most preferred payment method (**73.9%**), followed by Boleto (**19.0%**).
   * <img width="1038" height="596" alt="WhatsApp Image 2026-12-04 at 1 51 47 PM" src="https://github.com/user-attachments/assets/d08f4ffe-a925-440e-8c9b-7204f8a3a3a3" />



2. **Logistics & Delivery Bottlenecks:**
   * Overall On-Time Delivery rate is **91.89%**, while **8.11%** of orders experienced delays.
   * The average delivery time is **12.5 days**. Orders shipped within the same state took an average of **7.9 days**, whereas interstate shipments took **15.1 days**.
   *<img width="1042" height="588" alt="WhatsApp Image 2026-12-04 at 1 51 48 PM" src="https://github.com/user-attachments/assets/8a748eed-1213-4c8b-9c3b-750c0a1b8770" />

     

3. **Impact on Customer Satisfaction:**
   * The overall average customer review score is **4.09 / 5.0** across **99,224** reviews.
   * Delivery speed directly impacts ratings: on-time orders received an average rating of **4.29 stars**, while late deliveries dropped sharply to **2.27 stars**.

---
<img width="1043" height="600" alt="WhatsApp Image 2026-12-04 at 1 51 48 PM" src="https://github.com/user-attachments/assets/42171e75-dbe1-479c-ac7a-0fd2429c10ac" />





## Recommendations
* **Partner with Regional Carriers:** Improve logistics partnerships for interstate routes (especially to states like AL, MA, and SE) to reduce the 15.1-day shipping window.
* **Proactive Delay Alerts:** Notify customers early when an order is likely to miss its estimated delivery date to minimize 1-star ratings.

---

## Dataset Source
* [Brazilian E-Commerce Public Dataset by Olist (Kaggle)](https://kaggle.com)
*

