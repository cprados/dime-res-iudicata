$ErrorActionPreference = 'Continue'
$uvr = "C:\Users\grupo\AppData\Local\Programs\Ultimate Vocal Remover 6\UVR_CLI.exe"
$base = "C:\Users\grupo\OneDrive\Escritorio\Dime\Separacion_WAV"
$cd = "C:\Users\grupo\OneDrive\Escritorio\Dime\CD\09 Dime (CD).wav"

# wait for the vocal separation already running
while (Get-Process UVR_CLI -ErrorAction SilentlyContinue) { Start-Sleep -Seconds 15 }
"== voz terminada"; Get-ChildItem $base | Select-Object Name, Length | Format-Table -AutoSize | Out-String

"== 1/3 instrumentos (htdemucs_6s)"
$o1 = "$base\1_Instrumentos"; New-Item -ItemType Directory -Force $o1 | Out-Null
& $uvr separate --method demucs --model "v4 | htdemucs_6s" --format WAV --set "wav_type_set=32-bit Float" --output $o1 --timings $cd
"exit $LASTEXITCODE"; Get-ChildItem $o1 | Select-Object Name, Length | Format-Table -AutoSize | Out-String

"== 2/3 bateria en piezas (DrumSep)"
$drums = Get-ChildItem $o1 -Filter "*Drums*" | Select-Object -First 1
$o2 = "$base\2_Bateria_piezas"; New-Item -ItemType Directory -Force $o2 | Out-Null
if ($drums) { & $uvr separate --method mdx --model "DrumSep-Aufr33-Jarredou" --format WAV --set "wav_type_set=32-bit Float" --output $o2 --timings $drums.FullName; "exit $LASTEXITCODE" } else { "no drums stem found" }
Get-ChildItem $o2 | Select-Object Name, Length | Format-Table -AutoSize | Out-String

"== 3/3 voz sin reverb (DeEcho-DeReverb)"
$voc = Get-ChildItem $base -File -Filter "*Vocals*" | Select-Object -First 1
$o3 = "$base\3_Voz_sin_reverb"; New-Item -ItemType Directory -Force $o3 | Out-Null
if ($voc) { & $uvr separate --method vr --model "UVR-DeEcho-DeReverb" --format WAV --set "wav_type_set=32-bit Float" --output $o3 --timings $voc.FullName; "exit $LASTEXITCODE" } else { "no vocals file found" }
Get-ChildItem $o3 | Select-Object Name, Length | Format-Table -AutoSize | Out-String
"== FIN"
