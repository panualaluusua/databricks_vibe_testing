$envPath = "..\..\.env.local"
if (Test-Path $envPath) {
    Get-Content $envPath | ForEach-Object {
        if ($_ -match "^\s*([^#=]+?)\s*=\s*(.*?)\s*$") {
            [Environment]::SetEnvironmentVariable($matches[1], $matches[2], "Process")
            Write-Host "Set env var: $($matches[1])"
        }
    }
} else {
    Write-Host ".env.local not found at $envPath"
}

Write-Host "Running databricks bundle validate..."
databricks bundle validate 2>&1 | Set-Content validation_output.txt
Get-Content validation_output.txt
