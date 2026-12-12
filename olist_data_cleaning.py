import pandas as pd
import numpy as np
from google.colab import files

# 1. LOAD FILES
orders = pd.read_csv("olist_orders_dataset.csv")
items = pd.read_csv("olist_order_items_dataset.csv")
payments = pd.read_csv("olist_order_payments_dataset.csv")
reviews = pd.read_csv("olist_order_reviews_dataset.csv")
customers = pd.read_csv("olist_customers_dataset.csv")
products = pd.read_csv("olist_products_dataset.csv")
sellers = pd.read_csv("olist_sellers_dataset.csv")
geo = pd.read_csv("olist_geolocation_dataset.csv")
cat_trans = pd.read_csv("product_category_name_translation.csv")

# 2. Orders Table Cleaning & Delivery Metrics
date_cols = [
    'order_purchase_timestamp', 'order_approved_at',
    'order_delivered_carrier_date', 'order_delivered_customer_date',
    'order_estimated_delivery_date'
]
for col in date_cols:
    orders[col] = pd.to_datetime(orders[col])

orders['delivery_days'] = (orders['order_delivered_customer_date'] - orders['order_purchase_timestamp']).dt.days
orders['estimated_days'] = (orders['order_estimated_delivery_date'] - orders['order_purchase_timestamp']).dt.days
orders['is_late'] = np.where(orders['order_delivered_customer_date'] > orders['order_estimated_delivery_date'], 1, 0)

# 3. Products Cleaning (Missing Values Fill)
products['product_category_name'] = products['product_category_name'].fillna('Unknown')
num_cols = ['product_weight_g', 'product_length_cm', 'product_height_cm', 'product_width_cm']
for col in num_cols:
    products[col] = products[col].fillna(products[col].median())

# 4. 9th Table (Category Translation) Cleaning
cat_trans = cat_trans.drop_duplicates().dropna()

# 5. REMOVE Geolocation Duplicates 
geo_clean = geo.groupby('geolocation_zip_code_prefix', as_index=False).agg({
    'geolocation_lat': 'mean',
    'geolocation_lng': 'mean',
    'geolocation_city': 'first',
    'geolocation_state': 'first'
})

# 6.  Revmove duplicate order_id in review
reviews_clean = reviews.sort_values('review_creation_date').drop_duplicates('order_id', keep='last')

# 7. clean 9 csv file saveing
clean_files = {
    "clean_orders.csv": orders,
    "clean_order_items.csv": items,
    "clean_payments.csv": payments,
    "clean_reviews.csv": reviews_clean,
    "clean_customers.csv": customers,
    "clean_products.csv": products,
    "clean_sellers.csv": sellers,
    "clean_geolocation.csv": geo_clean,
    "clean_category_translation.csv": cat_trans
}

for filename, df in clean_files.items():
    df.to_csv(filename, index=False)
    files.download(filename)

print("files cleaned and download succesfully completed")
