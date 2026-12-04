$listener = [System.Net.Sockets.TcpListener]::new(
    [System.Net.IPAddress]::Any, 9001
)

$listener.Start()
Write-Host "[+] Listening on port 9001..."

while ($true) {
    $client = $listener.AcceptTcpClient()
    Write-Host "[+] Connection received from $($client.Client.RemoteEndPoint)"

    $stream = $client.GetStream()
    $reader = New-Object System.IO.StreamReader($stream)

    while (($line = $reader.ReadLine()) -ne $null) {
        Write-Host $line
    }

    $client.Close()
}
