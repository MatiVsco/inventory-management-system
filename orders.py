import pandas as pd
from database import connection, cursor

def deduct_stock(product_id, quantity):
    if type(quantity) is not int or quantity <= 0:
        raise ValueError("Quantity must be a positive integer")
    
    cursor.execute("""
        UPDATE products
        SET stock_quantity = stock_quantity - ?
        WHERE product_id = ?
        AND stock_quantity >= ?
    """, (quantity, product_id, quantity))
    
    if cursor.rowcount == 0:
        raise ValueError(f"Insufficient stock or product not found")

    return cursor.rowcount

def create_order(client_id, employee_id, order_date, client_type_at_purchase, client_discount):
    cursor.execute("""
            INSERT INTO orders (
                client_id, 
                employee_id, 
                order_date, 
                client_type_at_purchase,
                client_discount
            )
            VALUES (?, ?, ?, ?, ?)
        """, (client_id, employee_id, order_date, client_type_at_purchase, client_discount))
    order_id = cursor.lastrowid
    return order_id

def retrieve_product(product_id):
    cursor.execute("""
        SELECT price, discount, stock_quantity FROM products WHERE product_id = ?
    """, (product_id,))
    
    product = cursor.fetchone()
    if product is None:
        raise ValueError(f"Product with ID {product_id} not found")
    
    return product

def retrieve_stock(product_id):
    cursor.execute("""
        SELECT stock_quantity
        FROM products
        WHERE product_id = ?
    """, (product_id,))

    result = cursor.fetchone()

    if result is None:
        raise ValueError(f"Product ID {product_id} not found")

    return result[0]

def add_order_item(order_id, product_id, quantity):
    product_info = retrieve_product(product_id)
    price, discount, stock_quantity = product_info
    order_status = retrieve_order_status(order_id)
    
    if order_status != 'Pending':
        raise ValueError(f"Cannot add items to order ID {order_id} with status '{order_status}'")
    
    if type(quantity) is not int or quantity <= 0:
        raise ValueError("Quantity must be a positive integer")

    if stock_quantity < quantity:
        raise ValueError(f"Insufficient stock for product ID {product_id}")
    
    cursor.execute("""
            INSERT INTO order_items (order_id, product_id, quantity, price, product_discount)
            VALUES (?, ?, ?, ?, ?)
        """, (order_id, product_id, quantity, price, discount))
    
    order_item_id = cursor.lastrowid
    return order_item_id

def remove_order_item(order_id, product_id):
    order_status = retrieve_order_status(order_id)
    
    if order_status != 'Pending':
        raise ValueError(f"Cannot remove items from order ID {order_id} with status '{order_status}'")
    
    cursor.execute("""
        DELETE FROM order_items
        WHERE order_id = ? AND product_id = ?
    """, (order_id, product_id))
    
    if cursor.rowcount == 0:
        raise ValueError(f"No order item found for order ID {order_id} and product ID {product_id}")
    
    return cursor.rowcount

def update_order_item_quantity(order_id, product_id, new_quantity):
    order_status = retrieve_order_status(order_id)
    
    if order_status != 'Pending':
        raise ValueError(f"Cannot update items in order ID {order_id} with status '{order_status}'")
    
    if type(new_quantity) is not int or new_quantity <= 0:
        raise ValueError("New quantity must be a positive integer")

    cursor.execute("""
        UPDATE order_items
        SET quantity = ?
        WHERE order_id = ? AND product_id = ?
    """, (new_quantity, order_id, product_id))
    
    if cursor.rowcount == 0:
        raise ValueError(f"No order item found for order ID {order_id} and product ID {product_id}")
    
    return cursor.rowcount

def retrieve_client(client_id):
    cursor.execute("""
        SELECT client_type, discount FROM clients WHERE client_id = ?
    """, (client_id,))
    
    client = cursor.fetchone()

    if client is None:
        raise ValueError(f"Client with ID {client_id} not found")

    return client

def calculate_order_subtotal(order_id):
    cursor.execute("""
        SELECT quantity, price, product_discount FROM order_items WHERE order_id = ?
    """, (order_id,))
    
    items = cursor.fetchall()
    subtotal = 0
    
    for quantity, price, product_discount in items:
        discounted_price = price * (1 - product_discount / 100)
        subtotal += discounted_price * quantity
        
    return subtotal

def calculate_order_total(subtotal, client_discount):
    return subtotal * (1 - client_discount / 100)
        
def retrieve_order_items(order_id):
    cursor.execute("""
        SELECT product_id, quantity FROM order_items WHERE order_id = ?
    """, (order_id,))
    
    items = cursor.fetchall()
    
    if not items:
        raise ValueError(f"No items found for order ID {order_id}")
    
    return [
        {"product_id": product_id, "quantity": quantity}
        for product_id, quantity in items
    ]
    
def confirm_order(order_id):
    try:
        order_status = retrieve_order_status(order_id)


        if order_status != 'Pending':
            raise ValueError(
                f"Cannot confirm order ID {order_id} with status '{order_status}'"
            )
            
        order_items = retrieve_order_items(order_id)
        
        for item in order_items:
            product_id = item["product_id"]
            quantity = item["quantity"]
            
            stock_quantity = retrieve_stock(product_id)
            if stock_quantity < quantity:
                raise ValueError(
                    f"Insufficient stock for product ID {product_id} to confirm order ID {order_id}"
                )
        
        for item in order_items:
            product_id = item["product_id"]
            quantity = item["quantity"]
            
            deduct_stock(product_id, quantity)
            
        cursor.execute("""
            SELECT client_discount
            FROM orders
            WHERE order_id = ?
        """, (order_id,))

        client_discount = cursor.fetchone()[0]
        
        subtotal = calculate_order_subtotal(order_id)
        client_discount_amount = subtotal * (client_discount / 100)
        total = calculate_order_total(subtotal, client_discount)
        
        cursor.execute("""
            UPDATE orders
            SET subtotal = ?, client_discount_amount = ?, total = ?
            WHERE order_id = ?
        """, (subtotal, client_discount_amount, total, order_id))  
                
        cursor.execute("""
            UPDATE orders
            SET order_status = 'Confirmed'
            WHERE order_id = ? AND order_status = 'Pending'
        """, (order_id,))

        if cursor.rowcount != 1:
            raise ValueError(f"Could not confirm order ID {order_id}")
        
        connection.commit()
        return order_id

    except Exception:
        connection.rollback()
        raise
    
def cancel_order(order_id):
    try:
        if not isinstance(order_id, int) or order_id <= 0:
            raise ValueError("Order ID must be a positive integer")
    
        cursor.execute(
                "SELECT order_status FROM orders WHERE order_id = ?",
        (order_id,))


        order = cursor.fetchone()

        if order is None:
            raise ValueError(f"Order ID {order_id} not found")

        if order[0] != 'Confirmed':
            raise ValueError(f"Order ID {order_id} cannot be cancelled")
        order_items = retrieve_order_items(order_id)
        
        for item in order_items:
            product_id = item["product_id"]
            quantity = item["quantity"]
            
            cursor.execute("""
                UPDATE products
                SET stock_quantity = stock_quantity + ?
                WHERE product_id = ?
            """, (quantity, product_id))
            
            if cursor.rowcount != 1:
                raise ValueError(f"Product ID {product_id} not found")
            
        cursor.execute("""
            UPDATE orders
            SET order_status = 'Cancelled'
            WHERE order_id = ? AND order_status = 'Confirmed'
        """, (order_id,))
        
        if cursor.rowcount != 1:
            raise ValueError(f"Could not cancel order ID {order_id}")
        
        connection.commit()
        return order_id

    except Exception:
        connection.rollback()
        raise
    
def retrieve_order_status(order_id):
    cursor.execute("""
        SELECT order_status FROM orders WHERE order_id = ?
    """, (order_id,))
    
    status = cursor.fetchone()
    
    if not status:
        raise ValueError(f"Order ID {order_id} not found")
    
    return status[0]

def retrieve_order(order_id):
    cursor.execute("""
        SELECT client_id, employee_id, order_date, client_type_at_purchase, client_discount, subtotal, client_discount_amount, total, order_status
        FROM orders
        WHERE order_id = ?
    """, (order_id,))
    
    order = cursor.fetchone()
    
    if not order:
        raise ValueError(f"Order ID {order_id} not found")
    
    order_details = {
        "client_id": order[0],
        "employee_id": order[1],
        "order_date": order[2],
        "client_type_at_purchase": order[3],
        "client_discount": order[4],
        "subtotal": order[5],
        "client_discount_amount": order[6],
        "total": order[7],
        "order_status": order[8]
    }
    
    return order_details

def retrieve_full_order(order_id):
    cursor.execute("""
        SELECT orders.order_id, orders.client_id, clients.client_name, clients.email, orders.client_type_at_purchase, orders.client_discount, orders.employee_id, employees.employee_name, employees.email, orders.order_status, orders.subtotal, orders.client_discount_amount, orders.total, order_items.product_id, products.product_name, order_items.price, order_items.quantity, order_items.product_discount, orders.order_date
        FROM orders
        JOIN order_items ON orders.order_id = order_items.order_id
        JOIN clients ON orders.client_id = clients.client_id
        JOIN employees ON orders.employee_id = employees.employee_id
        JOIN products ON order_items.product_id = products.product_id
        WHERE orders.order_id = ?
""", (order_id,))
    
    items = cursor.fetchall()
    
    if not items: 
        raise ValueError(f"No items found for order ID {order_id}")
    
    return {
        "order_id": items[0][0],
        "client_id": items[0][1],
        "client_name": items[0][2],
        "client_email": items[0][3],
        "client_type_at_purchase": items[0][4],
        "client_discount": items[0][5],
        "employee_id": items[0][6],
        "employee_name": items[0][7],
        "employee_email": items[0][8],
        "order_status": items[0][9],
        "subtotal": items[0][10],
        "client_discount_amount": items[0][11],
        "total": items[0][12],
        "items": [
            {
                "product_id": item[13],
                "product_name": item[14],
                "price": item[15],
                "quantity": item[16],
                "product_discount": item[17]
            }
            for item in items
        ],
        "order_date": items[0][18]
    }
    
def display_order(order):
    # Display general order information
    print(f"\nOrder ID: {order['order_id']}")
    print(f"Order Date: {order['order_date']}")
    print(f"Order Status: {order['order_status']}")
    
    # Display client information
    print(f"\nClient ID: {order['client_id']}")
    print(f"Client Name: {order['client_name']}")
    print(f"Client Email: {order['client_email']}")
    print(f"Client Type at Purchase: {order['client_type_at_purchase']}")
    print(f"Client Discount Amount: {order['client_discount_amount']}")
    
    # Display employee information
    print(f"\nEmployee ID: {order['employee_id']}")
    print(f"Employee Name: {order['employee_name']}")
    print(f"Employee Email: {order['employee_email']}\n")
    
    # Display order items
    items_df = pd.DataFrame(order['items'])
    items_df['line_total'] = items_df['price'] * items_df['quantity'] * (1 - items_df['product_discount'] / 100)
    print(items_df.to_string(index=False))
    
    # Display financial summary
    print(f"\nSubtotal: {order['subtotal']}")
    print(f"Client Discount Amount: {order['client_discount_amount']}")
    print(f"Total: {order['total']}")
    

 