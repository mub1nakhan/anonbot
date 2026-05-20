import sqlite3
import logging



class Database:
    def get_connection(self):
        return sqlite3.connect('anonbot.db', check_same_thread=False)
    
    
    def __init__(self):
        self.conn = self.get_connection()
        self.curr = self.conn.cursor()
    
    def create_users_table(self):
        SQL = """
        
        CREATE TABLE IF NOT EXISTS users(
            
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            users_id CHAR(100) NOT NULL UNIQUE,
            username CHAR(255),
            full_name CHAR(90),
            date_joined DATETIME
        )
        
        
        """
        self.curr.execute(SQL)
        self.conn.commit()
        logging.info('users table yaratildi')
        return
    
    
    def register_user(self, user_id, username=None, full_name=None):
        from datetime import datetime
        
        now = datetime.now().strftime('%d-%m %H:%M')
        
        SQL = """
        INSERT INTO users(users_id, username, full_name, date_joined) VALUES (?, ?, ?, ?)
        
        """
        
        self.curr.execute(SQL, (user_id, username, full_name, now))
        self.conn.commit()
        logging.info(f"yangi user: {user_id}")
        return      
        