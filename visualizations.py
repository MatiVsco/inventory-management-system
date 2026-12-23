import matplotlib.pyplot as plt
import numpy as np

def plot_monthly_revenue(monthly_revenue):
    plt.figure(figsize=(10, 5))
    
    months = monthly_revenue.index.strftime("%Y-%m")
    revenue = monthly_revenue.values

    plt.bar(months, revenue, alpha=1, label="Monthly revenue", color="skyblue")
    plt.plot(months, revenue, marker="o", linewidth=2, label="Revenue trend", color="darkblue")
    
    plt.title("Monthly Revenue")
    plt.xlabel("Month")
    plt.ylabel("Revenue ($)")

    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_product_revenue(product_revenue, quantity_sold):
    _, ax1 = plt.subplots(figsize=(10, 6))

    products = product_revenue.index
    revenue = product_revenue.values
    quantity = quantity_sold.reindex(products).values

    x = np.arange(len(products))
    width = 0.35

    ax1.bar(
        x - width/2,
        revenue,
        width,
        color="red",
        label="Revenue"
    )

    ax2 = ax1.twinx()

    ax2.bar(
        x + width/2,
        quantity,
        width,
        color="blue",
        label="Quantity sold"
    )
    
    handles1, labels1 = ax1.get_legend_handles_labels()
    handles2, labels2 = ax2.get_legend_handles_labels()

    ax1.legend(handles1 + handles2, labels1 + labels2, loc="upper left")

    ax1.set_xticks(x)
    ax1.set_xticklabels(products, rotation=45, ha="right")

    ax1.set_ylabel("Revenue ($)")
    ax2.set_ylabel("Quantity sold")
    ax1.set_title("Product Performance")

    plt.tight_layout()
    plt.show()
    
def plot_customer_revenue(df_customers):
    plt.figure(figsize=(10, 5))
    
    plt.barh(df_customers['client_type'], df_customers['total_revenue'], alpha=1, color="royalblue")
        
    plt.title("Total Revenue per Customer Type")
    plt.xlabel("Revenue ($)")
    plt.ylabel("Customer Type")
            
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    
def plot_current_stock(df_inventory):
    _, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

    bars = ax1.barh(
        df_inventory["product_name"],
        df_inventory["stock_quantity"],
        color="royalblue"
    )

    ax1.bar_label(bars, padding=3, fmt="%d")

    ax1.set_title("Current Stock per Product")
    ax1.set_xlabel("Units")
    ax1.set_ylabel("Product")

    ax2.barh(
        df_inventory["product_name"],
        df_inventory["inventory_value"],
        color="darkorange"
    )
    
    plt.tight_layout()
    plt.show()
  
def plot_stock_distribution(df_inventory):
    plt.figure(figsize=(8, 8))

    plt.pie(
        df_inventory["stock_quantity"],
        labels=df_inventory["product_name"],
        autopct="%1.1f%%",
        startangle=90,
)

    plt.title("Current Stock Distribution")
    plt.tight_layout()
    plt.show()    
       
def plot_monthly_performance(monthly):
    _, ax1 = plt.subplots(figsize=(12, 6))

    months = monthly.index.astype(str)

    bars = ax1.bar(
        months,
        monthly["orders"],
        color="skyblue",
        label="Orders",
        alpha=0.8
    )

    ax2 = ax1.twinx()

    line, = ax2.plot(
        months,
        monthly["aov"],
        color="teal",
        marker="o",
        linewidth=2,
        label="AOV"
    )

    ax1.set_xlabel("Month")
    ax1.set_ylabel("Number of Orders")
    ax2.set_ylabel("Average Order Value ($)")

    ax1.set_title("Monthly AOV & Transactions")
    ax1.tick_params(axis="x", rotation=45)

    ax1.legend(
        [bars, line],
        ["Orders", "AOV"],
        loc="upper left"
    )

    plt.tight_layout()
    plt.show()
    
