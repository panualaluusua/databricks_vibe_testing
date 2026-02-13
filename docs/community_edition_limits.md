# Databricks Community Edition: The Limits of Automation

This report summarizes what can and cannot be automated via API/CLI in the Databricks Community Edition (CE).

## ✅ What Works (Control Plane Automation)
You **can** automate these "Vibe Coding" tasks:

1.  **Code Deployment**: `databricks bundle deploy` works perfectly. Your code, jobs, and metadata are uploaded to the workspace.
2.  **MLflow Tracking**: Creation of experiments and logging runs works via API.
    *   *Verified Experiment ID*: `2270070337644744`
3.  **Secrets Management**: You can list and manage secret scopes (though using them requires a running cluster).
4.  **Workspace File System**: You can create folders and upload files to `/Workspace/Shared/...`.
5.  **User Identity**: Authentication and identity verification (`current-user`) works fully.

## ❌ What is Blocked (Compute & Data Plane)
You **cannot** automate these tasks (they require UI interaction):

1.  **Cluster Creation**: The API cannot create clusters (`Standard_DS3_v2 not supported`).
    *   *Impact*: You cannot let CI/CD spin up environments. You must create a cluster manually in the UI.
2.  **Job Execution**: Because you cannot create "Job Clusters", standard jobs fail to launch unless you hardcode an *existing* cluster ID (from the UI).
3.  **Delta Live Tables (DLT)**: Completely unavailable. Pipeline creation fails.
4.  **Unity Catalog**: Not enabled. No `creates catalog` or `grant` commands.
5.  **DBFS Root Access**: Automated file uploads to `dbfs:/` are blocked (`Public DBFS root is disabled`). Use Workspace Files instead.

## 💡 The "Vibe Coding" Strategy for CE
Since automation hits a wall at "Compute", the workflow is:

1.  **Automate Code**: Use `databricks bundle deploy` to push code.
2.  **Manual Compute**: Keep one "All-Purpose" cluster running in your browser.
3.  **Run**: Attach your notebooks or manual test jobs to that single cluster.

**Verdict**: Perfect for learning code & API structure, but cannot simulate a full "Infrastructure-as-Code" production pipeline.

# Comparison: Training Environment (Vocareum)
Testing on `dbc-cd080b74-67ab...` (Databricks Academy/Lab):

1.  **Jobs**: ✅ Allowed (Must use `existing_cluster_id`).
    *   *Constraint*: Cannot create `new_cluster` (Policy blocked).
    *   *Constraint*: **Library Installation Blocked** ("Manage permissions required").
    *   *Workaround*: Must use **Notebook Tasks** (source files), not Python Wheels.
2.  **DLT**: ❓ Deployment Silent / Blocked.
    *   *Status*: Resource likely skipped or permission denied during sync.
3.  **Compute**: ⚠️ Pre-provisioned (Single "Lab User" cluster).

