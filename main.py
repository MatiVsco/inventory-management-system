import pandas as pd
import analytics
import visualizations


def main():

    # Sales analysis
    df = analytics.display_sales_data()
    sales_analysis = analytics.analyze_sales(df)

    print("\nSales Summary")
    print(f"Total orders: {sales_analysis['total_orders']}")
    print(f"Total revenue: {sales_analysis['total_revenue']}")
    print(f"Average order value: {sales_analysis['average_order_value']}")
    print(f"Total discounts: {sales_analysis['total_discounts']}")

    # Product analysis
    product_data = analytics.retrieve_product_sales()

    df_products = pd.DataFrame(product_data, columns=[
        "product_id",
        "product_name",
        "quantity",
        "price",
        "product_discount"
    ])

    product_revenue, quantity_sold = analytics.analyze_product_sales(df_products)

    # Customer analysis
    customer_data = analytics.analyze_customer_sales()

    df_customers = pd.DataFrame(customer_data, columns=[
        "client_type",
        "total_orders",
        "total_revenue",
        "average_order_value"
    ])

    # Inventory analysis
    df_inventory = analytics.analyze_current_stock()
    df_inventory["inventory_value"] = (
        df_inventory["stock_quantity"] * df_inventory["price"]
    )

    # Monthly performance
    monthly_performance = analytics.analyze_monthly_performance(df)

    # Visualizations
    visualizations.plot_monthly_revenue(sales_analysis["monthly_revenue"])
    visualizations.plot_product_revenue(product_revenue, quantity_sold)
    visualizations.plot_customer_revenue(df_customers)
    visualizations.plot_current_stock(df_inventory)
    visualizations.plot_stock_distribution(df_inventory)
    visualizations.plot_monthly_performance(monthly_performance)


if __name__ == "__main__":
    main()