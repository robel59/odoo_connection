from connection import get_odoo_connection

def get_appointments():
    """
    Fetches and prints a list of appointments from Odoo.
    """
    uid, models, db, password = get_odoo_connection()
    if not uid:
        return

    try:
        # The model for appointments is typically 'calendar.event'
        appointments = models.execute_kw(db, uid, password, 'calendar.event', 'search_read', [[]], {'fields': ['name', 'start', 'stop', 'allday', 'description']})
        
        print("\nAppointments:")
        if appointments:
            for appt in appointments:
                print(f"  Name: {appt['name']}, Start: {appt['start']}, End: {appt['stop']}, All Day: {appt['allday']}")
        else:
            print("  No appointments found.")
            
    except Exception as e:
        print(f"An error occurred while fetching appointments: {e}")

if __name__ == '__main__':
    get_appointments()
