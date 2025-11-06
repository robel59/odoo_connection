
import xmlrpc.client

# Odoo instance details from your odoo_login_test.py
url = "http://213.136.92.239:8069/"
db = "zufan"
username = "admin"
password = "admin"

def get_odoo_connection():
    """
    Establishes a connection to the Odoo instance and returns the uid and models object.
    """
    try:
        common = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/common")
        uid = common.authenticate(db, username, password, {})
        if uid:
            print(f"Successfully logged in! User ID (UID): {uid}")
            models = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/object")
            return uid, models, db, password
        else:
            print("Authentication failed.")
            return None, None, None, None
    except xmlrpc.client.Fault as err:
        print(f"Authentication failed: {err.faultString}")
        return None, None, None, None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None, None, None, None

if __name__ == '__main__':
    uid, models, db, password = get_odoo_connection()
    if uid:
        print("Connection successful.")
