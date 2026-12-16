from dashboard import start_dashboard
from database import initialize_database

if __name__ == "__main__":
    initialize_database()
    start_dashboard()