def extract_token(response_json):
    """
    Helper to extract authorization token from login response.
    Handles multiple possible response structures.
    """
    if not response_json:
        return None
    
    # Try nested 'value' object first (common pattern)
    value = response_json.get("value")
    if isinstance(value, dict):
        # Token could be access_token, token, or the full JWT string
        token = value.get("access_token") or value.get("token")
        if token:
            return token
    
    # Try top-level fields
    token = response_json.get("access_token") or response_json.get("token")
    if token:
        return token
    
    # Try data wrapper
    data = response_json.get("data")
    if isinstance(data, dict):
        token = data.get("access_token") or data.get("token")
        if token:
            return token
    
    return None

def extract_workspace_id(response_json):
    """
    Helper to extract workspace ID from login response.
    Falls back to org_id if workspace_id is not present.
    """
    if not response_json:
        return None
        
    value = response_json.get("value")
    if isinstance(value, dict):
        workspace_id = value.get("workspace_id")
        if workspace_id:
            return workspace_id
        # Fallback to org_id if workspace_id not found
        org_id = value.get("org_id")
        if org_id:
            return org_id
            
    return (
        response_json.get("workspace_id") or 
        response_json.get("org_id") or
        response_json.get("data", {}).get("workspace_id")
    )
