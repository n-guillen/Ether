"""
execute_sql.py

This module defines the ExecuteSQLTool.
"""

# Imports
import pyodbc  
from ...entities.tools.tool import BaseTool, Parameter
from ...entities.tools.tool_result import ToolResult

class ExecuteSQLTool(BaseTool):
    def __init__(self):
        super().__init__(
            "execute_sql",
            "Executes SQL SELECT queries and returns the results along with column headers. Modification queries are not allowed.",
            [
                Parameter("query", "string", "The SQL SELECT query to execute.", True)
            ],
        )

    def execute(self, **kwargs) -> ToolResult:
        """
        Executes a SQL SELECT query while ensuring no modifications can be made.

        Args:
            query (str): The SQL SELECT query to execute.
        """
        query = kwargs.get("query", "").strip().lower()
        restricted_keywords = ["delete", "update", "drop", "insert", "alter"]

        if any(keyword in query for keyword in restricted_keywords) or not query.startswith("select"):
            return ToolResult(self.name, kwargs, False, "Execution failed: Only SELECT queries are allowed.")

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

            return ToolResult(self.name, kwargs, True, f"Query executed successfully. Columns: {columns}, Results: {results}")
        except Exception as e:
            return ToolResult(self.name, kwargs, False, f"An error occurred: {str(e)}")
