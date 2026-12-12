#!/bin/bash
# Install user-supplied Rogue Amoeba apps on MacBook (Big Sur 11.7.1 OK).
# Zips expected in ~/Downloads or /Volumes/GoldenGate/B-documents — verified
# against catalog hashes, provider Sparkle updates disabled (deprecated).
set -e
SRC="${1:-$HOME/Downloads}"
check() { echo "$2  $SRC/$1" | shasum -a 256 -c -; }
install_app() { unzip -o -q "$SRC/$1" -d /tmp/nexus-audio && cp -R "/tmp/nexus-audio/$2" /Applications/ && echo "installed $2"; }
mkdir -p /tmp/nexus-audio
check AirfoilSatellite-5126.zip 1c525427404c613be0c055143a0fa0995c2ea26b26b56a5f9dacf0787fbf9d98 && install_app AirfoilSatellite-5126.zip "Airfoil Satellite.app"
check AudioHijack-357.zip 12bbfb98c7973aca3956f1ed0018ea43e2da3926ad12363dbec9711bfc87a0fb && install_app AudioHijack-357.zip "Audio Hijack.app"
check AirfoilVideoPlayer-492.zip fa752b23fc62414a659da6c18b72e4f5ff476edecf01be53a35fdc701062aae7 && install_app AirfoilVideoPlayer-492.zip "Airfoil Video Player.app"
# Airfoil Speakers 4.9.2 shares Satellite's bundle id — legacy nodes only, not here.
for d in com.rogueamoeba.AirfoilSpeakers com.rogueamoeba.audiohijack3 com.rogueamoeba.AirfoilVideoPlayer; do
  defaults write "$d" SUEnableAutomaticChecks -bool false
  defaults write "$d" SUAutomaticallyUpdate -bool false
done
open -a "Airfoil Satellite"
echo "Satellite up: MacBook is now an AirPlay sink for gaiaswindow Airfoil. Add Hijack session: source app -> Airfoil output."
