class Endpoints:
    # 1. Login API
    LOGIN = "/sigma/api/v1/login/"
    
    # 2. User Details API (optional - to get user info)
    USER_DETAILS = "/sigma/api/v1/user/details"
    
    # 3. Workspace List API (to get workspace_id)
    WORKSPACE_LIST = "/sigma/api/v1/workspace/list"
    
    # 4. List Collections API (get all collections for a workspace)
    LIST_COLLECTIONS = "/sigma/api/v1/collections/workspace/{workspace_id}"
    
    # 5. Create Collection API
    CREATE_COLLECTION = "/sigma/api/v1/collections/create"
    
    # 6. Update Collection API
    UPDATE_COLLECTION = "/sigma/api/v1/collections/update"
    
    # 7. Database Assign API
    ASSIGN_DATABASE = "/sigma/api/v1/collections/database/assign"
    
    # 7b. AI Description API
    AI_DESCRIPTION = "/sigma/api/v1/collections/ai-description"
    
    # 8. CRUD API Create
    CREATE_CRUD_API = "/sigma/api/v1/apis/crud_apis/create"
    
    # 9. Deployment Create
    CREATE_DEPLOYMENT = "/sigma/api/v1/deployment/create-async"
    
    # 10. Deployment Status
    DEPLOYMENT_STATUS = "/sigma/api/v1/deployment/{deployment_id}/status"
