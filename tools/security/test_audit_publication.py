import unittest

from audit_publication import categories, inspect


class PublicationTests(unittest.TestCase):
    def test_findings_omit_values(self):
        cases = {
            "credential": "gh" + "p_" + "Z" * 36,
            "credential-assignment": "pass" + "word = fictitious-value",
            "ip-address": "https://" + ".".join(("10", "9", "8", "7")),
            "private-infrastructure": "https://machine." + "internal",
            "personal-path": "C:" + "/Users/" + "Fictitious/path",
            "device-address": ":".join(["ab"] * 6),
        }
        for category, value in cases.items():
            with self.subTest(category=category):
                self.assertIn(("test.txt", 1, category),
                              list(inspect("test.txt", value.encode())))

    def test_ipv6_and_placeholders(self):
        self.assertIn("ip-address", set(categories("https://[fd00" + ":" + ":abcd]/")))
        self.assertEqual(set(categories("2001:db8::10 192.0.2.10 versión " + "8.4.0.0")), set())
        self.assertEqual(set(categories("api_token = API_TOKEN")), set())

    def test_sensitive_path_and_binary(self):
        self.assertEqual(list(inspect("capture.pcap", b"")), [("capture.pcap", 0, "sensitive-path")])
        self.assertEqual(list(inspect("data.txt", b"\x00")), [("data.txt", 0, "binary-or-encoding")])


if __name__ == "__main__":
    unittest.main()
