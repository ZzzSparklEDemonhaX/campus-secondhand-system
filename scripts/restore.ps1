param(
  [Parameter(Mandatory = $true)]
  [string]$InputFile,
  [string]$DbName = $env:DB_NAME,
  [string]$DbUser = $env:DB_USER,
  [string]$DbPassword = $env:DB_PASSWORD,
  [string]$DbHost = $env:DB_HOST,
  [string]$DbPort = $env:DB_PORT
)

if (-not $DbName) { $DbName = "campus_secondhand" }
if (-not $DbUser) { $DbUser = "root" }
if (-not $DbHost) { $DbHost = "127.0.0.1" }
if (-not $DbPort) { $DbPort = "3306" }

if (-not (Test-Path -LiteralPath $InputFile)) {
  throw "Input file not found: $InputFile"
}

$mysqlArgs = @("-h", $DbHost, "-P", $DbPort, "-u", $DbUser, "--default-character-set=utf8mb4", $DbName)
if ($DbPassword) {
  $mysqlArgs = @("-h", $DbHost, "-P", $DbPort, "-u", $DbUser, "-p$DbPassword", "--default-character-set=utf8mb4", $DbName)
}

Get-Content -Encoding UTF8 -LiteralPath $InputFile | & mysql @mysqlArgs
Write-Host "Database $DbName restored from $InputFile"
