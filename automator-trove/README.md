# Automator Trove — launch point for the entire environment
Nexus Studio + Automator + Script Editor + Siri + Time Machine, functions as
modules. Studio launches; triggers fire on previous-step completion.
## Trove of linked command structures (trove.json)
boot-sequence, macbook-configure, nasmesh-mount, audio-satellite-up,
sentinel-backup, new-device-enroll, camera-node-up, defensive-sweep,
windows-leg, beta-readiness. Each: trigger, steps, completion events, rollback.
## Function sources cataloged (hash only, binaries unused)
Audio MIDI Setup 3.5 (aggregate devices, MIDI routing -> midi.py),
Bluetooth File Exchange 8.0.5 (OBEX send/receive -> bt_exchange.py),
Boot Camp Assistant 6.1.0 (dual-boot partition plan -> bootcamp_plan.md,
OptiPlex/Windows leg), Script Editor 2.11 (AppleScript templates in
applescript/), Automator 2.10, Siri 1.0, Time Machine 1.3.
## Sentinel host
One node hosts the automation copy: config + trove + snapshots mirrored to
NASMesh and Google Drive instance folder (copy-only), Merkle-verified.
## Identity convergence
One username prefix, provider suffix alternates (@gmail/@outlook/@icloud/
@github). Tokens never merge — each provider OAuth stays separate; the
omniwrapp endpoint brokers calls, never collects credentials.
## Email
@nexus / @cryptic handlers need a domain + MX/SPF/DKIM; design in email.md.
## Public beta gate
beta-readiness trove: consent, privacy, uninstaller, no other people's
devices enrolled, defensive-only monitoring of own network.
