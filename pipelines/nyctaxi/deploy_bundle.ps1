$envPath = "..\..\.env.local"
if (Test-Path $envPath) {
    Get-Content $envPath | ForEach-Object {
        if ($_ -match "^\s*([^#=]+?)\s*=\s*(.*?)\s*$") {
            [Environment]::SetEnvironmentVariable($matches[1], $matches[2], "Process")
            Write-Host "Set env var: $($matches[1])"
        }
    }
}

Write-Host "Running databricks bundle deploy..."
# We use --target default (which is dev usually)
databricks bundle deploy
