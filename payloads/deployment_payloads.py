def get_create_deployment_payload(collection_id):
    """Payload to initiate asynchronous deployment."""
    return {
        "collection_id": collection_id,
        "deployment_id": ""
    }
