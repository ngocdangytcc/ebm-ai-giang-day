# Dựng lại hình 05 (SVG) bằng script rồi xuất PNG bằng Chrome/Edge không giao diện.
#   powershell -ExecutionPolicy Bypass -File render_png.ps1 -Dir "<thư mục bản>" [-Script "<make_fig.py>"] [-NoBuild]
# Mặc định Script = <Dir>\scripts\make_fig.py. -NoBuild: chỉ xuất PNG từ SVG có sẵn.
param(
  [Parameter(Mandatory = $true)][string]$Dir,
  [string]$Script = "",
  [switch]$NoBuild
)
$ErrorActionPreference = "Stop"
$Dir = (Resolve-Path $Dir).Path
$svg = Join-Path $Dir "05-figure.svg"
$png = Join-Path $Dir "05-figure-preview.png"
if (-not $Script) { $Script = Join-Path $Dir "scripts\make_fig.py" }

if (-not $NoBuild) {
  $env:PYTHONIOENCODING = "utf-8"
  python $Script $svg
  if ($LASTEXITCODE -ne 0) { throw "Script dựng hình báo lỗi (tràn khung hoặc vượt chiều cao)" }
}
python -c "import xml.dom.minidom,sys; xml.dom.minidom.parse(sys.argv[1]); print('XML OK')" $svg
if ($LASTEXITCODE -ne 0) { throw "SVG không phải XML hợp lệ" }

$browser = @(
  "$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
  "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe",
  "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe"
) | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $browser) { throw "Không tìm thấy Chrome/Edge để xuất PNG" }

$uri = ([System.Uri]$svg).AbsoluteUri
$before = if (Test-Path $png) { (Get-Item $png).LastWriteTime } else { [datetime]::MinValue }
& $browser --headless=new --disable-gpu --hide-scrollbars --window-size=1600,900 "--screenshot=$png" $uri 2>$null
# Chrome có thể ghi tệp chậm hơn lúc lệnh trả về: chờ tối đa 15 giây
for ($i = 0; $i -lt 30; $i++) {
  if ((Test-Path $png) -and (Get-Item $png).LastWriteTime -gt $before) { break }
  Start-Sleep -Milliseconds 500
}
if (-not ((Test-Path $png) -and (Get-Item $png).LastWriteTime -gt $before)) { throw "Chưa thấy PNG mới sau 15 giây" }
Write-Output "Đã xuất: $png"
