#requires -Version 5.1
[CmdletBinding(SupportsShouldProcess = $true, DefaultParameterSetName = 'Selected')]
param(
    [Parameter(ParameterSetName = 'Selected', Mandatory = $true)][ValidateNotNullOrEmpty()][string[]]$Name,
    [Parameter(ParameterSetName = 'All', Mandatory = $true)][switch]$All,
    [string]$Destination = (Join-Path ([Environment]::GetFolderPath('UserProfile')) '.claude\skills')
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$validation = & (Join-Path $root 'Validate-Skills.ps1') -LibraryRoot $root
if ($validation.Result -ne 'PASS') { throw 'Library validation failed.' }
$manifest = Get-Content -LiteralPath (Join-Path $root 'SKILLS-MANIFEST.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$index = @{}
foreach ($s in $manifest.skills) { $index[$s.name] = $s }
$selected = @(if ($All) { $manifest.skills.name } else { $Name | Select-Object -Unique })
foreach ($n in $selected) {
    if (-not $index.ContainsKey($n) -or $index[$n].name -cne $n) { throw "Unknown skill or noncanonical spelling: $n" }
}
$destinationPath = [IO.Path]::GetFullPath($Destination)
$sourcePath = [IO.Path]::GetFullPath((Join-Path $root 'skills'))
if ($destinationPath.TrimEnd('\','/') -ieq $sourcePath.TrimEnd('\','/') -or $destinationPath.StartsWith($sourcePath.TrimEnd('\','/') + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Destination must be outside the library source skills folder.' }
# Reject links on every existing ancestor rather than traversing one implicitly.
$cursor = $destinationPath
while ($cursor) {
    if (Test-Path -LiteralPath $cursor) {
        $item = Get-Item -LiteralPath $cursor -Force
        if (-not $item.PSIsContainer -or ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) { throw "Destination ancestor is not a regular directory: $cursor" }
    }
    $parent = [IO.Directory]::GetParent($cursor)
    $cursor = if ($null -eq $parent) { $null } else { $parent.FullName }
}
# Preflight the entire selection before any copy. Existing skills are never replaced.
foreach ($n in $selected) {
    if (Test-Path -LiteralPath (Join-Path $destinationPath $n)) { throw "Destination already exists; nothing replaced: $n" }
}
$installed = 0
foreach ($n in $selected) {
    $target = Join-Path $destinationPath $n
    if ($PSCmdlet.ShouldProcess($target, 'Install new skill folder')) {
        [void][IO.Directory]::CreateDirectory($destinationPath)
        # CreateDirectory is not exclusive, so test again and use New-Item without Force.
        if (Test-Path -LiteralPath $target) { throw "Destination appeared during installation: $n" }
        [void](New-Item -Path $target -ItemType Directory -ErrorAction Stop)
        $source = Join-Path (Join-Path $root 'skills') "$n\SKILL.md"
        $targetFile = Join-Path $target 'SKILL.md'
        [IO.File]::Copy($source,$targetFile,$false)
        $hash = (Get-FileHash -LiteralPath $targetFile -Algorithm SHA256).Hash.ToLowerInvariant()
        if ($hash -cne $index[$n].sha256) { throw "Copy verification failed: $n. Partial output preserved at $target" }
        $installed++
    }
}
[pscustomobject]@{ Installed = $installed; Selected = $selected.Count; Destination = $destinationPath; ExistingFilesReplaced = 0 }
