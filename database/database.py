import sqlite3
import os


DB_PATH = os.path.join(os.path.dirname(__file__), "expenses.db")


class Database:
    def __init__(self):
        self.dbPath = DB_PATH
        self.__init_db__()

    def __init_db__(self):
        """Create a table if it doesn't exist"""
        
        with sqlite3.connect(self.dbPath) as c:
            cursor = c.cursor()
            cursor.execute(
                """
                    CREATE TABLE IF NOT EXISTS expenses (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        date TEXT NOT NULL,
                        amount REAL NOT NULL,
                        category TEXT NOT NULL,
                        subcategory TEXT DEFAULT '',
                        description TEXT DEFAULT ''
                    )
                """
            )

    def add_expense(
                    self,
                    date: str,
                    amount: float,
                    category: str,
                    subcategory: str,
                    description: str
                ):
        """
            Add expense data into the database..
        """
        try:
            with sqlite3.connect(self.dbPath) as c:
                cursor = c.cursor()
                cursor.execute(
                    """
                       INSERT INTO expenses(date, amount, category, subcategory, description) VALUES (?, ?, ?, ?, ?) 
                    """,
                    (date, amount, category, subcategory, description)
                )
            return {"status": "ok"}

        except Exception as e:

            print(f"ERROR: {e}")
            return {"status": "failed"}
        

    def list_expense(self,
                     start_date: str,
                     end_date: str
                 ):
        """
        Return the list of all the expenses or a specific category's expenses within a range...
        """
        try:
            with sqlite3.connect(self.dbPath) as c:
                cursor = c.cursor()
                cursor.execute(
                    """
                        SELECT * FROM expenses WHERE date BETWEEN ? AND ?
                    """,
                    (start_date, end_date)
                )
                return cursor.fetchall()
            
        except Exception as e:
            print(f"ERROR: {e}")

            return None


    def edit_expense(
                     self,
                     id: int,
                     date: str=None,
                     amount: float=None,
                     category: str=None,
                     subcategory: str=None,
                     description: str=None
                 ):
        """
            This method edit existing expense...
        """
        try:
            with sqlite3.connect(self.dbPath) as c:
                pass
            
        except Exception as e:
            print(f"ERROR: {e}")
            return {"status":"ok"}

    def delete_expense(self, id: int):
        """
            This method delete existing expense based on id..
        """
        try:
            with sqlite3.connect(self.dbPath) as c:
                cursor = c.cursor()
                cursor.execute(
                    """DELETE FROM expenses WHERE id = ?
                        
                    """,
                    (id, )
                )
            return {"status":"ok"}
            
        except Exception as e:
            print(f"ERROR: {e}")

            return {"status":"failed"}
