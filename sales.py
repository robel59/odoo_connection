from connection import get_odoo_connection

def get_sales_orders():
    """
    Fetches and prints a list of sales orders from Odoo.
    """
    uid, models, db, password = get_odoo_connection()
    if not uid:
        return

    try:
        # The model for sales orders is typically 'sale.order'
        sales_orders = models.execute_kw(db, uid, password, 'sale.order', 'search_read', [[]], {'fields': ['name', 'partner_id', 'amount_total', 'state', 'date_order']})
        
        print("\nSales Orders:")
        if sales_orders:
            for order in sales_orders:
                partner_name = order['partner_id'][1] if order['partner_id'] else 'N/A'
                print(f"  Order: {order['name']}, Customer: {partner_name}, Total: {order['amount_total']}, State: {order['state']}, Date: {order['date_order']}")
        else:
            print("  No sales orders found.")
            
    except Exception as e:
        print(f"An error occurred while fetching sales orders: {e}")

if __name__ == '__main__':
    get_sales_orders()
