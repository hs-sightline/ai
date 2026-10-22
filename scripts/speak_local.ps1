param([Parameter(Mandatory=$true)][string]$InputPath,[Parameter(Mandatory=$true)][string]$OutputPath)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Speech
$sightlineText=[System.IO.File]::ReadAllText($InputPath,[System.Text.Encoding]::UTF8)
$sightlineSynth=New-Object System.Speech.Synthesis.SpeechSynthesizer
try {
    $sightlineVoice=$sightlineSynth.GetInstalledVoices() | Where-Object { $_.Enabled -and $_.VoiceInfo.Culture.Name -eq 'ko-KR' } | Select-Object -First 1
    if (-not $sightlineVoice) { throw 'Install a Korean Windows speech voice first.' }
    $sightlineSynth.SelectVoice($sightlineVoice.VoiceInfo.Name)
    $sightlineSynth.Rate=0
    $sightlineSynth.SetOutputToWaveFile($OutputPath)
    $sightlineSynth.Speak($sightlineText)
} finally { $sightlineSynth.Dispose() }
