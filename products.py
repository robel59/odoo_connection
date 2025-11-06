from connection import get_odoo_connection

def get_products():
    """
    Fetches and prints a list of products from Odoo.
    """
    uid, models, db, password = get_odoo_connection()
    if not uid:
        return

    try:
        # The model for products is typically 'product.template'
        products = models.execute_kw(db, uid, password, 'product.template', 'search_read', [[]], {'fields': ['name', 'list_price', 'description_sale', 'qty_available']})
        
        print("\nProducts:")
        if products:
            for product in products:
                print(f"  Name: {product['name']}, Price: {product['list_price']}, Available: {product['qty_available']}")
                if product['description_sale']:
                    print(f"    Description: {product['description_sale'][:50]}...") # Print first 50 chars of description
        else:
            print("  No products found.")
            
    except Exception as e:
        print(f"An error occurred while fetching products: {e}")

if __name__ == '__main__':
    get_products()
