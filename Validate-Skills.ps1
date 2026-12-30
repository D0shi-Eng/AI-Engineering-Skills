#requires -Version 5.1
[CmdletBinding()]
param([string]$LibraryRoot = $PSScriptRoot)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$timer = [Diagnostics.Stopwatch]::StartNew()
$root = (Resolve-Path -LiteralPath $LibraryRoot).ProviderPath
$manifestPath = Join-Path $root 'SKILLS-MANIFEST.json'
$manifest = Get-Content -LiteralPath $manifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
if ($manifest.schemaVersion -ne 1 -or $manifest.expectedCount -lt 300) { throw 'Unsupported manifest or wrong expected count.' }
$expected = [int]$manifest.expectedCount
$skills = @($manifest.skills)
if ($skills.Count -ne $expected) { throw "Manifest must contain exactly $expected skills." }
$seen = @{}
$numbers = @{}
$skillsRoot = Join-Path $root 'skills'
$folders = @(Get-ChildItem -LiteralPath $skillsRoot -Directory -Force)
if ($folders.Count -ne $expected) { throw "Expected exactly $expected immediate skill directories." }
foreach ($s in $skills) {
    if ($timer.Elapsed.TotalSeconds -gt 60 -or [Diagnostics.Process]::GetCurrentProcess().WorkingSet64 -gt 536870912) { throw 'BLOCKED_RESOURCE_LIMIT: validation time or memory cap.' }
    $name = [string]$s.name
    if ($name -cnotmatch '^[a-z0-9]+(-[a-z0-9]+)*$' -or $name.Length -gt 64) { throw "Invalid name: $name" }
    if ($seen.ContainsKey($name) -or $numbers.ContainsKey([string]$s.number)) { throw 'Duplicate name or source number.' }
    $seen[$name] = $true
    $numbers[[string]$s.number] = $true
    if ($s.number -lt 1 -or $s.number -gt $expected) { throw 'Out-of-range source number.' }
    if ($s.path -cne "skills/$name/SKILL.md") { throw "Unsafe or unexpected path for $name" }
    $folder = Join-Path $skillsRoot $name
    $fi = Get-Item -LiteralPath $folder -Force
    if (($fi.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) { throw 'Reparse points are not permitted.' }
    $file = Join-Path $folder 'SKILL.md'
    $info = Get-Item -LiteralPath $file -Force
    if (($info.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0 -or $info.Length -gt 65536) { throw "Invalid file: $name" }
    $raw = [IO.File]::ReadAllText($file, [Text.UTF8Encoding]::new($false, $true))
    # This library intentionally uses a strict YAML subset: a plain name and
    # JSON-quoted description. This is not a general-purpose YAML parser.
    $match = [regex]::Match($raw, '\A---\r?\nname: ([a-z0-9-]+)\r?\ndescription: ("[^\r\n]*")\r?\n---\r?\n')
    if (-not $match.Success -or $match.Groups[1].Value -cne $name) { throw "Invalid generated frontmatter: $name" }
    $description = $match.Groups[2].Value | ConvertFrom-Json
    if ($description -isnot [string] -or $description.Length -lt 1 -or $description.Length -gt 1024 -or $description -cne $s.description) { throw "Invalid description: $name" }
    $body = $raw.Substring($match.Length)
    foreach ($heading in @('## Workflow','## Verification','## Pitfalls','## Ground rules','## Output')) {
        if (-not $body.Contains($heading)) { throw "Missing section $heading in $name" }
    }
    $count = [regex]::Matches($body,'\S+').Count
    if ($count -lt 140 -or $count -ne $s.bodyWords) { throw "Unexpected content size: $name" }
    if ($body -match '(?im)^\s*(TODO|TBD|FIXME|PLACEHOLDER)\b') { throw "Unfinished scaffold: $name" }
    $actualHash = (Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actualHash -cne $s.sha256) { throw "SHA256 mismatch: $name" }
    if ($info.Length -ne $s.bytes) { throw "Byte-size mismatch: $name" }
}
foreach ($folder in $folders) { if (-not $seen.ContainsKey($folder.Name)) { throw "Unexpected folder: $($folder.Name)" } }
$files = @(Get-ChildItem -LiteralPath $skillsRoot -Recurse -File -Force)
if ($files.Count -ne $expected) { throw 'Unexpected supporting files inside skills.' }
[pscustomobject]@{
    Result = 'PASS'; Skills = $skills.Count; Frontmatter = 'Generated YAML subset checked'
    Integrity = 'SHA256 verified'; BehavioralEvaluation = 'NOT_RUN'
    ElapsedSeconds = [math]::Round($timer.Elapsed.TotalSeconds, 3)
}
