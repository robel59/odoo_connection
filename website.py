from connection import get_odoo_connection

def get_website_pages():
    """
    Fetches and prints a list of website pages from Odoo.
    """
    uid, models, db, password = get_odoo_connection()
    if not uid:
        return

    try:
        pages = models.execute_kw(db, uid, password, 'website.page', 'search_read', [[]], {'fields': ['name', 'url']})
        print("\nWebsite Pages:")
        for page in pages:
            print(f"  Name: {page['name']}, URL: {page['url']}")
    except Exception as e:
        print(f"An error occurred while fetching website pages: {e}")

if __name__ == '__main__':
    get_website_pages()
