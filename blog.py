from connection import get_odoo_connection

def get_blog_posts():
    """
    Fetches and prints a list of blog posts from Odoo.
    """
    uid, models, db, password = get_odoo_connection()
    if not uid:
        return

    try:
        # The model for blog posts is typically 'blog.post'
        blog_posts = models.execute_kw(db, uid, password, 'blog.post', 'search_read', [[]], {'fields': ['name', 'author_id', 'website_url', 'create_date']})
        
        print("\nBlog Posts:")
        if blog_posts:
            for post in blog_posts:
                author_name = post['author_id'][1] if post['author_id'] else 'N/A'
                print(f"  Title: {post['name']}, Author: {author_name}, URL: {post['website_url']}, Created: {post['create_date']}")
        else:
            print("  No blog posts found.")
            
    except Exception as e:
        print(f"An error occurred while fetching blog posts: {e}")

if __name__ == '__main__':
    get_blog_posts()
