import httpx
import os
import psycopg2
import time

from neon_api import NeonAPI
from neon_api.schema import Branch1, Database, ProjectListItem, Endpoint, EndpointState, Role

class CustomNeonAPI():
    def __init__(self):
        self.api_key = os.getenv("NEON_API_KEY", "")
        self.neon = NeonAPI(api_key=self.api_key)
        self.BASE_URL = "https://console.neon.tech/api/v2"

    def wait_for_branch_ready(self, proj_id: str, branch_id: str, timeout: int = 60) -> bool:
        """Wait for branch to be ready"""
        start_time = time.time()
        while time.time() - start_time < timeout:
            branch_response = self.neon.branch(proj_id, branch_id)
            branch = branch_response.branch #type: ignore
            if branch.current_state == "ready":
                print(f"Branch {branch_id} is ready")
                return True
            print(f"Waiting for branch... current state: {branch.current_state}")
            time.sleep(2)
        return False

    def wait_for_endpoint_active(self, proj_id: str, endpoint_id: str, timeout: int = 60) -> bool:
        """Wait for endpoint to be active"""
        start_time = time.time()
        while time.time() - start_time < timeout:
            endpoint_response = self.neon.endpoint(proj_id, endpoint_id)
            endpoint = endpoint_response.endpoint #type: ignore
            if endpoint.current_state == EndpointState.active:
                print(f"Endpoint {endpoint_id} is active")
                return True
            print(f"Waiting for endpoint... current state: {endpoint.current_state}")
            time.sleep(2)
        return False

    def launch_branch(self, proj_id: str, name: str) -> Branch1:
        args = {
            "branch": {
                "name": f"{name}_branch"
            },
        }
        results_response = self.neon.branch_create(proj_id, **args)
        return results_response.branch #type: ignore

    def get_project(self) -> ProjectListItem:
        project_response = self.neon.projects()
        return project_response.projects[0] #type: ignore

    def get_database(self, proj_id: str, branch_id: str) -> Database:
        databases_response = self.neon.databases(proj_id, branch_id)
        return databases_response.databases[0] #type: ignore

    def create_endpoint(self, proj_id: str, branch_id: str, name: str) -> Endpoint:
        args = {
            "endpoint": {
                "type": "read_write",
                "branch_id": branch_id,
                "name": f"{name}_endpoint"
            }
        }
        endpoint_response = self.neon.endpoint_create(proj_id, **args)
        return endpoint_response.endpoint #type: ignore

    def create_role(self, proj_id: str, branch_id: str, role_name: str) -> Role:
        role_response = self.neon.role_create(proj_id, branch_id, role_name)
        return role_response.role #type: ignore

    def schema_diff(self, proj_id: str, branch_id: str, base_branch_id: str, db_name: str):
        url = f"{self.BASE_URL}/projects/{proj_id}/branches/{branch_id}/compare_schema"
        headers = {
            "Accept": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }
        params = {
            "base_branch_id": base_branch_id,
            "db_name": db_name
        }
        with httpx.Client() as client:
            res = client.get(
                url=url,
                headers=headers,
                params=params
            )
        
        if 200<= res.status_code <= 299:
            return res.json()

    def grant_schema_permissions(self, connection_string: str, role_name: str):
        """Grant CREATE permissions using an existing owner connection"""
        try:
            conn = psycopg2.connect(connection_string)
            conn.autocommit = True
            cursor = conn.cursor()
            
            cursor.execute(f"GRANT CREATE ON SCHEMA public TO {role_name};")
            cursor.execute(f"GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO {role_name};")
            cursor.execute(f"GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO {role_name};")
            
            print(f"✓ Granted permissions to {role_name}")
            cursor.close()
            conn.close()
            return True
            
        except Exception as e:
            print(f"✗ Error: {e}")
            return False

    def delete_role(self, proj_id: str, branch_id: str, role_name: str):
        return self.neon.role_delete(proj_id, branch_id, role_name)
    
    def delete_endpoint(self, proj_id: str, endpoint_id: str):
        return self.neon.endpoint_delete(proj_id, endpoint_id)

    def delete_branch(self, proj_id: str, branch_id: str):
        return self.neon.branch_delete(proj_id, branch_id)
    
    def promote_to_main(self, proj_id: str, branch_id: str):
        return self.neon.branch_set_as_primary(proj_id, branch_id)