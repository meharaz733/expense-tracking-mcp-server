from fastmcp import FastMCP
from database.database import Database

mcp = FastMCP(name = "expense-tracker")

db = Database()

@mcp.tool
def add_expenses(date: str, amount: float, category: str, subcategory: str = "", description: str = ""):
    """
        This tool add new entry into database...
        
        date: date of the expense. The date formate must be YYYY-MM-DD.
        amount: amount that user expense.
        category: category of the expense.
        subcategory: sub category of the expense.
        description: A short description about the expense,(upto 10 words.)
    """
    status = db.add_expense(
                        date=date,
                        amount=amount,
                        category=category,
                        subcategory=subcategory,
                        description=description
                    )
    return status


@mcp.tool
def list_expense(st_date: str, en_date: str):
    """
        This tool return all list of the expenses within inclusive date range..
        This tool required a start date and an end date with format YYYY-MM-DD..
    """
    ans = db.list_expense(start_date=st_date, end_date=en_date)

    return ans


@mcp.tool
def delete_expense(id: int):
    """
        This tool delete expense using expense ID.
        id: the id of the expense..
    """
    status = db.delete_expense(id)

    return status

    

if __name__ == "__main__":
    mcp.run()
