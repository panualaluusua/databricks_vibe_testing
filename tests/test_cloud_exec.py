import os
from databricks.sdk import WorkspaceClient

w = WorkspaceClient()

print("--- Connection Details ---")
try:
    print(f"Host: {w.config.host}")
    me = w.current_user.me()
    print(f"User: {me.user_name} (ID: {me.id})")
except Exception as e:
    print(f"Error getting current user: {e}")

print("\n--- Listing All Compute Clusters ---")
try:
    clusters = w.clusters.list()
    count = 0
    for c in clusters:
        print(f"Cluster: {c.cluster_name} (ID: {c.cluster_id}) - State: {c.state.value}")
        count += 1
    if count == 0:
        print("No compute clusters found.")
except Exception as e:
    print(f"Error listing clusters: {e}")

print("\n--- Listing SQL Warehouses ---")
try:
    warehouses = w.warehouses.list()
    count = 0
    for wh in warehouses:
        print(f"Warehouse: {wh.name} (ID: {wh.id}) - State: {wh.state.value}")
        count += 1
    if count == 0:
        print("No warehouses found.")
except Exception as e:
    print(f"Error listing warehouses: {e}")
