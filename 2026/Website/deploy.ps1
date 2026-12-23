$ErrorActionPreference = 'Stop'

$HostName = '10.0.0.14'
$Port = 8022
$User = 'u0_a221'
$Key = Join-Path $HOME '.ssh\linkboard_nopass_ed25519'
$RemoteDir = "`$HOME/website"
$WebsiteDir = $PSScriptRoot

if (-not (Test-Path -LiteralPath $Key)) {
    throw "SSH key not found: $Key"
}

# test ssh auth status
ssh -i $key -o IdentitiesOnly=yes -o ConnectTimeout=10 -p $port "$user@$HostName" 'printf "SSH authenticated\n"'


$sshArgs = @('-i', $Key, '-p', "$Port", '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=accept-new')
$scpArgs = @('-i', $Key, '-P', "$Port", '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=accept-new')

# Create the remote directory, then copy site assets and the Flask backend.
& ssh @sshArgs "${User}@${HostName}" "mkdir -p `"`$HOME/website/Backend/data`" `"`$HOME/website/Backend/templates`" `"`$HOME/website/Backend/static`" `"`$HOME/website/Backend/static/Images`" `"`$HOME/website/Images`""
if ($LASTEXITCODE -ne 0) { throw 'Could not create the remote website directory.' }

& scp @scpArgs (Join-Path $WebsiteDir 'index.html') "${User}@${HostName}:~/website/Backend/templates/"
if ($LASTEXITCODE -ne 0) { throw 'Could not upload index.html.' }

& scp @scpArgs (Join-Path $WebsiteDir 'app.js') (Join-Path $WebsiteDir 'style.css') "${User}@${HostName}:~/website/Backend/static/"
if ($LASTEXITCODE -ne 0) { throw 'Could not upload CSS/JS files.' }

& scp @scpArgs (Join-Path $WebsiteDir 'Images\uluru.png') "${User}@${HostName}:~/website/Backend/static/Images/"
if ($LASTEXITCODE -ne 0) { throw 'Could not upload website images.' }

& scp @scpArgs (Join-Path $WebsiteDir 'Backend\app.py') "${User}@${HostName}:~/website/Backend/"
if ($LASTEXITCODE -ne 0) { throw 'Could not upload the Flask app.' }

# Preserve existing subscriber data when it already exists on the server.
$remoteRestart = @'
set -eu
cd "$HOME/website/Backend"
if [ ! -f data/subscribers.json ]; then printf '[]\n' > data/subscribers.json; fi
python -m pip install --user Flask flask-cors || { echo 'Could not install Flask dependencies on Termux.' >&2; exit 1; }
if [ -f "$HOME/website/flask.pid" ]; then
  old_pid=$(tr -d '\r\n' < "$HOME/website/flask.pid")
  case "$old_pid" in *[!0-9]*|'') old_pid='' ;; esac
  if [ -n "$old_pid" ] && kill -0 "$old_pid" 2>/dev/null; then
    kill "$old_pid" 2>/dev/null || true
    for i in 1 2 3 4 5; do
      kill -0 "$old_pid" 2>/dev/null || break
      sleep 1
    done
  fi
fi
if command -v fuser >/dev/null 2>&1; then
  existing_pid=$(fuser -n tcp 5050 2>/dev/null || true)
  for pid in $existing_pid; do kill "$pid" 2>/dev/null || true; done
fi
sleep 1
nohup python app.py > "$HOME/website/flask.log" 2>&1 < /dev/null &
echo $! > "$HOME/website/flask.pid"
for i in 1 2 3 4 5 6 7 8 9 10; do
  if curl -fsS http://127.0.0.1:5050/ >/dev/null 2>&1 && curl -fsS http://10.0.0.14:5050/ >/dev/null 2>&1; then
      echo 'Flask restarted and local/network health checks passed.'
    exit 0
  fi
  sleep 1
done
echo 'Flask health check failed. Recent server log:' >&2
tail -n 40 "$HOME/website/flask.log" >&2 || true
exit 1
'@
$remoteRestart = $remoteRestart -replace "`r`n", "`n" -replace "`r", "`n"

& ssh @sshArgs "${User}@${HostName}" $remoteRestart
if ($LASTEXITCODE -ne 0) { throw "Remote Flask restart or health check failed (ssh exit $LASTEXITCODE). Review the remote log output above." }


# Confirm the page from the deployment host as well as the remote health check.
try {
    $page = Invoke-WebRequest -Uri 'http://10.0.0.14:5050/' -TimeoutSec 10 -UseBasicParsing
    Write-Host "Website page is reachable (HTTP $($page.StatusCode))."
} catch {
    throw "Flask is running on Termux, but the page is not reachable from this computer at http://10.0.0.14:5050/. Check Termux network permissions/firewall. $($_.Exception.Message)"
}