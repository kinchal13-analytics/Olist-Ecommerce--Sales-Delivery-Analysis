import pandas as pd
import numpy as np

orders = pd.read_csv('olist_orders_dataset.csv')
items = pd.read_csv('olist_order_items_dataset.csv')
products = pd.read_csv('olist_products_dataset.csv')
customers = pd.read_csv('olist_customers_dataset.csv')
sellers = pd.read_csv('olist_sellers_dataset.csv')
reviews = pd.read_csv('olist_order_reviews_dataset.csv')
payments = pd.read_csv('olist_order_payments_dataset.csv')
category_trans = pd.read_csv('product_category_name_translation.csv')

print("Orders shape:", orders.shape)
print("Items shape:", items.shape)

orders = orders[orders['order_status'] == 'delivered'].copy()

date_cols = [
    'order_purchase_timestamp',
    'order_approved_at',
    'order_delivered_carrier_date',
    'order_delivered_customer_date',
    'order_estimated_delivery_date'
]

for col in date_cols:
    orders[col] = pd.to_datetime(orders[col])

orders['delivery_days'] = (orders['order_delivered_customer_date'] - orders['order_purchase_timestamp']).dt.days
orders['delay_days'] = (orders['order_delivered_customer_date'] - orders['order_estimated_delivery_date']).dt.days
orders['is_late'] = np.where(orders['delay_days'] > 0, 1, 0)

print("Late delivery percentage:", round(orders['is_late'].mean() * 100, 2), "%")

products = products.merge(category_trans, on='product_category_name', how='left')
products['product_category_name_english'] = products['product_category_name_english'].fillna('others')

df = orders.merge(items, on='order_id', how='inner')
df = df.merge(products[['product_id', 'product_category_name_english', 'product_weight_g']], on='product_id', how='left')
df = df.merge(customers[['customer_id', 'customer_city', 'customer_state']], on='customer_id', how='left')
df = df.merge(sellers[['seller_id', 'seller_city', 'seller_state']], on='seller_id', how='left')

reviews_clean = reviews.groupby('order_id', as_index=False)['review_score'].mean()
df = df.merge(reviews_clean, on='order_id', how='left')

payments_clean = payments.groupby('order_id', as_index=False).agg({
    'payment_value': 'sum',
    'payment_type': 'first'
})
df = df.merge(payments_clean, on='order_id', how='left')

df['total_order_value'] = df['price'] + df['freight_value']
df['delivery_type'] = np.where(df['customer_state'] == df['seller_state'], 'Same State', 'Interstate')

conditions = [
    df['review_score'] >= 4,
    df['review_score'] == 3,
    df['review_score'] < 3
]
choices = ['Positive', 'Neutral', 'Negative']
df['review_sentiment'] = np.select(conditions, choices, default='No Review')

df = df.dropna(subset=['delivery_days', 'product_weight_g', 'customer_state', 'seller_state']).copy()
df = df.drop_duplicates()

print("Final cleaned dataset shape:", df.shape)
print("Average Review Score (On-time vs Late):")
print(df.groupby('is_late')['review_score'].mean().round(2))

df.to_csv('olist_cleaned_powerbi.csv', index=False)
print("Cleaned file saved successfully!")
