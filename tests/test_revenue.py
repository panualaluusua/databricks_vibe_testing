import os
import sys
from pathlib import Path
from databricks.sdk import WorkspaceClient

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SQL_DIR = PROJECT_ROOT / "sql"

# =============================================================================
# REAL TDD RUNNER
# Reads local source file -> Executes in Cloud -> Verifies Result
# =============================================================================

EXPECTED_TAX = 24.00

def run_test():
    w = WorkspaceClient()
    
    # 1. Read Local Logic
    with open(SQL_DIR / "revenue_logic.sql", "r") as f:
        sql_logic = f.read()
    
    print(f"\n[TEST] Verifying logic from 'revenue_logic.sql'...")
    print(f"      Source: {sql_logic.strip()}")
    
    # 2. Find Warehouse
    warehouses = w.warehouses.list()
    target_wh = next((wh for wh in warehouses if wh.state.value == "RUNNING"), None)
    if not target_wh:
        print("💥 ERROR: No running SQL Warehouse found.")
        return
        
    # 3. Execute in Cloud
    print(f"      Executing on: {target_wh.name}...")
    try:
        resp = w.statement_execution.execute_statement(
            warehouse_id=target_wh.id,
            statement=sql_logic,
            wait_timeout="50s"
        )
        
        # 4. Assert
        actual_val = float(resp.result.data_array[0][0])
        
        if actual_val == EXPECTED_TAX:
            print(f"✅ PASS: Got {actual_val:.2f} (Matches expected {EXPECTED_TAX:.2f})")
            return True
        else:
            print(f"❌ FAIL: Got {actual_val:.2f} (Expected {EXPECTED_TAX:.2f})")
            return False
            
    except Exception as e:
        print(f"💥 ERROR: {e}")
        return False

if __name__ == "__main__":
    success = run_test()
    if not success:
        sys.exit(1)
