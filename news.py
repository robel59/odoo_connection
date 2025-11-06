from connection import get_odoo_connection

def get_news_posts():
    """
    Fetches and prints a list of news posts (assumed to be blog posts) from Odoo.
    """
    uid, models, db, password = get_odoo_connection()
    if not uid:
        return

    try:
        # Assuming news posts are a type of blog post. 
        # In a real scenario, you might filter by category or tag if available.
        news_posts = models.execute_kw(db, uid, password, 'blog.post', 'search_read', [[]], {'fields': ['name', 'author_id', 'website_url', 'create_date']})
        
        print("\nNews Posts:")
        if news_posts:
            for post in news_posts:
                author_name = post['author_id'][1] if post['author_id'] else 'N/A'
                print(f"  Title: {post['name']}, Author: {author_name}, URL: {post['website_url']}, Created: {post['create_date']}")
        else:
            print("  No news posts found.")
            
    except Exception as e:
        print(f"An error occurred while fetching news posts: {e}")

if __name__ == '__main__':
    get_news_posts()
