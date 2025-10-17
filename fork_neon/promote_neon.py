import sys
from dotenv import load_dotenv
from pydantic import BaseModel
from custom_neon import CustomNeonAPI

load_dotenv()

class ConnectionString(BaseModel):
    database: str
    user: str
    password: str | None
    host: str

def promote(role_name: str, project_id: str, endpoint_id: str, branch_id: str):
    af_neon = CustomNeonAPI()

    # remove role
    print(af_neon.delete_role(project_id, branch_id, role_name))

    # remove endpoint
    # print(af_neon.delete_endpoint(project_id, endpoint_id))

    # promote branch
    print(af_neon.promote_to_main(project_id, branch_id))

    # remove old main branch?
if __name__ == "__main__":
    args = sys.argv[1:]
    for idx, arg in enumerate(args):
        if idx % 2 == 0:
            if arg == "--create_branch" or arg == "-c":
                name = args[idx+1]
    
    # if not name:
    #     print("Error: Please provide a branch name with -c or --create_branch")
    #     sys.exit(1)
        
    name = "test1_branch"
    proj_id = "morning-sunset-48007322"
    endpoint_id = ""
    branch_id = "br-withered-queen-afwgdupt"

    connection_string = promote(
        role_name=name, 
        project_id=proj_id, 
        endpoint_id=endpoint_id, 
        branch_id=branch_id
    )
    print(connection_string)