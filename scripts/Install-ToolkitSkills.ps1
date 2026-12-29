[CmdletBinding(SupportsShouldProcess=$true)]
param([string]$Destination)
$ErrorActionPreference = 'Stop'
if (-not $Destination) {
    $codexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
    $Destination = Join-Path $codexHome 'skills'
}
$source = Join-Path (Split-Path -Parent $PSScriptRoot) 'skills'
$names = @(
    'blender-production-toolkit',
    'cinematic-action-animation',
    'multiplayer-game-prototyping',
    'cinematic-script-and-storyboard',
    '2d-animation-production',
    'facial-animation-and-lip-sync',
    'motion-capture-and-retargeting',
    'vfx-and-compositing',
    'realistic-character-production',
    'sound-design-and-voiceover-editing',
    'blender-render-optimization',
    'game-xr-asset-optimization',
    'code-motion-design-direction',
    'reel-retention-and-growth'
)
foreach ($name in $names) {
    $inputPath = Join-Path $source $name
    $outputPath = Join-Path $Destination $name
    if (-not (Test-Path -LiteralPath (Join-Path $inputPath 'SKILL.md') -PathType Leaf)) { throw "Missing skill: $name" }
    if (Test-Path -LiteralPath $outputPath) {
        Write-Warning "Existing skill preserved: $name"
        continue
    }
    if ($PSCmdlet.ShouldProcess($outputPath, 'Install original toolkit skill')) {
        if (-not (Test-Path -LiteralPath $Destination -PathType Container)) {
            New-Item -Path $Destination -ItemType Directory -Force | Out-Null
        }
        Copy-Item -LiteralPath $inputPath -Destination $outputPath -Recurse
        if (-not (Test-Path -LiteralPath (Join-Path $outputPath 'SKILL.md') -PathType Leaf)) { throw "Copy verification failed: $name" }
        Write-Host "Installed: $name"
    }
}
