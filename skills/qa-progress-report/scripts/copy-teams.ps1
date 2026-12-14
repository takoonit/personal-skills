param(
  [Parameter(Mandatory)][string]$HtmlPath,
  [Parameter(Mandatory)][string]$TextPath
)
Add-Type -AssemblyName System.Windows.Forms
$fragment = [IO.File]::ReadAllText($HtmlPath, [Text.Encoding]::UTF8)
$text = [IO.File]::ReadAllText($TextPath, [Text.Encoding]::UTF8)

# CF_HTML needs UTF-8 byte offsets in its header
$header = "Version:0.9`r`nStartHTML:{0:D10}`r`nEndHTML:{1:D10}`r`nStartFragment:{2:D10}`r`nEndFragment:{3:D10}`r`n"
$pre = "<html><body><!--StartFragment-->"
$post = "<!--EndFragment--></body></html>"
$utf8 = [Text.Encoding]::UTF8
$headerLen = $utf8.GetByteCount(($header -f 0, 0, 0, 0))
$startFrag = $headerLen + $utf8.GetByteCount($pre)
$endFrag = $startFrag + $utf8.GetByteCount($fragment)
$endHtml = $endFrag + $utf8.GetByteCount($post)
$cfHtml = ($header -f $headerLen, $endHtml, $startFrag, $endFrag) + $pre + $fragment + $post

$data = New-Object System.Windows.Forms.DataObject
$data.SetData([Windows.Forms.DataFormats]::Html, $cfHtml)
$data.SetData([Windows.Forms.DataFormats]::UnicodeText, $text)
[Windows.Forms.Clipboard]::SetDataObject($data, $true)

$check = [Windows.Forms.Clipboard]::GetDataObject()
if (-not $check.GetDataPresent([Windows.Forms.DataFormats]::Html)) { throw 'clipboard has no HTML after copy' }
'copied: html + text'
