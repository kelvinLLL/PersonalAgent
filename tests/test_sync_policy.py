import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from sync_policy import BEGIN, END, sync  # noqa: E402

POLICY = "# Policy\n\nBe quiet by default.\n"


class SyncPolicyTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.workspace = Path(self._tmp.name)
        self.agents = self.workspace / "AGENTS.md"
        self.policy = self.workspace / "POLICY.md"
        self.policy.write_text(POLICY, encoding="utf-8")

    def tearDown(self):
        self._tmp.cleanup()

    def test_appends_block_when_no_markers(self):
        self.agents.write_text("# Default\n\nKeep notes.\n", encoding="utf-8")

        sync(self.workspace, self.policy)

        text = self.agents.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("# Default\n\nKeep notes.\n"))
        self.assertTrue(text.rstrip("\n").endswith(END))
        self.assertIn(f"{BEGIN}\n{POLICY}{END}", text)

    def test_replaces_only_the_block(self):
        before = "head line\n"
        after = "\ntail line\n"
        self.agents.write_text(
            f"{before}{BEGIN}\nold policy\n{END}{after}", encoding="utf-8"
        )

        sync(self.workspace, self.policy)

        text = self.agents.read_text(encoding="utf-8")
        self.assertEqual(text, f"{before}{BEGIN}\n{POLICY}{END}{after}")

    def test_is_idempotent(self):
        self.agents.write_text("# Default\n", encoding="utf-8")

        sync(self.workspace, self.policy)
        once = self.agents.read_text(encoding="utf-8")
        sync(self.workspace, self.policy)

        self.assertEqual(self.agents.read_text(encoding="utf-8"), once)


if __name__ == "__main__":
    unittest.main()
