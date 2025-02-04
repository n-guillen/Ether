"""
execute_sql.py

This module defines the ExecuteSQLTool.
"""

# Imports
from .base_tool import Parameter, ToolResult, ToolType, BaseTool
import pyodbc

class ExecuteSQLTool(BaseTool):
    name = "execute_sql"
    description = "Executes SQL SELECT queries and returns the results along with column headers. Modification queries are not allowed."
    parameters = [
        Parameter("query", "string", "The SQL SELECT query to execute.", True)
    ]
    type = ToolType.base

    @classmethod
    def execute(cls, query: str) -> ToolResult:
        """
        Executes a SQL SELECT query while ensuring no modifications can be made.

        Args:
            query (str): The SQL SELECT query to execute.
        """
        # Extract kwargs for the tool result input
        kwargs = locals().copy()
        kwargs.pop("cls")

        restricted_keywords = ["delete", "update", "drop", "insert", "alter"]

        query = query.lower() # Make the entire statment lowercase
        if any(keyword in query for keyword in restricted_keywords) or not query.startswith("select"):
            return ToolResult(cls.name, kwargs, False, "Execution failed: Only SELECT queries are allowed.")

        try:
            # Fill in actual connection details here
            SERVER = "SISDB01-22"  # Replace with your actual server
            DATABASE = "CAMS_Enterprise"  # Replace with your actual database
            USERNAME = "Datareader"  # Replace with your actual username
            PASSWORD = "KamenRider3301"  # Replace with your actual password

            # Connection string
            conn_str = (
                f"DRIVER={{SQL Server}};"
                f"SERVER={SERVER};"
                f"DATABASE={DATABASE};"
                f"UID={USERNAME};"
                f"PWD={PASSWORD};"
            )

            connection = pyodbc.connect(conn_str)
            cursor = connection.cursor()

            cursor.execute(query)
            results = cursor.fetchall()
            columns = [column[0] for column in cursor.description]  # Get column names

            cursor.close()
            connection.close()

            return ToolResult(cls.name, kwargs, True, f"Query executed successfully. Columns: {columns}, Results: {results}")
        except Exception as e:
            return ToolResult(cls.name, kwargs, False, f"An error occurred: {str(e)}")
