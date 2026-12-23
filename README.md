# Inventory Management & Sales Analytics

A Python-based inventory and order management system built with SQLite. The project handles product inventory, customer orders, discounts, stock updates, and sales analytics, with visualizations generated using Matplotlib.

## Features

### Order Management
- Create and manage customer orders.
- Add, remove, and update order items.
- Retrieve individual orders and their complete details.
- Confirm and cancel orders.
- Validate product availability before confirming orders.
- Automatically deduct stock when orders are confirmed and restore it when cancelled.

### Inventory Management
- Retrieve product information and stock levels.
- Prevent orders from exceeding available inventory.
- Calculate current inventory value.
- Track product quantities and stock distribution.

### Sales Analytics
- Calculate total revenue, number of orders, and average order value.
- Analyze monthly revenue and sales performance.
- Compare revenue and quantities sold across products.
- Analyze revenue by customer type.
- Calculate customer and product discounts.

### Data Visualization
- Monthly revenue and revenue trends.
- Product revenue and quantity comparisons.
- Revenue by customer type.
- Current stock levels and inventory value.
- Stock distribution.
- Monthly order volume and average order value.

## Technologies

- **Python 3.11**
- **SQLite** — relational database and data persistence.
- **Pandas** — data manipulation and analysis.
- **NumPy** — numerical operations.
- **Matplotlib** — data visualization.

## Project Structure

```text
inventory-management/
│
├── main.py
├── database.py
├── orders.py
├── analytics.py
├── visualizations.py
├── inventory management.db
├── requirements.txt
└── README.md
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `main.py` | Coordinates application execution. |
| `database.py` | Establishes the SQLite database connection. |
| `orders.py` | Handles order operations and inventory transactions. |
| `analytics.py` | Retrieves, processes, and analyzes sales data. |
| `visualizations.py` | Generates charts and visual reports. |

## Installation

1. Open a terminal in the project directory.

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
python main.py
```

## Usage

The application connects to the SQLite database, retrieves the relevant data, performs sales analysis, and generates visualizations.

## Database

The database uses a relational structure with the following main tables:

- **products** — product information, prices, discounts, and stock quantities.
- **clients** — customer information and customer types.
- **employees** — employee information.
- **orders** — order details, dates, statuses, and financial totals.
- **order_items** — individual products included in each order, including purchase-time prices and discounts.

Order confirmation and cancellation use database transactions to maintain consistency between order records and inventory quantities.

## Learning Objectives

This project was developed to practice:

- Relational database design and SQL queries.
- Python and SQLite integration.
- CRUD operations and transaction management.
- Data manipulation and analysis with Pandas.
- Sales analysis and aggregation.
- Data visualization with Matplotlib.
- Modular Python project organization.

## Future Improvements

- Interactive dashboards using Power BI.
- Automated testing and expanded test coverage.
- Improved reporting and filtering options.