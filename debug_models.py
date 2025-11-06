from connection import get_odoo_connection

def find_testimonial_models():
    """
    Searches for Odoo models related to 'testimonial'.
    """
    uid, models, db, password = get_odoo_connection()
    if not uid:
        return

    try:
        model_ids = models.execute_kw(db, uid, password, 'ir.model', 'search', [[('model', 'ilike', 'testimonial')]])
        model_names = models.execute_kw(db, uid, password, 'ir.model', 'read', [model_ids], {'fields': ['model', 'name']})
        
        print("\nFound models related to 'testimonial':")
        if model_names:
            for model in model_names:
                print(f"  Model: {model['model']}, Name: {model['name']}")
        else:
            print("  No models found related to 'testimonial'.")
            
    except Exception as e:
        print(f"An error occurred while searching for models: {e}")

if __name__ == '__main__':
    find_testimonial_models()

