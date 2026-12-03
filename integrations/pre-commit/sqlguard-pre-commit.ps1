<#
.SYNOPSIS
  SQLGuard pre-commit gate (PowerShell 5.1+ / PowerShell 7+).

.DESCRIPTION
  Scans only the STAGED .py/.java/.js/.ts files and blocks the commit when
  SQLGuard reports findings. It scans the staged (index) version of each file,
  so the check covers exactly what will be committed.

  Usage
    By hand / from a hook:  pwsh -NoProfile -File integrations/pre-commit/sqlguard-pre-commit.ps1 [files...]
    As .git/hooks/pre-commit (git for Windows runs hooks with sh), use this two-line hook:
        #!/bin/sh
        exec pwsh -NoProfile -File integrations/pre-commit/sqlguard-pre-commit.ps1 "$@"

  Environment (same as the bash version)
    SQLGUARD_PYTHON, SQLGUARD_SRC, SQLGUARD_THRESHOLD, SQLGUARD_MIN_SEVERITY,
    SQLGUARD_FAIL_OPEN=1, SQLGUARD_SKIP=1

  Exit codes: 0 = commit allowed, 1 = blocked (findings or scanner error).
#>
param(
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]] $Files
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version 2.0

function Write-Gate([string] $Message) { [Console]::Error.WriteLine("SQLGuard: $Message") }
function Write-Line([string] $Message) { [Console]::Error.WriteLine($Message) }

function ConvertTo-ArgString([string[]] $ArgList) {
    # Quote per the MSVC runtime rules so paths with spaces/quotes survive.
    $parts = foreach ($a in $ArgList) {
        if ($a -ne '' -and $a -notmatch '[\s"]') { $a; continue }
        $s = '"'
        $bs = 0
        foreach ($ch in $a.ToCharArray()) {
            if ($ch -eq '\') { $bs++; continue }
            if ($ch -eq '"') { $s += ('\' * ($bs * 2 + 1)) + '"'; $bs = 0; continue }
            $s += ('\' * $bs) + $ch; $bs = 0
        }
        $s += ('\' * ($bs * 2)) + '"'
        $s
    }
    return ($parts -join ' ')
}

function Invoke-Native([string] $Exe, [string[]] $ArgList, [string] $StdIn = $null) {
    $psi = New-Object System.Diagnostics.ProcessStartInfo
    $psi.FileName = $Exe
    $psi.Arguments = ConvertTo-ArgString $ArgList
    $psi.UseShellExecute = $false
    $psi.CreateNoWindow = $true
    $psi.RedirectStandardOutput = $true
    $psi.RedirectStandardError = $true
    $psi.RedirectStandardInput = ($null -ne $StdIn)
    $psi.StandardOutputEncoding = [System.Text.UTF8Encoding]::new($false)
    $psi.StandardErrorEncoding = [System.Text.UTF8Encoding]::new($false)
    $psi.WorkingDirectory = (Get-Location).Path
    $p = [System.Diagnostics.Process]::Start($psi)
    $errTask = $p.StandardError.ReadToEndAsync()
    $outTask = $p.StandardOutput.ReadToEndAsync()
    if ($null -ne $StdIn) {
        $bytes = [System.Text.UTF8Encoding]::new($false).GetBytes($StdIn)
        $p.StandardInput.BaseStream.Write($bytes, 0, $bytes.Length)
        $p.StandardInput.Close()
    }
    $p.WaitForExit()
    return [pscustomobject]@{ ExitCode = $p.ExitCode; StdOut = $outTask.Result; StdErr = $errTask.Result }
}

function Test-Python([string] $Exe) {
    try {
        $r = Invoke-Native $Exe @('-c', 'import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)')
        return ($r.ExitCode -eq 0)
    } catch { return $false }
}

function Find-Python([string] $Root) {
    if ($env:SQLGUARD_PYTHON) { return $env:SQLGUARD_PYTHON }
    foreach ($rel in @('.venv\Scripts\python.exe', '.venv/bin/python', 'venv\Scripts\python.exe', 'venv/bin/python')) {
        $c = Join-Path $Root $rel
        if (Test-Path -LiteralPath $c -PathType Leaf) { return $c }
    }
    foreach ($name in @('python', 'python3', 'py')) {
        $cmd = Get-Command $name -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
        if ($cmd -and (Test-Python $cmd.Source)) { return $cmd.Source }
    }
    return $null
}

function Exit-Gate([int] $Code) { exit $Code }

$failOpen = ($env:SQLGUARD_FAIL_OPEN -eq '1')

if ($env:SQLGUARD_SKIP -eq '1') { Write-Gate 'skipped (SQLGUARD_SKIP=1).'; Exit-Gate 0 }

$gitCmd = Get-Command git -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $gitCmd) { Write-Gate 'git not found on PATH.'; Exit-Gate 1 }
$git = $gitCmd.Source

$top = Invoke-Native $git @('rev-parse', '--show-toplevel')
if ($top.ExitCode -ne 0) { Write-Gate 'not inside a git repository.'; Exit-Gate 1 }
$repoRoot = [System.IO.Path]::GetFullPath($top.StdOut.Trim())
Set-Location -LiteralPath $repoRoot

# ---- collect candidate files --------------------------------------------------
if ($Files -and $Files.Count -gt 0) {
    $candidates = @($Files)
} else {
    $diff = Invoke-Native $git @('-c', 'core.quotepath=off', 'diff', '--cached', '--name-only', '--diff-filter=ACMR', '-z')
    if ($diff.ExitCode -ne 0) { Write-Gate "git diff failed: $($diff.StdErr.Trim())"; Exit-Gate 1 }
    $candidates = @($diff.StdOut.Split([char]0) | Where-Object { $_ -ne '' })
}
$selected = @($candidates | Where-Object { $_ -match '\.(py|java|js|ts)$' })
if ($selected.Count -eq 0) { Write-Gate 'no staged .py/.java/.js/.ts files; nothing to scan.'; Exit-Gate 0 }

$python = Find-Python $repoRoot
if (-not $python) {
    Write-Gate 'no usable Python found. Set SQLGUARD_PYTHON.'
    if ($failOpen) { Exit-Gate 0 } else { Exit-Gate 1 }
}

$src = $env:SQLGUARD_SRC
if (-not $src -and (Test-Path -LiteralPath (Join-Path $repoRoot 'src/sqlguard') -PathType Container)) {
    $src = Join-Path $repoRoot 'src'
}
if ($src) {
    $sep = [System.IO.Path]::PathSeparator
    if ($env:PYTHONPATH) { $env:PYTHONPATH = "$src$sep$($env:PYTHONPATH)" } else { $env:PYTHONPATH = $src }
}
$env:PYTHONIOENCODING = 'utf-8'
$env:PYTHONUTF8 = '1'

# ---- export the staged versions into a temp tree --------------------------------
$work = Join-Path ([System.IO.Path]::GetTempPath()) ('sqlguard-' + [guid]::NewGuid().ToString('N'))
$stage = Join-Path $work 'staged'
New-Item -ItemType Directory -Path $stage -Force | Out-Null

function Invoke-Gate {
  try {
    $prefix = ($stage -replace '\\', '/') + '/'
    $stdin = ($selected -join [char]0) + [char]0
    [void](Invoke-Native $git @('checkout-index', "--prefix=$prefix", '-z', '--stdin') $stdin)
    foreach ($f in $selected) {
        $dest = Join-Path $stage $f
        if (-not (Test-Path -LiteralPath $dest -PathType Leaf) -and (Test-Path -LiteralPath $f -PathType Leaf)) {
            # Not in the index (e.g. pre-commit run --files on an untracked file): use the working copy.
            New-Item -ItemType Directory -Path (Split-Path -Parent $dest) -Force | Out-Null
            Copy-Item -LiteralPath $f -Destination $dest
        }
    }

    Write-Gate "scanning $($selected.Count) staged file(s) with $python ..."
    $scan = Invoke-Native $python @('-m', 'sqlguard', 'scan', $stage, '--format', 'json')

    if ($scan.ExitCode -ne 0 -and $scan.ExitCode -ne 1) {
        Write-Gate "scanner error (exit $($scan.ExitCode)). Last lines of stderr:"
        ($scan.StdErr -split "`r?`n" | Select-Object -Last 15) | ForEach-Object { Write-Line $_ }
        if ($failOpen) { Write-Gate 'SQLGUARD_FAIL_OPEN=1, allowing commit.'; return 0 }
        Write-Gate 'commit blocked. Fix the scanner setup, or set SQLGUARD_FAIL_OPEN=1 / use --no-verify.'
        return 1
    }

    # Note: python exits 1 for "No module named sqlguard" too, so exit 1 without a JSON report is an error.
    $text = $scan.StdOut.TrimStart([char]0xFEFF).Trim()
    $report = $null
    try { $report = $text | ConvertFrom-Json } catch { $report = $null }
    if ($null -eq $report) {
        $s = $text.IndexOf('{'); $e = $text.LastIndexOf('}')
        if ($s -ge 0 -and $e -gt $s) {
            try { $report = $text.Substring($s, $e - $s + 1) | ConvertFrom-Json } catch { $report = $null }
        }
    }
    if ($null -eq $report -or $report -isnot [System.Management.Automation.PSCustomObject] -or
        $null -eq $report.PSObject.Properties['findings']) {
        Write-Gate "could not read the scanner output (exit $($scan.ExitCode)); stderr follows."
        ($scan.StdErr -split "`r?`n" | Select-Object -Last 15) | ForEach-Object { Write-Line $_ }
        if ($failOpen) { Write-Gate 'SQLGUARD_FAIL_OPEN=1, allowing commit.'; return 0 }
        Write-Gate 'commit blocked. Fix the scanner setup, or set SQLGUARD_FAIL_OPEN=1 / use --no-verify.'
        return 1
    }

    $rank = @{ info = 0; low = 1; medium = 2; high = 3; critical = 4 }
    $minSev = if ($env:SQLGUARD_MIN_SEVERITY) { $env:SQLGUARD_MIN_SEVERITY.ToLower() } else { 'low' }
    $minRank = if ($rank.ContainsKey($minSev)) { $rank[$minSev] } else { 1 }
    $threshold = 0.0
    if ($env:SQLGUARD_THRESHOLD) { $threshold = [double]::Parse($env:SQLGUARD_THRESHOLD, [Globalization.CultureInfo]::InvariantCulture) }

    function Get-Prop($obj, [string] $name) {
        $p = $obj.PSObject.Properties[$name]
        if ($p) { return $p.Value } else { return $null }
    }
    function Format-Score($v) {
        if ($v -is [double] -or $v -is [int] -or $v -is [long] -or $v -is [decimal]) {
            return ([double]$v).ToString('0.00', [Globalization.CultureInfo]::InvariantCulture)
        }
        return 'n/a'
    }

    $stageFull = [System.IO.Path]::GetFullPath($stage).TrimEnd('\', '/') + [System.IO.Path]::DirectorySeparatorChar
    $blocking = New-Object System.Collections.Generic.List[object]
    $findings = Get-Prop $report 'findings'
    foreach ($f in @($findings)) {
        if ($null -eq $f) { continue }
        $sev = [string](Get-Prop $f 'severity')
        $sevKey = $sev.ToLower()
        $r = if ($rank.ContainsKey($sevKey)) { $rank[$sevKey] } else { 2 }
        if ($r -lt $minRank) { continue }
        $h = Get-Prop $f 'hybrid_score'
        if ($null -ne $h -and ($h -is [double] -or $h -is [int] -or $h -is [decimal]) -and [double]$h -lt $threshold) { continue }
        $file = [string](Get-Prop $f 'file')
        try { $full = [System.IO.Path]::GetFullPath($file) } catch { $full = $file }
        $rel = $full
        if ($full.StartsWith($stageFull, [System.StringComparison]::OrdinalIgnoreCase)) { $rel = $full.Substring($stageFull.Length) }
        $line = Get-Prop $f 'line'
        $blocking.Add([pscustomobject]@{ Rel = ($rel -replace '\\', '/'); Line = [int]$line; F = $f })
    }

    if ($blocking.Count -eq 0) {
        Write-Gate 'no blocking findings in staged files.'
        return 0
    }

    Write-Line ''
    Write-Gate "$($blocking.Count) possible SQL injection(s) in staged files:"
    $fixable = New-Object System.Collections.Generic.SortedSet[string]
    foreach ($b in ($blocking | Sort-Object Rel, Line)) {
        $f = $b.F
        $col = 1
        $c = Get-Prop $f 'col'
        if ($null -ne $c) { $col = [int]$c + 1 }
        Write-Line ("  {0}:{1}:{2}  [{3}] {4}  {5}" -f $b.Rel, $b.Line, $col, ([string](Get-Prop $f 'severity')).ToUpper(), (Get-Prop $f 'rule_id'), (Get-Prop $f 'message'))
        Write-Line ("      hybrid={0} static={1} ml={2} decision={3}" -f (Format-Score (Get-Prop $f 'hybrid_score')), (Format-Score (Get-Prop $f 'static_score')), (Format-Score (Get-Prop $f 'ml_score')), (Get-Prop $f 'decision'))
        $fix = Get-Prop $f 'fix'
        if ($null -ne $fix) {
            Write-Line ("      fix available: {0}" -f (Get-Prop $fix 'explanation'))
            [void]$fixable.Add($b.Rel)
        }
    }
    Write-Line ''
    foreach ($p in $fixable) {
        $q = if ($p -match ' ') { '"' + $p + '"' } else { $p }
        Write-Line "  auto-fix: python -m sqlguard fix $q --write   (then re-stage the file)"
    }
    Write-Line 'Commit blocked. Fix the findings, or bypass with: git commit --no-verify'
    return 1
  } finally {
    Remove-Item -LiteralPath $work -Recurse -Force -ErrorAction SilentlyContinue
  }
}

Exit-Gate ([int](Invoke-Gate | Select-Object -Last 1))
