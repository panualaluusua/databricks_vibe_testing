import os
import time
from databricks.sdk import WorkspaceClient

# =============================================================================
# TDD DEMO: Revenue Calculation
# we want to verify that our revenue calculation logic works correctly.
# =============================================================================

class TDDRunner:
    def __init__(self):
        self.w = WorkspaceClient()
        self.warehouse_id = self._find_running_warehouse()
        
    def _find_running_warehouse(self):
        print("--- Finding Running SQL Warehouse ---")
        warehouses = self.w.warehouses.list()
        for wh in warehouses:
            if wh.state.value == "RUNNING":
                print(f"Found: {wh.name} ({wh.id})")
                return wh.id
        raise Exception("No running SQL Warehouse found")

    def run_check(self, name, sql_logic, expected_value):
        print(f"\n[TESTING] {name}...")
        print(f"Logic: {sql_logic}")
        
        try:
            resp = self.w.statement_execution.execute_statement(
                warehouse_id=self.warehouse_id,
                statement=f"SELECT {sql_logic} as result",
                wait_timeout="50s"
            )
            
            try:
                # Handle potential decimal/string differences
                actual_float = float(resp.result.data_array[0][0])
                expected_float = float(expected_value)
                
                # Format for display
                actual_fmt = f"{actual_float:.2f}"
                expected_fmt = f"{expected_float:.2f}"
                
                if actual_fmt == expected_fmt:
                    print(f"✅ PASS: Got {actual_fmt}")
                    return True
                else:
                    print(f"❌ FAIL: Expected {expected_fmt}, got {actual_fmt}")
                    return False
            except Exception as e:
                print(f"⚠️ PARSE ERROR: {e} (Raw: {resp.result.data_array})")
                return False
                
        except Exception as e:
            print(f"💥 ERROR: {e}")
            return False

if __name__ == "__main__":
    runner = TDDRunner()
    
    # SCENARIO: Calculate Tax (Rate should be 24%)
    # We are testing the LOGIC, not just a value.
    
    print("\n--- 🔴 ITERATION 1: The Failing Test (Red) ---")
    # Developer thinks tax is 10%
    logic_v1 = "100 * 0.10" 
    runner.run_check("Tax Calculation (v1)", logic_v1, "24.00")
    
    print("\n--- 🟢 ITERATION 2: The Passing Test (Green) ---")
    # Developer fixes the logic to 24%
    logic_v2 = "100 * 0.24"
    runner.run_check("Tax Calculation (v2)", logic_v2, "24.00")
