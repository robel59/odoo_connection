from connection import get_odoo_connection

def get_inventory():
    """
    Fetches and prints inventory information from Odoo.
    """
    uid, models, db, password = get_odoo_connection()
    if not uid:
        return

    try:
        # The model for inventory is typically 'stock.quant'
        inventory_quants = models.execute_kw(db, uid, password, 'stock.quant', 'search_read', [[]], {'fields': ['product_id', 'location_id', 'quantity']})
        
        print("\nInventory:")
        if inventory_quants:
            for quant in inventory_quants:
                product_name = quant['product_id'][1] if quant['product_id'] else 'N/A'
                location_name = quant['location_id'][1] if quant['location_id'] else 'N/A'
                print(f"  Product: {product_name}, Location: {location_name}, Quantity: {quant['quantity']}")
        else:
            print("  No inventory records found.")
            
    except Exception as e:
        print(f"An error occurred while fetching inventory: {e}")

if __name__ == '__main__':
    get_inventory()
