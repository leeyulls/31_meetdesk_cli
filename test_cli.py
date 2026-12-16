import tempfile
import unittest
from pathlib import Path

import meetdesk_cli


class TestMeetDeskCLI(unittest.TestCase):
    def test_parse_and_cp949(self) -> None:
        sample = "- Weekly sync\n[DECISION] Ship Friday @Alex\n[ACTION] Send quote @이서연\n"
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "notes.txt"
            p.write_bytes(sample.encode("cp949"))
            text = meetdesk_cli.decode_file(p)
            res = meetdesk_cli.parse_notes(text)
            self.assertEqual(len(res["notes"]), 1)
            self.assertEqual(res["decisions"][0]["owner"], "Alex")
            self.assertEqual(res["actions"][0]["owner"], "이서연")
            md = meetdesk_cli.to_markdown(res)
            self.assertIn("- [ ] Send quote (@이서연)", md)


if __name__ == "__main__":
    unittest.main()
