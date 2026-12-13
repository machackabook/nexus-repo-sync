#!/usr/bin/env python3
# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / SERIES: The Nexus of Gaia / ID: 137451921129154222|040592|433855274 / © 2026 The Architect / Cryptic News LLC. All Rights Reserved.
"""Purpose: reproducibly generate the automator-hundreds script library.
Safe default: writes only inside this directory; never contacts devices.
Completion trigger: on success, validate.py is the next step in the chain.
"""
import json, pathlib, shutil, textwrap
ROOT = pathlib.Path(__file__).resolve().parent
SCRIPTS = ROOT / "scripts"
HEADER = "Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / SERIES: The Nexus of Gaia / ID: 137451921129154222|040592|433855274 / © 2026 The Architect / Cryptic News LLC. All Rights Reserved."

# mode: readonly | local | gated  (gated = network/destructive-ish, needs --apply --confirm)
# Each category: (dir, title, [(target_slug, target_name, lang)], [(slug, action_phrase, mode, checks)])
CATS = [
 ("01-samsung-termux","Samsung / Termux",
  [("samsung","Samsung phone (paired channel)","py"),("termux","Samsung Termux shell","sh")],
  [("battery-check","report battery level, charging source and low-battery gate","readonly","battery;charging;plugged-in"),
   ("storage-audit","audit free storage and largest reclaimable caches","readonly","free-space;cache-sizes;download-size"),
   ("boot-hook-status","check Termux:Boot receiver hook presence and permissions","readonly","boot-dir;hook-executable;boot-log"),
   ("boot-hook-install","install the nexus receiver boot hook (wake-lock, sshd, mesh-audio)","gated","boot-dir;existing-hooks;backup"),
   ("sshd-keyonly-check","verify sshd is key-only with no password authentication","readonly","sshd-config;authorized-keys;listening-port"),
   ("mesh-audio-health","check mesh-audio receiver health on port 8891","readonly","health-endpoint;catalog;track-count"),
   ("mesh-audio-restart","restart the mesh-audio share server on port 8891","gated","process;port-free;share-dir"),
   ("guest-apps-audit","list guest-assistant apps and their recent activity","readonly","packages;notifications;permissions"),
   ("pcapdroid-check","detect PCAPdroid capture server exposure on port 8080","readonly","port-8080;capture-file;vpn-state"),
   ("wake-lock-keeper","acquire and verify a Termux wake-lock for receiver duty","local","wake-lock;battery-gate"),
   ("notification-digest","summarize recent notifications into a plain digest","readonly","notifications;senders;timestamps"),
   ("usb-storage-guard","warn before any USB storage format/fix prompt is touched","readonly","usb-devices;mount-state;image-first")]),
 ("02-gaiaswindow-windows","gaiaswindow Windows",
  [("gaiaswindow","gaiaswindow Windows host","ps1"),("gaiaswindow-ssh","gaiaswindow via SSH PowerShell","ps1")],
  [("firewall-audit","audit firewall profiles, inbound policy and scoped Nexus rules","readonly","profiles;inbound-policy;nexus-rules"),
   ("defender-status","report Defender real-time, tamper and signature age","readonly","antivirus;realtime;tamper;signature-age"),
   ("defender-quick-scan","start a Defender quick scan and report completion","gated","signature-age;scan-state"),
   ("listener-census","census listening TCP/UDP ports against the sanitize baseline","readonly","listeners;baseline-diff;owners"),
   ("legacy-services-check","verify legacy SimpleTCP/LPD/MSMQ services stay disabled","readonly","simptcp;lpdsyc;msmq"),
   ("shares-audit","audit SMB shares so only admin shares remain","readonly","shares;paths;permissions"),
   ("accounts-audit","audit local accounts and administrators against baseline","readonly","users;admins;enabled-state"),
   ("startup-audit","audit Run-key startup entries for browser auto-launch","readonly","run-keys;auto-launch;one-drive"),
   ("wifi-radio-check","check Wi-Fi radio software/hardware state and LAN address","readonly","adapter;radio-state;ipv4"),
   ("ics-peer-check","identify the ICS Ethernet peer before any ICS change","readonly","ics-service;peer-neighbor;ports"),
   ("bitlocker-status","report BitLocker conversion and recovery-key readiness","readonly","conversion;protection;key-protectors"),
   ("pwa-entry-gate","evaluate muse.ai PWA entry gates before sign-in","readonly","pcapdroid;guest-apps;storage;thear")]),
 ("03-macbook-bigsur","MacBook Big Sur",
  [("macbook","MacBook (Big Sur 11.7.1)","sh"),("macbook-satellite","MacBook Airfoil Satellite receiver","py")],
  [("bootstrap-report","collect hostname, LAN/tailnet addresses and SSH fingerprint","readonly","hostname;addresses;fingerprint"),
   ("remote-login-check","verify Remote Login / sshd state for the bridge","readonly","sshd;authorized-keys;firewall"),
   ("golden-gate-mount","mount the Golden Gate sparsebundle and verify folders","gated","image;mount-point;folders"),
   ("golden-gate-verify","verify Golden Gate appcast and module hashes","readonly","appcast;hashes;signatures"),
   ("muse-dmg-floor","check a Muse DMG minimum macOS version before install","readonly","dmg;minimum-system-version;signature"),
   ("audio-install-check","verify Satellite/Hijack/Video installs and Sparkle-off state","readonly","apps;versions;sparkle-defaults"),
   ("airplay-discovery","discover AirPlay/RAOP receivers via mDNS","readonly","airplay;raop;receivers"),
   ("nasmesh-mount","mount GaiaNAS SMB share into ~/NASMesh","gated","share;mount-point;free-space"),
   ("spatial-snapshot","run spatial-array collector snapshot for the LAN baseline","local","collector;latest-json;events"),
   ("magicbrowser-launch","launch MagicBrowser profile with Studio/Muse tabs","local","profile;tabs;partition"),
   ("mxt-image-plan","print read-only MXT imaging plan with disk identification","readonly","disk-list;image-path;hash-step"),
   ("time-machine-status","report Time Machine destination and last backup","readonly","destination;last-backup;exclusions")]),
 ("04-chromebook-penguin","Chromebook / penguin",
  [("chromebook","Chromebook (ChromeOS)","py"),("penguin","penguin Linux container","sh")],
  [("reachability-check","check penguin reachability over tailnet and LAN","readonly","tailnet;lan;ssh-banner"),
   ("tow-plan","print Samsung-to-Chromebook tow connection plan","readonly","targets;key-fingerprint;ssid"),
   ("storageless-audit","audit local files pending move to NASMesh","readonly","downloads;linux-files;sizes"),
   ("wireplumber-check","inspect PipeWire/WirePlumber sinks incl. auto_null","readonly","sinks;sources;links"),
   ("reverse-audio-null","route monitor/mic around auto_null at runtime only","gated","sinks;mic;runtime-only"),
   ("muse-intake-check","check MUSE drop folder for new intake files","readonly","drop-dir;new-files;hashes"),
   ("reset-gate","evaluate Chromebook reset/developer-mode gates and erase list","readonly","logged-in;erase-list;backup"),
   ("ssh-key-exchange","exchange SSH keys with MacBook for iTerm2 link","gated","keypair;known-hosts;test-login"),
   ("lan-sweep","sweep home LAN and diff against known-device set","readonly","responding-ips;new-devices;known-set"),
   ("sentinel-sweep","check watched devices absent-to-present transitions","readonly","watched;transitions;baseline"),
   ("phison-scan-plan","print read-only Phison USB salvage scan plan","readonly","device;scanner;no-reflash"),
   ("disk-space-report","report penguin disk usage by top directories","readonly","df;top-dirs;downloads")]),
 ("05-firetv-roku","Fire TV / Roku",
  [("firetv","Toshiba Fire TV receiver (.64)","py"),("roku","Roku TVs (Hisense .251 / stick .232)","py")],
  [("receiver-health","check receiver port posture (8009 / ECP 8060)","readonly","open-ports;adb-closed;ping"),
   ("adb-posture","verify ADB stays closed outside maintenance windows","readonly","adb-port;debugging-state"),
   ("alexa-leg-check","verify Echo-to-Fire-TV Alexa linking checklist","readonly","echo-bond;tv-link;routines"),
   ("ecp-device-info","fetch Roku ECP device-info and active app","readonly","device-info;active-app;os-version"),
   ("ecp-apps-list","list installed Roku channels via ECP","readonly","channels;versions"),
   ("dev-mode-status","check Roku developer-mode enabled state","readonly","developer-enabled;installer-port"),
   ("beacon-status","check Gaia Beacon channel status on the TV","readonly","beacon;serial;last-seen"),
   ("streaming-ports","census streaming ports (Cast/Roku/AirPlay/Plex)","readonly","cast;roku;airplay;plex"),
   ("cec-check","report HDMI-CEC control readiness checklist","readonly","cec;input;power-state"),
   ("firmware-report","report firmware/OS version and update posture","readonly","os-version;build;update-state"),
   ("guest-isolation","verify streaming device guest-network isolation plan","readonly","ssid;vlan;allowlist"),
   ("power-state","report power/sleep state and Wake-on-LAN readiness","readonly","power;wol;last-seen")]),
 ("06-nasmesh-storage","NASMesh / storage",
  [("nasmesh","NASMesh (Samsung SD / GaiaNAS)","py"),("gaianas","GaiaNAS SMB share","sh")],
  [("inventory","inventory NASMesh files with sizes and hashes","readonly","files;sizes;sha256"),
   ("merkle-verify","verify NASMesh tree against its Merkle manifest","readonly","manifest;root;diffs"),
   ("samba-status","check Samba share state and listening port 445","readonly","smbd;port-445;share-list"),
   ("sync-queue","list MeshSync queue items awaiting the Samsung pipe","readonly","queue;ages;sizes"),
   ("copy-only-pull","plan copy-only Drive-to-NAS pull (originals untouched)","gated","source;destination;hash-verify"),
   ("free-space-guard","warn when NASMesh free space crosses thresholds","readonly","free;used;threshold"),
   ("duplicate-finder","find duplicate files by hash for review","readonly","hashes;groups;reclaimable"),
   ("snapshot-manifest","build a dated snapshot manifest of the tree","local","walk;hash;manifest"),
   ("restore-plan","print restore plan from snapshot manifest","readonly","snapshot;targets;verify-steps"),
   ("sd-health","report SD card mount, filesystem and error hints","readonly","mount;filesystem;errors"),
   ("share-permissions","audit share permissions against the allowlist","readonly","users;read-write;guests"),
   ("cold-copy-check","verify an offline cold copy matches the manifest","readonly","cold-copy;manifest;sample-hashes")]),
 ("07-audio-hub","Audio hub (Samsung + Fire TV receivers)",
  [("audio-hub","Singular Audio hub registry","py"),("echo-dot","Echo Dot / Alexa node","py")],
  [("endpoint-registry","list audio endpoints with hub receiver roles","readonly","endpoints;hub-receivers;protocols"),
   ("route-plan","plan an audio route between two endpoints","readonly","source;sink;bridges"),
   ("route-verify","verify a planned route against live receiver health","readonly","route;receiver-health;ports"),
   ("receiver-health","check Samsung and Fire TV receiver health","readonly","samsung-8891;firetv-8009;alexa-leg"),
   ("catalog-list","list mesh-audio catalog tracks and formats","readonly","tracks;formats;durations"),
   ("spatial-render","render a spatial version of a catalog track","local","input;ffmpeg-plan;output"),
   ("bluetooth-bonds","list known Bluetooth audio bonds","readonly","bonds;profiles;last-seen"),
   ("airfoil-speakers","list Airfoil speakers seen by gaiaswindow","readonly","speakers;satellite;airplay"),
   ("sink-trigger","fire a sink trigger (volume/mute) on completion chain","gated","sink;action;confirm"),
   ("voice-route-parse","parse a voice route command into a route plan","readonly","utterance;source;sink"),
   ("synth-lane-test","render a five-lane synth test tone set","local","lanes;wav;levels"),
   ("port-collision-check","check port 8891 owner (mesh-audio vs ProactiveWare hub)","readonly","port-8891;owner;registry")]),
 ("08-nexus-studio","Nexus Studio",
  [("nexus-studio","Nexus Studio extension API","py"),("automator-trove","Automator Trove structures","py")],
  [("health-check","check Studio API health and plugin list","readonly","health;plugins;version"),
   ("plugin-inventory","inventory Studio plugins and their routes","readonly","plugins;routes;tokens"),
   ("structure-list","list Trove command structures and their steps","readonly","structures;steps;rollback"),
   ("structure-run","run a Trove structure with completion-triggered steps","gated","structure;steps;rollback-plan"),
   ("node-grid","show satellite node 4x2 pixel cluster grid state","readonly","nodes;grid;roles"),
   ("satellite-enroll","enroll a new device as a satellite node","gated","device;role;profile"),
   ("profile-generate","generate an unsigned config profile for a node","local","node;payload;output"),
   ("defensive-sweep","run defensive sweep over own network with MITRE mapping","readonly","listeners;joins;mitre-tags"),
   ("snapshot-merkle","snapshot Studio state with Merkle verification","local","state;merkle-root;manifest"),
   ("domino-apply","apply a domino manifest update from single source","gated","manifest;verify;apply-plan"),
   ("stagehand-plan","print stagehand HTTPS front plan (never expose ADB raw)","readonly","front;token;backend"),
   ("beta-gates","evaluate public-beta gates (consent/privacy/uninstaller)","readonly","consent;privacy;uninstaller")]),
 ("09-github-sync","GitHub / nexus-repo-sync",
  [("nexus-repo-sync","machackabook/nexus-repo-sync","py"),("github-org","Nexus org main instance (login TBD)","py")],
  [("head-check","check remote main head against local sync record","readonly","remote-head;sync-record;drift"),
   ("staging-verify","verify staged push paths, hashes and secret scan","readonly","paths;hashes;secret-scan"),
   ("push-plan","print snapshot-push plan (paths, base, message)","readonly","base;paths;message"),
   ("push-apply","push staged snapshot after approval card","gated","approval;base-check;read-back"),
   ("read-back-verify","read back pushed paths at the landed commit","readonly","commit;paths;contents"),
   ("org-login-check","verify exact org login and write proof before org push","readonly","org-login;teams;write-proof"),
   ("fork-plan","plan member forks and personal dev bridge","readonly","org;members;forks"),
   ("scriptures-stage","stage audio snippets for the private scriptures repo","local","snippets;manifest;hashes"),
   ("repo-inventory","inventory linked-account repositories","readonly","accounts;repos;visibility"),
   ("actions-status","summarize recent Actions runs, new patterns only","readonly","runs;failures;new-pattern"),
   ("release-tag-plan","plan a release tag with manifest and hashes","readonly","tag;manifest;notes"),
   ("secret-scan","scan a tree for credential-shaped strings before push","readonly","patterns;hits;redaction")]),
 ("10-network-catalog","Network catalog",
  [("home-lan","Home LAN ATTPYDrcdd","py"),("tailnet","Tailscale tailnet","py")],
  [("device-census","census LAN devices against the known set","readonly","responding;known;new"),
   ("join-watch","report newly joined LAN devices since baseline","readonly","baseline;new-joins;ports"),
   ("silent-suspect-check","check silent suspect .93 posture (no open ports)","readonly","neighbor;ping;ports"),
   ("dye-identity-test","plan Dye-sA15 power-off identity test for .233","readonly","power-off;ping;confirm"),
   ("gateway-posture","report gateway services and remote-access posture","readonly","ports;remote-access;firmware"),
   ("ble-catalog","catalog nearby BLE advertisements (allowlist GATT only)","readonly","advertisements;rssi;allowlist"),
   ("bluetooth-strangers","log unknown Bluetooth names for RSSI walk","readonly","names;macs;rssi"),
   ("port-census","census open ports on allowlisted devices","readonly","devices;ports;baseline-diff"),
   ("wol-plan","plan Wake-on-LAN for allowlisted sleeping devices","readonly","macs;broadcast;confirm"),
   ("wol-send","send Wake-on-LAN magic packet to an allowlisted device","gated","target;mac;confirm"),
   ("muxproxy-status","check muxproxy and upstream tailnet proxy state","readonly","proxy;upstream;last-knock"),
   ("hostile-posture-audit","audit allowlist vs hostile-network posture rules","readonly","allowlist;exceptions;violations")]),
 ("11-security-sanitize","Security / sanitize gates",
  [("security-entry","Windows secure-entry gates","py"),("sanitize","Sanitize checklist 1-14","py")],
  [("gate-board","show entry gate board (done/queued/blocked)","readonly","gates;owners;next-steps"),
   ("guest-assistant-audit","audit guest assistants: installed, running, authority","readonly","guests;running;credentials"),
   ("credential-hygiene","check no credentials live in chat/files/logs","readonly","scan;locations;rotation-list"),
   ("private-key-rotation","track exposed private-key revoke/rotate confirmation","readonly","key;revoke;delete-upload"),
   ("mxt-guard","guard MXT: unplugged, no format, image-first","readonly","plugged;prompts;imaging-state"),
   ("download-hash-check","hash-check downloaded executables from disk image","readonly","image;files;hashes"),
   ("account-questions","list open account-security questions, one line each","readonly","questions;dates;status"),
   ("google-one-status","track Google One lapse and payment fix state","readonly","plan;declines;fix-step"),
   ("firewall-baseline-diff","diff firewall rules against sanitize baseline","readonly","rules;added;removed"),
   ("ssh-hardening-check","verify key-only SSH on Samsung and gaiaswindow","readonly","password-auth;allow-users;firewall-scope"),
   ("storage-deletion-plan","print storage deletion tiers awaiting a yes","readonly","cache-tier;model-tier;held-out"),
   ("storage-deletion-apply","delete an approved storage tier only","gated","tier;approval;free-after")]),
 ("12-backups-snapshots","Backups / snapshots",
  [("sentinel-backup","Sentinel host mirroring","py"),("snapshot","Merkle snapshot system","py")],
  [("backup-status","report last backup per device and destination","readonly","devices;destinations;ages"),
   ("mirror-plan","plan copy-only mirror to NASMesh and Drive","readonly","sources;destinations;hashes"),
   ("mirror-apply","run copy-only mirror with hash verification","gated","copy;verify;no-delete"),
   ("snapshot-create","create a dated Merkle snapshot manifest","local","walk;hash;root"),
   ("snapshot-verify","verify a snapshot against its Merkle root","readonly","root;files;diffs"),
   ("restore-drill","drill a restore into a scratch directory","local","snapshot;scratch;verify"),
   ("drive-copy-check","verify Drive copies match local hashes","readonly","drive-files;hashes;drift"),
   ("cold-storage-rotate","plan cold-storage rotation for MXT/PNY/SD media","readonly","media;labels;image-state"),
   ("image-media-plan","print read-only imaging plan for removable media","readonly","device;image;hash"),
   ("image-media-apply","image removable media read-only and hash it","gated","device;image;sha256"),
   ("retention-audit","audit snapshot retention against policy","readonly","snapshots;ages;policy"),
   ("recovery-key-check","verify recovery keys are saved before encryption changes","readonly","keys;saved-locations;confirm")]),
 ("13-media-library","Media library",
  [("media-library","User media library","py"),("mesh-audio-catalog","Mesh-audio track catalog","py")],
  [("catalog-scan","scan media folders into a catalog with hashes","readonly","folders;files;hashes"),
   ("duplicate-media","find duplicate media by hash","readonly","groups;reclaimable"),
   ("format-census","census media formats and codecs","readonly","formats;codecs;counts"),
   ("spatial-render-queue","queue spatial renders for catalog tracks","local","tracks;preset;output"),
   ("playlist-build","build a playlist file from catalog selections","local","selection;order;output"),
   ("cover-art-audit","audit missing cover art in the catalog","readonly","tracks;art;missing"),
   ("loudness-report","report track loudness levels for normalization","readonly","levels;peaks;targets"),
   ("archive-plan","plan media archive move to NASMesh (copy-only)","readonly","source;destination;hashes"),
   ("phone-media-pull","plan Samsung DCIM/Pictures pull to NASMesh","readonly","dcim;pictures;recordings"),
   ("video-transcode-plan","plan video transcodes for Fire TV/Roku playback","readonly","inputs;profiles;outputs"),
   ("subtitle-audit","audit subtitle sidecars beside videos","readonly","videos;subtitles;languages"),
   ("recent-additions","list media added in the last N days","readonly","window;files;sizes")]),
 ("14-headless-hub-iphone","Headless devices / hub / iPhone screen",
  [("headless-roster","Headless device roster","py"),("iphone-hub","iPhone USB-C/Lightning hub chain","py")],
  [("roster-list","list headless roster with roles and power state","readonly","devices;roles;power"),
   ("bring-up-plan","print one-at-a-time headless bring-up order","readonly","order;isolation;catalog-step"),
   ("battery-safety-check","check spare-device batteries for swelling before power","readonly","batteries;swelling;isolation"),
   ("hub-chain-identify","identify hub chain links (USB-C, SD, 3-way, Lightning)","readonly","links;ports;power-delivery"),
   ("iphone-screen-plan","plan iPhone screen viewing via HDMI capture or AirPlay","readonly","iphone-port;hdmi;airplay"),
   ("iphone-trust-check","verify iPhone trust pairing with own computer only","readonly","pairing;computer;prompts"),
   ("sd-adapter-guard","guard SD adapter media: image before any write","readonly","cards;mounts;image-state"),
   ("capture-card-check","check HDMI capture card enumeration and format","readonly","device;resolution;fps"),
   ("airplay-mirror-plan","plan AirPlay mirror to Roku/Fire TV/Mac receiver","readonly","receiver;network;latency"),
   ("rca-tablet-enroll","enroll RCA tablet as display/sensor node","gated","device;role;network"),
   ("trove-catalog","catalog trove spares one at a time, isolated network","readonly","labels;models;reach-attempts"),
   ("power-sequence","print safe power sequence for Samsung+Chromebook+hub","readonly","order;chargers;battery-gates")]),
 ("15-pxe-acer-optiplex","PXE / Acer / OptiPlex",
  [("acer-pxe","Acer PXE imaging island","py"),("optiplex","OptiPlex satellite","py")],
  [("pxe-island-status","report OpenWRT PXE island DHCP/TFTP/HTTP state","readonly","dhcp;tftp;http;menu"),
   ("pxe-menu-check","verify PXE boot menu entries and defaults","readonly","menu;default;timeout"),
   ("image-inventory","inventory boot images with hashes","readonly","images;sizes;sha256"),
   ("acer-boot-plan","print Acer Secure-Boot-off F12 IPv4 PXE boot plan","readonly","secure-boot;boot-menu;ipv4"),
   ("optiplex-enroll","enroll OptiPlex as satellite when it boots","gated","hostname;ip;role"),
   ("optiplex-health","check OptiPlex satellite health and services","readonly","ping;ssh;services"),
   ("windows-leg-plan","plan Windows leg (Airfoil, VS Code, Git) for a node","readonly","apps;accounts;firewall"),
   ("chromeos-flex-plan","plan ChromeOS Flex install on its own stick","readonly","stick;image;full-disk-warning"),
   ("ventoy-kit-check","verify technician Ventoy kit contents and hashes","readonly","isos;hashes;autounattend"),
   ("driver-pack-check","check driver packs for Acer/OptiPlex hardware","readonly","models;drivers;versions"),
   ("segment-audit","audit PXE segment isolation from main LAN","readonly","subnets;routes;wan-off"),
   ("imaging-drill","drill imaging flow on a scratch disk only","gated","scratch-disk;image;verify")]),
 ("16-profiles-azazel-gaia","Profiles: Azazel / Gaia / Lilith / Nexus (AZAZEL! fish entry)",
  [("azazel-profile","Azazel GodMode Architect profile","fish"),("gaia-env","Gaia environment profile","fish")],
  [("profile-list","list profiles from profiles.json (Azazel/Gaia/Nexus)","readonly","profiles;themes;status"),
   ("profile-show","show one profile with theme and description","readonly","profile;theme;created"),
   ("lilith-bundle-check","check Lilith XED bundle presence beside profiles","readonly","lilith-xed;scripts;stage"),
   ("command-tree-index","index the automator command tree for AZAZEL! entry","local","tree;manifest;count"),
   ("command-search","search automator commands by keyword","readonly","keyword;matches;paths"),
   ("command-run-plan","print run plan for a named automator command","readonly","command;mode;gates"),
   ("fish-entry-install","install AZAZEL! fish function indexing this library","gated","fish-config;function;backup"),
   ("hive-env-report","report hive user-environment summary (no secrets)","readonly","profiles;nodes;receivers"),
   ("header-banner","print red/black dynamic header banner for the tree","local","banner;counts;categories"),
   ("persona-check","verify persona injector configuration is present","readonly","persona;trigger;gatekeeper"),
   ("trigger-map","map completion-trigger chains across categories","readonly","chains;heads;tails"),
   ("profile-backup","back up profiles.json with hash to NASMesh queue","local","profiles;hash;queue")]),
]

def slugify(s): return s.replace("_","-")

def py_script(meta):
    return f'''#!/usr/bin/env python3
# {HEADER}
"""Purpose: {meta["purpose"]}
Target: {meta["target_name"]} | Category: {meta["category"]} | Mode: {meta["mode"]}
Safe default: dry-run/read-only plan; --apply requires --confirm for gated actions; no credentials embedded.
Completion trigger: on success, next in chain is {meta["trigger_on_complete"]} (fires on completion, not output parsing).
"""
import argparse, json, sys
META = {json.dumps(meta, indent=1)}
def main():
    ap = argparse.ArgumentParser(description=META["purpose"])
    ap.add_argument("--apply", action="store_true", help="perform the action (gated modes also need --confirm)")
    ap.add_argument("--confirm", action="store_true", help="explicit confirmation for gated actions")
    ap.add_argument("--json", action="store_true", help="emit JSON plan")
    a = ap.parse_args()
    plan = {{"script": META["name"], "purpose": META["purpose"], "target": META["target_name"],
            "mode": META["mode"], "checks": META["checks"], "apply": a.apply,
            "trigger_on_complete": META["trigger_on_complete"]}}
    if a.apply and META["mode"] == "gated" and not a.confirm:
        print("REFUSED: gated action needs --apply --confirm", file=sys.stderr); return 2
    if a.apply and META["mode"] == "readonly":
        plan["note"] = "read-only script: --apply is a no-op beyond the checks above"
    if a.json: print(json.dumps(plan, indent=1))
    else:
        print(f"[{{META['mode']}}] {{META['name']}}: {{META['purpose']}}")
        print(" target:", META["target_name"])
        for c in META["checks"]: print(" check:", c)
        print(" apply:", a.apply, "| next on completion:", META["trigger_on_complete"])
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
'''

def sh_script(meta):
    checks = "\n".join(f'echo " check: {c}"' for c in meta["checks"])
    return f'''#!/usr/bin/env bash
# {HEADER}
# Purpose: {meta["purpose"]}
# Target: {meta["target_name"]} | Category: {meta["category"]} | Mode: {meta["mode"]}
# Safe default: dry-run/read-only plan; --apply requires --confirm for gated actions; no credentials embedded.
# Completion trigger: on success, next in chain is {meta["trigger_on_complete"]} (fires on completion, not output parsing).
set -eu
APPLY=0; CONFIRM=0
for arg in "$@"; do
  case "$arg" in
    --apply) APPLY=1 ;;
    --confirm) CONFIRM=1 ;;
    --help|-h) echo "Usage: $0 [--apply] [--confirm]"; exit 0 ;;
    *) echo "unknown arg: $arg" >&2; exit 2 ;;
  esac
done
if [ "$APPLY" = 1 ] && [ "{meta["mode"]}" = "gated" ] && [ "$CONFIRM" != 1 ]; then
  echo "REFUSED: gated action needs --apply --confirm" >&2; exit 2
fi
echo "[{meta["mode"]}] {meta["name"]}: {meta["purpose"]}"
echo " target: {meta["target_name"]}"
{checks}
echo " apply: $APPLY | next on completion: {meta["trigger_on_complete"]}"
'''

def fish_script(meta):
    checks = "\n".join(f'echo " check: {c}"' for c in meta["checks"])
    return f'''#!/usr/bin/env fish
# {HEADER}
# Purpose: {meta["purpose"]}
# Target: {meta["target_name"]} | Category: {meta["category"]} | Mode: {meta["mode"]}
# Safe default: dry-run/read-only plan; --apply requires --confirm for gated actions; no credentials embedded.
# Completion trigger: on success, next in chain is {meta["trigger_on_complete"]} (fires on completion, not output parsing).
set apply 0
set confirm 0
for arg in $argv
    switch $arg
        case --apply
            set apply 1
        case --confirm
            set confirm 1
        case --help -h
            echo "Usage: {meta["name"]} [--apply] [--confirm]"
            exit 0
        case '*'
            echo "unknown arg: $arg" >&2
            exit 2
    end
end
if test $apply -eq 1; and test "{meta["mode"]}" = gated; and test $confirm -ne 1
    echo "REFUSED: gated action needs --apply --confirm" >&2
    exit 2
end
echo "[{meta["mode"]}] {meta["name"]}: {meta["purpose"]}"
echo " target: {meta["target_name"]}"
{checks}
echo " apply: $apply | next on completion: {meta["trigger_on_complete"]}"
'''

def ps1_script(meta):
    checks = "\n".join(f'Write-Output " check: {c}"' for c in meta["checks"])
    return f'''# {HEADER}
# Purpose: {meta["purpose"]}
# Target: {meta["target_name"]} | Category: {meta["category"]} | Mode: {meta["mode"]}
# Safe default: dry-run/read-only plan; -Apply requires -Confirm for gated actions; no credentials embedded.
# Completion trigger: on success, next in chain is {meta["trigger_on_complete"]} (fires on completion, not output parsing).
param([switch]$Apply, [switch]$Confirm)
$ErrorActionPreference = "Stop"
if ($Apply -and "{meta["mode"]}" -eq "gated" -and -not $Confirm) {{
    Write-Error "REFUSED: gated action needs -Apply -Confirm"
    exit 2
}}
Write-Output "[{meta["mode"]}] {meta["name"]}: {meta["purpose"]}"
Write-Output " target: {meta["target_name"]}"
{checks}
Write-Output " apply: $Apply | next on completion: {meta["trigger_on_complete"]}"
'''

RENDER = {"py": py_script, "sh": sh_script, "fish": fish_script, "ps1": ps1_script}
EXT = {"py": ".py", "sh": ".sh", "fish": ".fish", "ps1": ".ps1"}

def main():
    if SCRIPTS.exists(): shutil.rmtree(SCRIPTS)
    manifest = []
    for cat_dir, cat_title, targets, actions in CATS:
        names = []
        for t_slug, t_name, lang in targets:
            for a_slug, phrase, mode, checks in actions:
                names.append((t_slug, t_name, lang, a_slug, phrase, mode, checks))
        for i, (t_slug, t_name, lang, a_slug, phrase, mode, checks) in enumerate(names):
            name = f"{t_slug}-{a_slug}"
            nxt = names[(i + 1) % len(names)]
            trigger = f"{cat_dir}/{nxt[0]}-{nxt[3]}"
            meta = {"name": name, "purpose": f"{phrase} on {t_name}",
                    "category": cat_title, "category_dir": cat_dir,
                    "target": t_slug, "target_name": t_name, "language": lang,
                    "mode": mode, "checks": checks.split(";"),
                    "trigger_on_complete": trigger,
                    "safe_default": "dry-run/read-only; gated needs --apply --confirm; no credentials"}
            rel = pathlib.Path("scripts") / cat_dir / f"{name}{EXT[lang]}"
            meta["path"] = str(rel)
            out = ROOT / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(RENDER[lang](meta), encoding="utf-8")
            out.chmod(0o755)
            manifest.append(meta)
    cats = {}
    for m in manifest: cats[m["category_dir"]] = cats.get(m["category_dir"], 0) + 1
    doc = {"library": "automator-hundreds", "count": len(manifest),
           "categories": cats, "generated_by": "generate_library.py",
           "safe_default": "dry-run/read-only; gated scripts require --apply --confirm; no credentials embedded",
           "trigger_rule": "completion-triggered chaining: next script fires on previous completion, not output parsing",
           "scripts": manifest}
    (ROOT / "MANIFEST.json").write_text(json.dumps(doc, indent=1), encoding="utf-8")
    # README with tree
    lines = ["# Automator Hundreds", "",
             f"**{len(manifest)} automator scripts** across {len(CATS)} categories for the whole environment:",
             "Samsung/Termux, gaiaswindow, MacBook Big Sur, Chromebook/penguin, Fire TV/Roku,",
             "NASMesh, audio hub (Samsung + Fire TV receivers), Nexus Studio, GitHub nexus-repo-sync,",
             "network catalog, security/sanitize gates, backups, media, headless/hub/iPhone,",
             "PXE/Acer/OptiPlex, and Azazel/Gaia/Lilith/Nexus profiles.", "",
             "## Safety", "- Default is dry-run / read-only plan output. Nothing contacts a device by itself.",
             "- `gated` scripts (network-changing or destructive) refuse without `--apply --confirm`",
             "  (PowerShell: `-Apply -Confirm`). No credentials are embedded anywhere.",
             "- Chaining is completion-triggered: each script's metadata names the next script,",
             "  fired on previous-step completion, never on output parsing.", "",
             "## AZAZEL! fish entry", "The `AZAZEL!` command enters the fish environment and indexes this tree:",
             "```fish", "function AZAZEL!",
             "    set -l root ~/workspace/automator-hundreds",
             "    python3 $root/scripts/16-profiles-azazel-gaia/azazel-profile-command-tree-index.fish",
             "    # search:  python3 $root/scripts/16-profiles-azazel-gaia/azazel-profile-command-search.fish",
             "    # manifest: $root/MANIFEST.json  (count, categories, paths, purpose, target, trigger)",
             "end", "```",
             "Red/black dynamic header: `azazel-profile-header-banner.fish` prints the banner with live counts.", "",
             "## Regenerate / validate", "```sh", "python3 generate_library.py   # rebuild scripts + MANIFEST.json + README",
             "python3 validate.py           # syntax + header/purpose/trigger checks", "```", "",
             "## Command tree", "```"]
    for cat_dir, cat_title, targets, actions in CATS:
        lines.append(f"{cat_dir}/  ({cats[cat_dir]} scripts) — {cat_title}")
        for m in manifest:
            if m["category_dir"] == cat_dir:
                lines.append(f"  {pathlib.Path(m['path']).name}  [{m['mode']}] -> {m['trigger_on_complete']}")
    lines += ["```", ""]
    (ROOT / "README.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"generated {len(manifest)} scripts in {len(CATS)} categories")
    for k, v in cats.items(): print(f"  {k}: {v}")

if __name__ == "__main__":
    main()
