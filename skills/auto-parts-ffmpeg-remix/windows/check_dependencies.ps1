foreach ($tool in @('python','ffmpeg','ffprobe')) {
  $c = Get-Command $tool -ErrorAction SilentlyContinue
  if ($null -eq $c) { Write-Host "MISSING: $tool" } else { Write-Host "OK: $tool ($($c.Source))" }
}
