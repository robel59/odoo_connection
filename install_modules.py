
from connection import get_odoo_connection

def install_odoo_modules(module_names):
    """
    Installs the specified Odoo modules.
    """
    uid, models, db, password = get_odoo_connection()
    if not uid:
        return

    try:
        for module_name in module_names:
            print(f"Attempting to install module: {module_name}")
            # Search for the module by name
            module_ids = models.execute_kw(db, uid, password, 'ir.module.module', 'search', [[('name', '=', module_name)]])
            
            if not module_ids:
                print(f"Module '{module_name}' not found.")
                continue
            
            # Read the module's state
            module_info = models.execute_kw(db, uid, password, 'ir.module.module', 'read', [module_ids[0]], {'fields': ['state']})
            
            if module_info and module_info[0]['state'] == 'installed':
                print(f"Module '{module_name}' is already installed.")
                continue

            # Install the module
            models.execute_kw(db, uid, password, 'ir.module.module', 'button_immediate_install', [module_ids])
            print(f"Module '{module_name}' installed successfully.")

    except Exception as e:
        print(f"An error occurred while installing modules: {e}")

if __name__ == '__main__':
    modules_to_install = [
        'website',
        'website_blog',
        'calendar', # For appointments
        'website_sale',
        'stock'
    ]
    install_odoo_modules(modules_to_install)
