param(
    [ValidateSet("claude-user", "claude-project", "codex-user", "codex-project", "generic")]
    [string]$Target = "codex-user",
    [string]$Path,
    [string]$Project = ".",
    [switch]$Force,
    [switch]$DryRun
)

$Arguments = @("$PSScriptRoot/scripts/install.py", "--target", $Target, "--project", $Project)
if ($Path) { $Arguments += @("--path", $Path) }
if ($Force) { $Arguments += "--force" }
if ($DryRun) { $Arguments += "--dry-run" }

python @Arguments
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
