param(
  [string]$DbName = $env:DB_NAME,
  [string]$DbUser = $env:DB_USER,
  [string]$DbPassword = $env:DB_PASSWORD,
  [string]$DbHost = $env:DB_HOST,
  [string]$DbPort = $env:DB_PORT,
  [string]$OutputDir = "backups"
)

if (-not $DbName) { $DbName = "campus_secondhand" }
if (-not $DbUser) { $DbUser = "root" }
if (-not $DbHost) { $DbHost = "127.0.0.1" }
if (-not $DbPort) { $DbPort = "3306" }

New-Item -ItemType Directory -Force $OutputDir | Out-Null
$timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
$output = Join-Path $OutputDir "$DbName-$timestamp.sql"

$mysqlArgs = @("-h", $DbHost, "-P", $DbPort, "-u", $DbUser, "--default-character-set=utf8mb4", "--single-transaction", "--routines", "--triggers", $DbName)
if ($DbPassword) {
  $mysqlArgs = @("-h", $DbHost, "-P", $DbPort, "-u", $DbUser, "-p$DbPassword", "--default-character-set=utf8mb4", "--single-transaction", "--routines", "--triggers", $DbName)
}

& mysqldump @mysqlArgs | Set-Content -Encoding UTF8 $output
Write-Host "Backup written to $output"
