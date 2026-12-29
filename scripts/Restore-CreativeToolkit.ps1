[CmdletBinding(SupportsShouldProcess=$true)]
param(
    [ValidateSet('Skills','Blender','HyperFrames','Whisper','PublicAddons')]
    [string[]]$Components = @('Skills'),
    [string]$DestinationRoot = (Join-Path $HOME 'CreativeToolkit-Recovered'),
    [string]$SkillDestination,
    [switch]$Apply
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$repo = [IO.Path]::GetFullPath((Split-Path -Parent $PSScriptRoot))
$root = [IO.Path]::GetFullPath($DestinationRoot)
if (-not $SkillDestination) {
    $codexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
    $SkillDestination = Join-Path $codexHome 'skills'
}
$SkillDestination = [IO.Path]::GetFullPath($SkillDestination)
function Assert-OutsideRepo([string]$Path) {
    $full = [IO.Path]::GetFullPath($Path)
    if ($full -eq $repo -or $full.StartsWith($repo.TrimEnd([IO.Path]::DirectorySeparatorChar) + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) {
        throw 'Recovery destinations must be outside the public repository.'
    }
}
Assert-OutsideRepo $root
Assert-OutsideRepo $SkillDestination
$lock = Get-Content -LiteralPath (Join-Path $repo 'manifest/recovery-lock.json') -Raw | ConvertFrom-Json
if ($lock.schema_version -ne 1) { throw 'Unsupported recovery lock schema.' }

function Confirm-File([string]$Path, [string]$Hash, [long]$Bytes = -1) {
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) { return $false }
    if ($Bytes -ge 0 -and (Get-Item -LiteralPath $Path).Length -ne $Bytes) { return $false }
    return ((Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash -eq $Hash)
}
# npm text lock digests are canonical UTF-8/LF so a Windows autocrlf checkout is valid.
function Confirm-TextLock([string]$Path, [string]$Hash) {
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) { return $false }
    $text = [IO.File]::ReadAllText($Path,[Text.Encoding]::UTF8).Replace("`r`n","`n")
    $hasher = [Security.Cryptography.SHA256]::Create()
    try {
        $actual = [BitConverter]::ToString($hasher.ComputeHash([Text.Encoding]::UTF8.GetBytes($text))).Replace('-','')
        return ($actual -eq $Hash)
    } finally { $hasher.Dispose() }
}
function Get-VerifiedArtifact($Item) {
    if ($Item.filename -ne [IO.Path]::GetFileName($Item.filename) -or $Item.sha256 -notmatch '^[a-f0-9]{64}$') {
        throw 'Unsafe or invalid artifact lock entry.'
    }
    $uri = [uri]$Item.url
    if ($uri.Scheme -ne 'https' -or $uri.Host -notin @('download.blender.org','github.com','huggingface.co','extensions.blender.org')) {
        throw 'Unapproved artifact URL in recovery lock.'
    }
    $cache = Join-Path $root 'downloads'
    $file = Join-Path $cache $Item.filename
    if (Test-Path -LiteralPath $file) {
        if (-not (Confirm-File $file $Item.sha256 $Item.bytes)) { throw "Existing download differs from lock; preserve it and choose a new recovery folder: $file" }
        Write-Host "Verified existing: $($Item.filename)"
        return $file
    }
    New-Item -ItemType Directory -Force -Path $cache | Out-Null
    $partial = "$file.partial-$([guid]::NewGuid().ToString('N'))"
    Write-Host "Downloading official package: $($Item.filename)"
    Invoke-WebRequest -UseBasicParsing -Uri $Item.url -OutFile $partial
    if (-not (Confirm-File $partial $Item.sha256 $Item.bytes)) { throw "Download integrity failed; not installed. Partial retained: $partial" }
    Move-Item -LiteralPath $partial -Destination $file
    return $file
}
function Get-Artifact([string]$Id) {
    $items = @($lock.automatic_artifacts | Where-Object id -eq $Id)
    if ($items.Count -ne 1) { throw "Missing or duplicate artifact: $Id" }
    return $items[0]
}
function Assert-SafeZip([string]$File, [string]$Target) {
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    $prefix = [IO.Path]::GetFullPath($Target).TrimEnd([IO.Path]::DirectorySeparatorChar) + [IO.Path]::DirectorySeparatorChar
    $zip = [IO.Compression.ZipFile]::OpenRead($File)
    try {
        foreach ($entry in $zip.Entries) {
            $name = $entry.FullName
            if ([IO.Path]::IsPathRooted($name) -or $name.Contains(':') -or $name.Contains('\') -or ($name -split '/' -contains '..') -or (($entry.ExternalAttributes -shr 16) -band 0xF000) -eq 0xA000) {
                throw "Unsafe ZIP member in $File"
            }
            $resolved = [IO.Path]::GetFullPath((Join-Path $Target $name))
            if ($resolved -ne $prefix.TrimEnd([IO.Path]::DirectorySeparatorChar) -and -not $resolved.StartsWith($prefix,[StringComparison]::OrdinalIgnoreCase)) {
                throw "ZIP member escapes recovery destination."
            }
        }
    } finally { $zip.Dispose() }
}
function Write-NewText([string]$Path,[string]$Text) {
    if (-not (Test-Path -LiteralPath $Path)) {
        [IO.File]::WriteAllText($Path,$Text,[Text.UTF8Encoding]::new($false))
    } else { Write-Host "Preserved existing file: $Path" }
}
function Install-PortableZip([string]$Archive, [string]$Target, [string]$ExeRelative, [string]$Hash) {
    $marker = Join-Path $Target '.verified-package.sha256'
    $exe = Join-Path $Target $ExeRelative
    if (Test-Path -LiteralPath $Target) {
        if ((Test-Path -LiteralPath $exe -PathType Leaf) -and (Test-Path -LiteralPath $marker -PathType Leaf) -and ((Get-Content -LiteralPath $marker -Raw).Trim() -eq $Hash)) {
            Write-Host "Preserved existing verified runtime: $Target"
            return
        }
        throw "Existing runtime is not a verified recovery install; choose another destination rather than overwrite it: $Target"
    }
    Assert-SafeZip $Archive $Target
    New-Item -ItemType Directory -Path $Target | Out-Null
    Expand-Archive -LiteralPath $Archive -DestinationPath $Target
    if (-not (Test-Path -LiteralPath $exe -PathType Leaf)) { throw "Expected executable missing after extraction: $exe" }
    Write-NewText $marker $Hash
}

Write-Host 'Recovery plan (Windows x64; separate project and private backups still required)'
Write-Host "Destination: $root"
Write-Host "Skill destination: $SkillDestination"
foreach ($component in $Components) {
    Write-Host ("  {0}" -f $component)
    if ($component -eq 'Skills') { Write-Host '    Copy only the 14 original skill folders; preserve existing copies.' }
    if ($component -eq 'HyperFrames') { Write-Host '    Exact npm lock (HyperFrames 0.10.81 and GSAP 3.15.0); npm ci on fresh dedicated directory. No browser download or cloud login.' }
    foreach ($item in @($lock.automatic_artifacts | Where-Object component -eq $component)) {
        Write-Host ("    {0} | {1:N0} bytes | {2}" -f $item.filename,$item.bytes,$item.action)
    }
}
Write-Host '    Accounts, paid/trial tools, protected media and private settings are manual/not bundled.'
if (-not $Apply) {
    Write-Host 'Preview only. No writes, downloads or installs. Add -Apply for the components you explicitly choose.'
    return
}
foreach ($component in ($Components | Select-Object -Unique)) {
    if (-not $PSCmdlet.ShouldProcess($root,"Restore optional component $component")) { continue }
    switch ($component) {
        'Skills' {
            & (Join-Path $PSScriptRoot 'Install-ToolkitSkills.ps1') -Destination $SkillDestination
        }
        'Blender' {
            $item = Get-Artifact 'blender-5.3.0-win-x64'
            $zip = Get-VerifiedArtifact $item
            $target = Join-Path $root 'Blender-5.3-recovery'
            Install-PortableZip $zip $target 'blender-5.3.0-windows-x64/blender.exe' $item.sha256
            $app = Join-Path $target 'blender-5.3.0-windows-x64'
            New-Item -ItemType Directory -Force -Path (Join-Path $app 'portable/config') | Out-Null
            Write-Host "Portable Blender ready: $(Join-Path $app 'blender.exe'). Launch manually; existing installs untouched."
        }
        'PublicAddons' {
            foreach ($item in @($lock.automatic_artifacts | Where-Object component -eq 'PublicAddons')) { $null = Get-VerifiedArtifact $item }
            Write-Host 'Verified archives downloaded only. Review licenses/compatibility and install individually from disk.'
        }
        'HyperFrames' {
            $node = Get-Command node -ErrorAction Stop
            $npm = Get-Command npm.cmd -ErrorAction Stop
            $nodeVer = ((& $node.Source --version) -replace '^v','')
            if ([version]$nodeVer -lt [version]'22.19.0') { throw 'Install official Node.js 22.19 or newer first.' }
            if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) { throw 'Install official FFmpeg and add it to PATH first.' }
            $target = Join-Path $root 'HyperFrames'
            New-Item -ItemType Directory -Force -Path $target | Out-Null
            foreach ($pair in @(@($lock.hyperframes.package_manifest,$lock.hyperframes.package_manifest_sha256),@($lock.hyperframes.package_lock,$lock.hyperframes.package_lock_sha256))) {
                $src = Join-Path $repo $pair[0]
                $out = Join-Path $target (Split-Path -Leaf $src)
                if (-not (Confirm-TextLock $src $pair[1])) { throw 'Public npm lock integrity mismatch.' }
                if (Test-Path -LiteralPath $out) {
                    if (-not (Confirm-TextLock $out $pair[1])) { throw "Existing npm file differs; preserved: $out" }
                } else { Copy-Item -LiteralPath $src -Destination $out }
            }
            $modules = Join-Path $target 'node_modules'
            if (Test-Path -LiteralPath $modules) {
                $hp = Join-Path $modules 'hyperframes/package.json'
                $gp = Join-Path $modules 'gsap/package.json'
                if (-not ((Test-Path -LiteralPath $hp -PathType Leaf) -and (Test-Path -LiteralPath $gp -PathType Leaf))) { throw 'Existing node_modules incomplete; preserved. Use a different recovery folder.' }
                if ((Get-Content -LiteralPath $hp -Raw | ConvertFrom-Json).version -ne $lock.hyperframes.version -or (Get-Content -LiteralPath $gp -Raw | ConvertFrom-Json).version -ne $lock.hyperframes.gsap_version) { throw 'Existing node_modules version differs; preserved.' }
                Write-Host 'Existing HyperFrames and GSAP versions match; dependencies not reinstalled or deleted.'
            } else {
                # npm ci deletes existing node_modules; only run on a dedicated new directory.
                Push-Location -LiteralPath $target
                try {
                    $oldTrack = $env:DO_NOT_TRACK
                    $oldHF = $env:HYPERFRAMES_NO_TELEMETRY
                    $env:DO_NOT_TRACK = '1'; $env:HYPERFRAMES_NO_TELEMETRY = '1'
                    & $npm.Source ci --no-audit --no-fund --registry=https://registry.npmjs.org/
                    if ($LASTEXITCODE) { throw "npm ci failed: $LASTEXITCODE" }
                } finally {
                    $env:DO_NOT_TRACK = $oldTrack; $env:HYPERFRAMES_NO_TELEMETRY = $oldHF
                    Pop-Location
                }
            }
            Write-NewText (Join-Path $target 'HyperFrames.cmd') @"
@echo off
setlocal
set "HYPERFRAMES_NO_TELEMETRY=1"
set "DO_NOT_TRACK=1"
set "HYPERFRAMES_CONFIG_DIR=%~dp0config"
set "HYPERFRAMES_CACHE_DIR=%~dp0cache"
call "%~dp0node_modules\.bin\hyperframes.cmd" %*
"@
            Write-Host "HyperFrames ready; run its launcher with doctor and optionally browser ensure. No hosted login."
        }
        'Whisper' {
            $runtime = Get-Artifact 'whisper-runtime-b5907-win-x64'
            $model = Get-Artifact 'whisper-tiny-multilingual'
            $zip = Get-VerifiedArtifact $runtime
            $bin = Get-VerifiedArtifact $model
            $target = Join-Path $root 'Whisper-CPU'
            New-Item -ItemType Directory -Force -Path $target | Out-Null
            $runtimeDir = Join-Path $target 'runtime-b5907'
            Install-PortableZip $zip $runtimeDir 'Release/whisper-cli.exe' $runtime.sha256
            $models = Join-Path $target 'models'
            New-Item -ItemType Directory -Force -Path $models | Out-Null
            $out = Join-Path $models $model.filename
            if (Test-Path -LiteralPath $out) {
                if (-not (Confirm-File $out $model.sha256 $model.bytes)) { throw "Existing model differs; preserved: $out" }
            } else { Copy-Item -LiteralPath $bin -Destination $out }
            Write-NewText (Join-Path $target 'TranscribeLocal.cmd') @"
@echo off
setlocal
if "%~1"=="" (
  echo Drag an authorized local media file onto this launcher.
  exit /b 1
)
set "lang=%~2"
if "%lang%"=="" set "lang=auto"
set "out=%~dp0output\%~n1-%RANDOM%%RANDOM%"
if exist "%out%" exit /b 1
mkdir "%out%"
ffmpeg -hide_banner -loglevel error -i "%~f1" -ar 16000 -ac 1 -c:a pcm_s16le "%out%\source-16k.wav"
if errorlevel 1 exit /b 1
"%~dp0runtime-b5907\Release\whisper-cli.exe" -m "%~dp0models\ggml-tiny.bin" -f "%out%\source-16k.wav" -l "%lang%" -t 4 -ng -osrt -otxt -oj -of "%out%\captions"
if errorlevel 1 exit /b 1
echo Captions saved in "%out%"
pause
"@
            Write-Host 'Whisper CPU files ready. Requires FFmpeg on PATH and Windows runtime dependencies; launch manually.'
        }
    }
}
Write-Host 'Selected recovery operations completed. Run smoke tests before using production projects.'
