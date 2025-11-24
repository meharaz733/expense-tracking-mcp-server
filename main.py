from fastmcp import FastMCP
from database.database import Database
from Resource.categories import categories
from schema.data_model import ListExpenseParams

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
def list_expense(data: ListExpenseParams):
    """
        This tool return all of the list of the expenses within inclusive date range..It also filter by categories and subcategories if you want.
        

        Required parameters are start_date and end_date with format YYYY-MM-DD..
        Non-required parameters are category and subcategory.
        category: list of category(e.g: [category1, category2]).
        subcategory: list of subcategory(e.g: [subcategory1, subcategory2]).

        data can be:
        {
            "start_date":"2002-01-02",
            "end_date":"2010-01-02"
        },
        {
            "start_date":"2002-01-02",
            "end_date":"2010-01-02",
            "category":["food", "transport"]
        },
        {
            "start_date":"2002-01-02",
            "end_date":"2010-01-02",
            "subcategory":["icecrime", "other"]
        }
        or
        {
            "start_date":"2002-01-02",
            "end_date":"2010-01-02",
            "category":["food", "transport"],
            "subcategory":["icecrime", "other"]
        }
    """
    ans = db.list_expense(
                          start_date=data.start_date,
                          end_date=data.end_date,
                          category=data.category,
                          subcategory=data.subcategory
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
    #comment one of them based on your need
    mcp.run(transport="http", host="0.0.0.0", port=8000)#for remote
    # mcp.run() #for local
