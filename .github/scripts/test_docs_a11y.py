import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import docs_a11y as a11y  # noqa: E402

LONG = "x" * 61
WRAP = '{% code overflow="wrap" %}'


def problems(text, added=None):
    return [(line, msg) for line, msg in a11y.check(text, added)]


class CodeTests(unittest.TestCase):
    def test_limit(self):
        self.assertEqual(problems(f"```\n{'x' * 60}\n```"), [])
        self.assertEqual(problems(f"```\n{LONG}\n```"), [(1, a11y.WRAP_MSG)])

    def test_wrapped_block_passes(self):
        self.assertEqual(problems(f"{WRAP}\n```bash\n{LONG}\n```\n{{% endcode %}}"), [])

    def test_list_indent_is_not_counted(self):
        self.assertEqual(problems(f"1. Run:\n\n   ```\n   {'x' * 60}\n   ```"), [])

    def test_mermaid_is_skipped(self):
        self.assertEqual(problems(f"```mermaid\n{LONG}\n```"), [])

    def test_quote_is_reported_even_when_wrapped(self):
        self.assertEqual(problems(f"> {WRAP}\n> ```\n> {LONG}\n> ```\n> {{% endcode %}}"), [(2, a11y.QUOTE_MSG)])

    def test_pre(self):
        self.assertEqual(problems(f"<pre><code>a\n{LONG}</code></pre>"), [(1, a11y.WRAP_MSG)])
        self.assertEqual(problems(f'<pre data-overflow="wrap"><code>{LONG}</code></pre>'), [])

    def test_only_touched_blocks(self):
        text = f"```\n{LONG}\n```\n\n```\n{LONG}\n```"
        self.assertEqual(problems(text, {6}), [(5, a11y.WRAP_MSG)])
        self.assertEqual(problems(text, {4}), [])


class WrapTests(unittest.TestCase):
    def fixed(self, text, want, added=None):
        got, n = a11y.wrap_code(text, added)
        self.assertEqual(got, want)
        self.assertEqual(n, 1)
        self.assertEqual(a11y.wrap_code(got), (got, 0))
        self.assertEqual(problems(got), [])

    def test_plain(self):
        self.fixed(f"a\n\n```sh\n{LONG}\n```\nb", f"a\n\n{WRAP}\n```sh\n{LONG}\n```\n{{% endcode %}}\nb")

    def test_indented_and_crlf(self):
        self.fixed(f"1. a\r\n\r\n   ```\r\n   {LONG}\r\n   ```\r\n",
                   f"1. a\r\n\r\n   {WRAP}\r\n   ```\r\n   {LONG}\r\n   ```\r\n   {{% endcode %}}\r\n")

    def test_existing_tag_keeps_title(self):
        self.fixed(f'{{% code title="a.js" %}}\n```\n{LONG}\n```\n{{% endcode %}}',
                   f'{{% code overflow="wrap" title="a.js" %}}\n```\n{LONG}\n```\n{{% endcode %}}')

    def test_needs_a_person(self):
        for text in (f"> ```\n> {LONG}\n> ```", f"- ```\n  {LONG}\n  ```", f"```\n{LONG}"):
            self.assertEqual(a11y.wrap_code(text), (text, 0))
            self.assertEqual(len(problems(text)), 1)

    def test_untouched_block_is_left(self):
        text = f"```\n{LONG}\n```\nnew"
        self.assertEqual(a11y.wrap_code(text, {4}), (text, 0))


class PageTests(unittest.TestCase):
    def test_links(self):
        for bad in ("[ ](a.md)", "[](a.md)", "[![](i.png)](a.md)", '<a href="a.md"></a>',
                    '<a href="a.md"><img src="i.png" alt=""></a>'):
            self.assertEqual(problems(bad), [(1, a11y.LINK_MSG)], bad)
        for good in ("[a](a.md)", "[`a`](a.md)", "- [ ] (todo)", "![](i.png)", "[![x](i.png)](a.md)",
                     '<a href="a.md"><strong>A</strong></a>', '<a href="a.md"><img src="i.png" alt="A"></a>',
                     '## T <a href="#t" id="t"></a>'):
            self.assertEqual(problems(good), [], good)

    def test_cards(self):
        self.assertEqual(problems('<table data-view="cards"><thead><tr><th data-card-target></th></tr></thead></table>'),
                         [(1, a11y.CARD_MSG)])

    def test_summary(self):
        self.assertEqual(problems("<details>\n<summary>See [x](y.md)</summary>\n</details>"), [(2, a11y.SUMMARY_MSG)])
        self.assertEqual(problems("<details>\n<summary>Plain</summary>\n[x](y.md)\n</details>"), [])

    def test_table_widths(self):
        def table(*cols):
            return "<table><thead><tr>" + "".join(f"<th{c}>h</th>" for c in cols) + "</tr></thead></table>"
        self.assertEqual(problems(table(' width="300"', ' width="200"')), [])
        self.assertEqual(problems(table("", "", "", "", "", "", "")), [])
        self.assertEqual(problems(table(' width="300"', ' width="200" data-hidden', ' width="200"')), [])
        self.assertEqual(len(problems(table(' width="300"', ' width="200"', ""))), 1)

    def test_videos(self):
        video = '{% embed url="https://www.youtube.com/watch?v=1" %}'
        self.assertEqual(problems(f"# Title\n\n{video}"), [(3, a11y.VIDEO_MSG)])
        self.assertEqual(problems(f"# Title\n\nThis video shows setup.\n\n{video}"), [])
        self.assertEqual(problems(f"# Title\n\n{video}\nSetup video\n{{% endembed %}}"), [])
        self.assertEqual(problems('# Title\n\n{% embed url="https://github.com/a/b" %}'), [])

    def test_code_and_comments_are_ignored(self):
        self.assertEqual(problems("```html\n[ ](a.md) data-card-target\n```\n`[ ](a.md)`\n<!-- [ ](a.md)\n -->"), [])

    def test_line_numbers_after_code(self):
        self.assertEqual(problems("```\na\nb\n```\n<!-- a\nb -->\n[ ](a.md)"), [(7, a11y.LINK_MSG)])


class DiffTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.docs = pathlib.Path(self.tmp.name)
        self.git("init", "-q")
        (self.docs / "a.md").write_text(f"```\n{LONG}\n```\nold\n[ ](old.md)\n")
        (self.docs / "gone.md").write_text("[ ](a.md)\n")
        self.commit()

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *args):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false",
                        *args], cwd=self.docs, check=True, capture_output=True)

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "x")

    def test_new_lines(self):
        (self.docs / "a.md").write_text(f"```\n{LONG}\n```\n++ b/x.md\nold\n[ ](old.md)\n")
        (self.docs / "gone.md").unlink()
        (self.docs / "naïve page.md").write_text("[ ](a.md)\n")
        (self.docs / ".claude").mkdir()
        (self.docs / ".claude" / "x.md").write_text("[ ](a.md)\n")
        self.git("add", "-A")
        self.assertEqual(a11y.new_lines(self.docs, "--cached"), {"a.md": {4}, "naïve page.md": {1}})

    def cli(self, *args, **env):
        return subprocess.run([sys.executable, "-I", a11y.__file__, *args], cwd=self.docs, text=True,
                              capture_output=True, env={"PATH": os.environ["PATH"], **env})

    def test_cli_reports_only_new_problems(self):
        (self.docs / "b,c.md").write_text("\n[ ](a.md)\n")
        self.commit()
        summary = self.docs / "summary.txt"
        r = self.cli("--base", "HEAD^1", GITHUB_ACTIONS="true", GITHUB_STEP_SUMMARY=str(summary))
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertIn("::error file=b%2Cc.md,line=2,title=Accessibility::", r.stdout)
        self.assertEqual(r.stdout.count("::error"), 1)
        self.assertIn("`b,c.md` line 2", summary.read_text())

    def test_cli_passes_clean_change(self):
        (self.docs / "b.md").write_text("Hello\n")
        self.commit()
        self.assertEqual(self.cli("--base", "HEAD^1").returncode, 0)


if __name__ == "__main__":
    unittest.main()
