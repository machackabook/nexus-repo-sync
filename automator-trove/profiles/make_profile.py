# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""Device configuration profile (.mobileconfig) generator — unsigned,
user installs manually; MDM enrollment only for own/consented devices."""
import plistlib, uuid
def profile(name, wifi_ssid=None):
    payloads=[{"PayloadType":"com.apple.wifi.managed","PayloadIdentifier":f"org.nexus.wifi.{uuid.uuid4()}","PayloadUUID":str(uuid.uuid4()),"PayloadVersion":1,"SSID_STR":wifi_ssid or "ATTPYDrcdd","EncryptionType":"WPA2"}]
    return plistlib.dumps({"PayloadType":"Configuration","PayloadIdentifier":"org.nexus.singularity","PayloadUUID":str(uuid.uuid4()),"PayloadVersion":1,"PayloadDisplayName":name,"PayloadContent":payloads})
