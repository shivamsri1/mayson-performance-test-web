def get_create_crud_payload(collection_id, workspace_id):
    """Payload to create CRUD APIs for a collection."""
    return {
        "table_options": [
            {
                "table_name": "users",
                "create": True,
                "update": True,
                "read_one": True,
                "read_all": True,
                "delete": True
            }
        ],
        "collection_id": collection_id,
        "workspace_id": workspace_id
    }
