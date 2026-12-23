import pandas as pd
from database import cursor

def retrieve_sales_data():
    cursor.execute("""
        SELECT 
            orders.order_id,
            orders.order_date,
            orders.subtotal,
            orders.client_discount_amount,
            orders.total
        FROM orders
        WHERE orders.order_status = 'Confirmed'   
    """)
    
    orders_data = cursor.fetchall()
    
    if not orders_data:
        raise ValueError("No confirmed orders data found")
    
    return orders_data

def display_sales_data():
    sales_data = retrieve_sales_data()
    df = pd.DataFrame(sales_data, columns=[
        "order_id",
        "order_date",
        "subtotal",
        "client_discount_amount",
        "total"
    ])

    df["order_date"] = pd.to_datetime(df["order_date"])
    pd.options.display.float_format = '{:,.2f}'.format

    print(df.to_string(index=False))
    
    return df

def retrieve_sales_data():
    cursor.execute("""
        SELECT 
            orders.order_id,
            orders.order_date,
            orders.subtotal,
            orders.client_discount_amount,
            orders.total
        FROM orders
        WHERE orders.order_status = 'Confirmed'   
    """)
    
    orders_data = cursor.fetchall()
    
    if not orders_data:
        raise ValueError("No confirmed orders data found")
    
    return orders_data

def display_sales_data():
    sales_data = retrieve_sales_data()
    df = pd.DataFrame(sales_data, columns=[
        "order_id",
        "order_date",
        "subtotal",
        "client_discount_amount",
        "total"
    ])

    df["order_date"] = pd.to_datetime(df["order_date"])
    pd.options.display.float_format = '{:,.2f}'.format

    print(df.to_string(index=False))
    
    return df
    
def analyze_sales(df):
    total_orders = df.shape[0]
    total_revenue = round(float(df["total"].sum()), 2)
    average_order_value = round(float(df["total"].mean()), 2)
    total_discounts = round(float(df["client_discount_amount"].sum()), 2)
    
    monthly_revenue = (
        df.groupby(df["order_date"].dt.to_period("M"))["total"]
        .sum()
        .sort_index()
    )

    
    return {"total_orders": total_orders, "total_revenue": total_revenue, "average_order_value": average_order_value, "total_discounts": total_discounts, "monthly_revenue": monthly_revenue}

def retrieve_product_sales():
    cursor.execute("""
                   SELECT order_items.product_id, products.product_name, order_items.quantity, order_items.price, order_items.product_discount
                   FROM order_items
        
                   JOIN products ON order_items.product_id = products.product_id
                   JOIN orders ON order_items.order_id = orders.order_id
                   
                   WHERE orders.order_status = 'Confirmed'
                   """
                   )
    
    return cursor.fetchall()

def analyze_product_sales(df_products):
    df_products["revenue"] = (
        df_products["quantity"]
        * df_products["price"]
        * (1 - df_products["product_discount"] / 100)
    )

    product_revenue = (
        df_products.groupby("product_name")["revenue"]
        .sum()
        .sort_values()
    )
    
    quantity_sold = (
        df_products.groupby("product_name")["quantity"]
        .sum()
        .sort_values()
    )

    return product_revenue, quantity_sold

def analyze_customer_sales():
    cursor.execute("""
                   SELECT 
                          client_type_at_purchase,
                          count(client_type_at_purchase) AS total_orders,
                          round(sum(total), 2) AS total_revenue,
                          round(AVG(total), 2) AS average_order_value
                   FROM orders
                   WHERE order_status = 'Confirmed'
                   GROUP BY client_type_at_purchase 
                   """)
    
    items = cursor.fetchall()
    
    if not items:
        raise ValueError("No data available")
        
    return items

def analyze_current_stock():
    cursor.execute("""
                   SELECT product_id, product_name, stock_quantity, price
                   FROM products
                   """)
    
    stock = cursor.fetchall()
    
    df_inventory = pd.DataFrame(stock, columns=[
    "product_id",
    "product_name",
    "stock_quantity",
    "price",
])
    return df_inventory

def analyze_monthly_performance(df):
    monthly = (
            df.groupby(df["order_date"].dt.to_period("M"))
            .agg(
                orders=("order_id", "count"),
                revenue=("total", "sum")
            )
        )
    
    monthly["aov"] = monthly["revenue"] / monthly["orders"]
    
    return monthly