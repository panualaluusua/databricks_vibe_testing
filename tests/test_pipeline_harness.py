import os
import sys
import time
from pathlib import Path
from databricks.sdk import WorkspaceClient

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SQL_DIR = PROJECT_ROOT / "sql"

class PipelineTestHarness:
    def __init__(self):
        self.w = WorkspaceClient()
        self.warehouse_id = self._find_running_warehouse()
        
    def _find_running_warehouse(self):
        print("--- Connecting to SQL Warehouse ---")
        warehouses = self.w.warehouses.list()
        for wh in warehouses:
            if wh.state.value == "RUNNING":
                print(f"Connected to: {wh.name}")
                return wh.id
        raise Exception("No running SQL Warehouse found")

    def execute_sql(self, sql):
        #print(f"Executing: {sql[:50]}...")
        return self.w.statement_execution.execute_statement(
            warehouse_id=self.warehouse_id,
            statement=sql,
            wait_timeout="50s"
        )

    def setup_bronze(self):
        print("\n[SETUP] Creating temporary bronze table with mock data...")
        # 1. Create Layout
        self.execute_sql("DROP TABLE IF EXISTS bronze_nyctaxi_test")
        self.execute_sql("""
            CREATE TABLE bronze_nyctaxi_test (
                trip_distance DOUBLE,
                total_amount STRING,
                tpep_pickup_datetime STRING
            )
        """)
        
        # 2. Insert Mock Data
        # Record 1: Valid trip
        # Record 2: Invalid trip (distance 0) - Should be filtered out by Silver
        self.execute_sql("""
            INSERT INTO bronze_nyctaxi_test VALUES 
            (5.0, '25.50', '2024-01-01 10:00:00'),
            (0.0, '10.00', '2024-01-01 11:00:00')
        """)

    def test_silver_logic(self):
        print("\n[TEST] Testing Silver Logic (Filtering)...")
        
        # 1. Read Logic
        with open(SQL_DIR / "silver_logic.sql", "r") as f:
            logic = f.read()

        # 2. Run Logic
        try:
            resp = self.execute_sql(logic)
            
            # 3. Assertions
            # We expect ONLY 1 record (the valid one with distance 5.0)
            row_count = len(resp.result.data_array) if resp.result.data_array else 0
            
            print(f"      Rows returned: {row_count}")
            
            if row_count == 1:
                # Check contents if needed
                print("✅ PASS: Correctly filtered invalid records.")
                return True
            else:
                print(f"❌ FAIL: Expected 1 record, got {row_count}. (Did filtering work?)")
                return False
                
        except Exception as e:
            print(f"💥 ERROR: {e}")
            return False



    def test_gold_logic(self):
        print("\n[TEST] Testing Gold Logic (Aggregation)...")
        
        # 1. Read Upstream Logic (Silver)
        with open(SQL_DIR / "silver_logic.sql", "r") as f:
            silver_sql = f.read()

        # 2. Read Target Logic (Gold)
        with open(SQL_DIR / "gold_logic.sql", "r") as f:
            gold_sql = f.read()
            
        # 3. Combine into one stateless query using CTE
        # We wrap Silver logic in a CTE so Gold can query it "as if" it were a table
        combined_sql = f"""
            WITH silver_nyctaxi_test AS (
                {silver_sql}
            )
            {gold_sql}
        """
        
        # 4. Run Logic
        try:
            resp = self.execute_sql(combined_sql)
            
            # 5. Assertions
            if not resp.result:
                print(f"❌ FAIL: No result object returned. Status: {resp.status.state}")
                return False
                
            if not resp.result.data_array:
                print("❌ FAIL: No rows returned for Gold.")
                return False
                
            row = resp.result.data_array[0]
            # Row structure depends on select: [date, revenue, trips]
            
            # Handle string formatting from API
            actual_revenue = float(row[1])
            expected_revenue = 25.50
            
            print(f"      Result: {row}")
            
            if abs(actual_revenue - expected_revenue) < 0.01:
                print(f"✅ PASS: Revenue matches {expected_revenue}")
                return True
            else:
                print(f"❌ FAIL: Expected revenue {expected_revenue}, got {actual_revenue}")
                return False
                
        except Exception as e:
            print(f"💥 ERROR: {e}")
            return False

    def teardown(self):
        # self.execute_sql("DROP TABLE IF EXISTS bronze_nyctaxi_test")
        # self.execute_sql("DROP VIEW IF EXISTS silver_nyctaxi_test")
        pass

if __name__ == "__main__":
    harness = PipelineTestHarness()
    try:
        harness.setup_bronze()
        
        print("\n--- Running Silver Tests ---")
        if not harness.test_silver_logic():
            sys.exit(1)
            
        print("\n--- Running Gold Tests ---")
        if not harness.test_gold_logic():
            sys.exit(1)
            
    finally:
        harness.teardown()
