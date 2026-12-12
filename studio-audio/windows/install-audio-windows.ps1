# gaiaswindow leg: Airfoil (Windows) is the controller/source; DESKTOP-BUSPL7M
# already populates as a speaker. These Mac zips do not install on Windows —
# Windows uses its own Airfoil Satellite build if this box must also receive.
# Register endpoint + open AirPlay discovery ports on LAN profile only.
New-NetFirewallRule -DisplayName "Nexus AirPlay mDNS" -Direction Inbound -Protocol UDP -LocalPort 5353 -Profile Private -ErrorAction SilentlyContinue
New-NetFirewallRule -DisplayName "Nexus AirPlay RAOP" -Direction Inbound -Protocol TCP -LocalPort 5000,7000 -Profile Private -ErrorAction SilentlyContinue
Write-Host "gaiaswindow registered as airfoil source+controller; point Airfoil at MacBook Satellite / Roku / DESKTOP-BUSPL7M."
