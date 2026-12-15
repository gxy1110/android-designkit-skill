<#
.SYNOPSIS
Installs the android-designkit skill into the current user's DSH skills directory.

.EXAMPLE
.\scripts\install.ps1

.EXAMPLE
.\scripts\install.ps1 -WithTemplate
#>
[CmdletBinding()]
param(
    [string]$SkillDir = (Join-Path $HOME '.dsh/skills/android-designkit'),
    [string]$TemplateDir = (Join-Path $HOME 'designkit'),
    [switch]$WithTemplate,
    [switch]$SkipTemplate
)

$ErrorActionPreference = 'Stop'

$source = Split-Path -Parent $PSScriptRoot
if (-not (Test-Path (Join-Path $source 'SKILL.md'))) {
    throw "SKILL.md not found under $source"
}

New-Item -ItemType Directory -Force -Path $SkillDir | Out-Null
Copy-Item (Join-Path $source 'SKILL.md') $SkillDir -Force
Copy-Item (Join-Path $source 'README.md') $SkillDir -Force
Copy-Item (Join-Path $source 'LICENSE') $SkillDir -Force
Copy-Item (Join-Path $source 'compatibility.json') $SkillDir -Force
foreach ($directory in @('references', 'assets', 'examples', 'evals')) {
    $destination = Join-Path $SkillDir $directory
    New-Item -ItemType Directory -Force -Path $destination | Out-Null
    Copy-Item (Join-Path $source "$directory/*") $destination -Recurse -Force
}
$toolsDir = Join-Path $SkillDir 'scripts'
New-Item -ItemType Directory -Force -Path $toolsDir | Out-Null
Copy-Item (Join-Path $PSScriptRoot '*.py') $toolsDir -Force
Copy-Item (Join-Path $PSScriptRoot 'install.*') $toolsDir -Force

Write-Host "Installed skill -> $SkillDir"

if ($WithTemplate -and -not $SkipTemplate) {
    if (Test-Path (Join-Path $TemplateDir '.git')) {
        Write-Host "Template already exists -> $TemplateDir"
        git -C $TemplateDir pull --ff-only
    } elseif (Test-Path $TemplateDir) {
        Write-Warning "Template path exists but is not a git repository: $TemplateDir"
    } else {
        git clone https://github.com/gxy1110/designkit.git $TemplateDir
    }
    Write-Host "Template -> $TemplateDir"
}

Write-Host ''
Write-Host 'Next steps:'
Write-Host '  set DESIGNKIT_HOME to the template path if it is not ./designkit or ~/designkit'
Write-Host '  verify with: cd <template>; .\gradlew.bat :app:assembleDebug'
