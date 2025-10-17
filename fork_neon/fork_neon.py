import sys
from dotenv import load_dotenv
from pydantic import BaseModel
from .custom_neon import CustomNeonAPI

load_dotenv()

class ConnectionString(BaseModel):
    database: str
    user: str
    password: str | None
    host: str

def fork(name: str) -> ConnectionString | Exception:
    af_neon = CustomNeonAPI()
    project = af_neon.get_project()
    
    # Create Branch
    branch = af_neon.launch_branch(project.id, name)
    print(f"Branch Created with id: {branch.id}")
    
    # Wait for branch to be ready
    if not af_neon.wait_for_branch_ready(project.id, branch.id):
        print("Timeout waiting for branch to be ready")
        raise Exception("Branch not ready")
    
    # Get database
    database = af_neon.get_database(project.id, branch.id)
    
    # Create Endpoint FIRST (required for role operations)
    endpoint = af_neon.create_endpoint(project.id, branch.id, name)
    print(f"Endpoint created with id: {endpoint.id}")
    
    # Wait for endpoint to be active
    if not af_neon.wait_for_endpoint_active(project.id, endpoint.id):
        print("Timeout waiting for endpoint to be active")
        raise Exception("Endpoint not active")
    
    # NOW we can get and reset the owner role password
    roles_response = af_neon.neon.roles(project.id, branch.id)
    owner_role = None
    for role in roles_response.roles:  # type: ignore
        if role.protected or "_owner" in role.name:
            owner_role = role
            break
        
    if not owner_role:
        owner_role = roles_response.roles[0]  # type: ignore
    
    # Reset owner password (endpoint must exist first!)
    print(f"Resetting password for owner role: {owner_role.name}")
    owner_reset_response = af_neon.neon.role_password_reset(
        project.id, 
        branch.id, 
        owner_role.name
    )
    owner_role = owner_reset_response.role  # type: ignore
    print(f"✓ Owner password reset")
    
    # Create the owner connection string
    owner_connection_string = f"postgresql://{owner_role.name}:{owner_role.password}@{endpoint.host}/{database.name}"
    
    # Create new Role
    role = af_neon.create_role(project.id, branch.id, name)
    print(f"Role created with name: {role.name}")
    
    # Grant permissions
    af_neon.grant_schema_permissions(owner_connection_string, role.name)
    
    return ConnectionString(
        database=database.name,
        user=role.name,
        password=role.password,
        host=endpoint.host,
    )

if __name__ == "__main__":
    args = sys.argv[1:]
    name = ''
    for idx, arg in enumerate(args):
        if idx % 2 == 0:
            if arg == "--create_branch" or arg == "-c":
                name = args[idx+1]
    
    if not name:
        print("Error: Please provide a branch name with -c or --create_branch")
        sys.exit(1)
        
    connection_string = fork(name)
    print(connection_string)