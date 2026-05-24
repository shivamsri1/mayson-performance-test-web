def get_ai_description_payload(collection_name):
    """Payload to generate AI description for a collection."""
    return {
        "collection_name": collection_name
    }

def get_create_collection_payload(collection_name, description, workspace_id):
    """Payload for creating a new collection."""
    return {
        "collection_name": collection_name,
        "collection_description": description,
        "collection_environment": "python",
        "collection_global_url": "https://cc1fbde45ead-in-south-01.mayson.dev",
        "workspace_id": workspace_id
    }

def get_update_collection_payload(collection_id, description):
    """Payload for updating an existing collection."""
    return {
        "collection_id": collection_id,
        "collection_description": description,
        "collection_database_status": "external"
    }

def get_assign_database_payload(collection_id):
    """Payload for assigning a database to a collection."""
    import os
    return {
        "collection_id": collection_id,
        "database_url": os.getenv("DB_URL", ""),
        "database_region": "",
        "database_backup": "",
        "database_name": os.getenv("DB_NAME", ""),
        "database_username": os.getenv("DB_USERNAME", ""),
        "database_password": os.getenv("DB_PASSWORD", ""),
        "database_port": os.getenv("DB_PORT", "5432"),
        "database_ssl": True,
        "database_type": "PostgreSQL",
        "auto_create": True
    }
