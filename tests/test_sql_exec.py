import os
from databricks.sdk import WorkspaceClient

w = WorkspaceClient()

print("--- Finding Running SQL Warehouse ---")
warehouses = w.warehouses.list()
target_wh_id = None
for wh in warehouses:
    print(f"Warehouse: {wh.name} (ID: {wh.id}) - State: {wh.state.value}")
    if wh.state.value == "RUNNING":
        target_wh_id = wh.id
        break

if target_wh_id:
    print(f"\n--- Executing SQL on Warehouse {target_wh_id} ---")
    print("Running: SELECT 'Hello from Cloud SQL!', current_timestamp()")
    try:
        # Execute statement and wait for result
        resp = w.statement_execution.execute_statement(
            warehouse_id=target_wh_id,
            statement="SELECT 'Hello from Cloud SQL!' as message, current_timestamp() as time",
            wait_timeout="50s" # Wait for it to finish
        )
        
        print(f"Execution State: {resp.status.state.value}")
        
        # Determine format and print result
        if resp.result:
            print("\n--- Result Data ---")
            # The SDK might return rows in different formats depending on configuration
            # Default is usually JSON string array or similar
            if resp.result.data_array:
                for row in resp.result.data_array:
                    print(row)
            else:
                print("No data array returned (might be empty result).")
        else:
            print("No result object returned.")
            
    except Exception as e:
        print(f"Error executing SQL: {e}")
else:
    print("No RUNNING SQL Warehouse found.")
