from fastmcp import FastMCP
from database.database import Database
from Resource.categories import categories
from typing import List

mcp = FastMCP(name = "expense-tracker")

db = Database()

@mcp.tool
def add_expenses(date: str, amount: float, category: str, subcategory: str = "", description: str = ""):
    """
        This tool add new expense into database...
        
        date: date of the expense. The date formate must be YYYY-MM-DD.
        amount: amount that user expense.
        category: category of the expense.
        subcategory: sub category of the expense.
        description: A short description about the expense,(upto 10 words.)

        NOTE: Category and subcategory store as resources.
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
def list_expense(start_date: str, end_date: str, category: List[str]=None, subcategory: List[str]=None):
    """
        This tool return all of the list of the expenses within inclusive date range..It also filter by categories and subcategories if you want.

        This tool required a start date and an end date with format YYYY-MM-DD..
        category: list of category(e.g: [category1, category2]), not required.
        subcategory: list of subcategory(e.g: [subcategory1, subcategory2]), not required.
    """
    ans = db.list_expense(
                          start_date=start_date,
                          end_date=end_date,
                          category=category,
                          subcategory=subcategory
                      )

    return ans


@mcp.tool
def delete_expense(id: int):
    """
        This tool delete expense using expense ID.
        id: the id of the expense..
    """
    status = db.delete_expense(id)

    return status

@mcp.resource("expense://categories", description="Total list of the categories and subcategories.", mime_type="application/json")
def category_list():
    return categories()
    
if __name__ == "__main__":
    #comment on of them based on your need
    mcp.run(transport="http", host="0.0.0.0", port=8000)#for remote
    # mcp.run() #for local
