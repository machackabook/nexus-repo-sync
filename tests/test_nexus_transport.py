import unittest
from nexus_transport import TransportError, content_digest, validate_envelope

def envelope(content=None):
    value = {"schema": "nexus.engram.v1", "engram_id": "test-20261215-001",
             "class": "SOURCE", "source_identity": "GitHub connector",
             "source_location": "machackabook/Nexus_Core:gaia/nexus/bridge.py",
             "observed_at": "2026-12-15T11:00:00Z",
             "content": content if content is not None else {"finding": "source file retrieved"},
             "content_hash": "", "provenance": "DIRECT_RETRIEVAL",
             "sensitivity": "PUBLIC", "status": "QUARANTINED", "related_engram_ids": []}
    value["content_hash"] = content_digest(value["content"])
    return value

class TransportValidationTests(unittest.TestCase):
    def test_valid_public_envelope(self):
        value = envelope()
        self.assertEqual(validate_envelope(value)["engram_id"], value["engram_id"])
    def test_rejects_hash_mismatch(self):
        value = envelope(); value["content_hash"] = "0" * 64
        with self.assertRaises(TransportError): validate_envelope(value)
    def test_rejects_private_content(self):
        value = envelope(); value["sensitivity"] = "PRIVATE"
        with self.assertRaises(TransportError): validate_envelope(value)
    def test_rejects_unreviewed_promotion(self):
        value = envelope(); value["status"] = "CANONICAL"
        with self.assertRaises(TransportError): validate_envelope(value)
    def test_rejects_credential_shaped_content(self):
        value = envelope({"note": "token ghp_abcdefghijklmnopqrstuvwxyz123456"})
        with self.assertRaises(TransportError): validate_envelope(value)
    def test_rejects_non_string_class(self):
        value = envelope(); value["class"] = []
        with self.assertRaises(TransportError): validate_envelope(value)
    def test_rejects_non_string_sensitivity(self):
        value = envelope(); value["sensitivity"] = []
        with self.assertRaises(TransportError): validate_envelope(value)
    def test_digest_is_deterministic(self):
        self.assertEqual(content_digest({"b": 2, "a": 1}), content_digest({"a": 1, "b": 2}))

if __name__ == "__main__":
    unittest.main()
