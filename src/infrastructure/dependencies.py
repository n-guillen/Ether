"""
module: dependencies.py

description: This module creates a tool repository and dynamically discovers
all tool subclasses (of BaseTool) in domain/services/tools.
"""

# Imports the concrete repository implementation from your infrastructure:
from .respositories import ToolRepositoryImpl

# Create the tool repository
tool_repository = ToolRepositoryImpl()

# --- Reflection imports (no function defs, just inline) ---
import pkgutil
import importlib
import inspect

# Import the base class so we can check for subclasses
from ..domain.entities.tools.tool import BaseTool

# The dotted path to your 'tools' package
# Adjust this as necessary if your package structure differs
package_name = "src.domain.services.tools"

# Dynamically import each module in the tools package
package = importlib.import_module(package_name)
for _, module_name, _ in pkgutil.iter_modules(package.__path__):
    full_module_name = f"{package_name}.{module_name}"
    module = importlib.import_module(full_module_name)

    # Inspect the module to find any classes that subclass BaseTool
    for _, obj in inspect.getmembers(module, inspect.isclass):
        if issubclass(obj, BaseTool) and obj is not BaseTool:
            # Instantiate the discovered tool and add it to the repository
            tool_repository.add_tool(obj())
