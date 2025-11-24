import sqlite3
import os
from typing import List
from typing import Union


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
                        date DATE NOT NULL,
                        amount DECIMAL(18,2) NOT NULL,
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
            return {
                "status": "success"
            }

        except Exception as e:

            print(f"ERROR: {e}")
            return {
                "status": "failed",
                "message": "Databse connection Error."
            }
        

    def list_expense(self,
                     start_date: str,
                     end_date: str,
                     category: Union[List[str], None],
                     subcategory: Union[List[str], None]
                 ):
        """
        Return the list of all the expenses or a specific category's expenses within a range...
        """
        try:
            with sqlite3.connect(self.dbPath) as c:
                
                cursor = c.cursor()

                query = """
                        SELECT * FROM expenses WHERE date BETWEEN ? AND ?
                    """
                parameter = [start_date, end_date]

                if category:
                    lenth = len(category)
                    substr = "?,"*lenth
                    query = query + f" AND category IN ({substr[:-1]})"
                    parameter.extend(category)

                if subcategory:
                    lenth = len(subcategory)
                    substr = "?,"*lenth
                    query = query + f" AND subcategory IN ({substr[:-1]})"
                    parameter.extend(subcategory)

                query += " ORDER BY id ASC"

                cursor.execute(
                    query,
                    parameter
                )

                rows = cursor.fetchall()
                columns = [col[0] for col in cursor.description]

                data = [dict(zip(columns, row)) for row in rows]
                
                return {
                    "status":"ok",
                    "data":data
                }
            
        except Exception as e:
            print(f"ERROR: {e}")

            return {
                "status":"failed",
                "message":"Databse Connection Error"
            }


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
            return {
                "status":"ok",
                "message": "Database Connection Error."
            }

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
            return {
                "status":"success",
                "message": "Item Deleted successfully."
            }
            
        except Exception as e:
            print(f"ERROR: {e}")

            return {
                "status":"failed",
                "message": "Database Connection Error."
            }
