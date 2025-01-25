from flask import request, jsonify
from .. import app

# Import the infrastructure dependencies
# from ...infrastructure.dependencies import *

# Import the application layer's use cases
from ...application.chat.use_cases import *


@app.route("/project/create", methods=["POST"])
def project_create():
    """Create the project, it will be added to persistence, and then return the project identifier back as the response."""
    try:
        # Store the payload data
        data = request.get_json()

        # Parse the data
        project_name = data["project_name"]
        project_description = data["project_description"]
        project_directory_path = data["project_directory_path"]

        # Call the create project use case, which will handle domain and persistance
        identifier = create_project(
            project_repository,
            project_name,
            project_description,
            project_directory_path,
        )

        if identifier:
            response = {"status": "success", "project_id": identifier}
            return jsonify(response), 201
        else:
            return (
                jsonify({"status": "error", "message": "Failed to create project"}),
                500,
            )
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500