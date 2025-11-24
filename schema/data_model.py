from pydantic import BaseModel, Field
from typing import List, Optional, Annotated

class ListExpenseParams(BaseModel):
    start_date: Annotated[str, Field(description="Start date in YYYY-MM-DD format")]
    end_date: Annotated[str, Field(description="End date in YYYY-MM-DD format")]
    category: Annotated[Optional[List[str]], Field(None, description="Filter by categories")]
    subcategory: Annotated[Optional[List[str]], Field(None, description="Filter by subcategories")]

