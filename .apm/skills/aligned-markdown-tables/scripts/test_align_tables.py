"""Regression scenarios for the Markdown table formatter."""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


SCRIPT = Path(__file__).with_name("align-tables.py")


def align_markdown(source: str) -> str:
    """Run the formatter on a real Markdown file and return its contents."""
    with TemporaryDirectory() as directory:
        document = Path(directory) / "example.md"
        document.write_text(source, encoding="utf-8")

        subprocess.run(
            [sys.executable, str(SCRIPT), str(document)],
            check=True,
            capture_output=True,
            text=True,
        )

        return document.read_text(encoding="utf-8")


class AlignTablesTest(unittest.TestCase):
    def test_list_item_fence_preserves_literal_table(self):
        literal = "- ~~~md\n  | A | B |\n  | --- | --- |\n    ~~~\n"
        table = "| Heading |\n| --- |\n"
        self.assertEqual(align_markdown(literal + table), literal + "| Heading |\n| ------- |\n")

    def test_width_cap_leaves_final_column_trimmed(self):
        prose = "x" * 81
        source = f"| Name | B |\n| :--: | --------: |\n| longer name | {prose} |\n| c | {prose} |\n"
        expected = (
            "| Name        | B |\n"
            "| :---------: | ---: |\n"
            f"| longer name | {prose} |\n"
            f"| c           | {prose} |\n"
        )
        self.assertEqual(align_markdown(source), expected)
        self.assertEqual(align_markdown(expected), expected)

    def test_escaped_pipe_stays_in_its_cell(self):
        source = (
            "| Name | Value |\n"
            "| --- | --- |\n"
            "| a \\| b | x |\n"
            "| c | longer |\n"
        )
        expected = (
            "| Name   | Value  |\n"
            "| ------ | ------ |\n"
            "| a \\| b | x      |\n"
            "| c      | longer |\n"
        )

        self.assertEqual(align_markdown(source), expected)
        self.assertEqual(align_markdown(expected), expected)

    def test_alignment_colons_fit_padded_columns(self):
        source = "| A | B | Size |\n| :- | :-: | -: |\n| x | y | longer |\n"
        expected = (
            "| A    | B     | Size   |\n"
            "| :--- | :---: | -----: |\n"
            "| x    | y     | longer |\n"
        )
        self.assertEqual(align_markdown(source), expected)
        self.assertEqual(align_markdown(expected), expected)

    def test_tilde_fence_keeps_table_like_text_literal(self):
        source = (
            "~~~~md\n"
            "| A | B |\n"
            "| --- | --- |\n"
            "| x | longer |\n"
            "~~~\n"
            "~~~~\n"
            "| A | B |\n"
            "| --- | --- |\n"
            "| x | longer |\n"
        )
        expected = (
            "~~~~md\n"
            "| A | B |\n"
            "| --- | --- |\n"
            "| x | longer |\n"
            "~~~\n"
            "~~~~\n"
            "| A   | B |\n"
            "| --- | --- |\n"
            "| x   | longer |\n"
        )

        self.assertEqual(align_markdown(source), expected)

    def test_nested_fence_keeps_indented_table_like_text_literal(self):
        source = (
            "- Outer\n"
            "  - Inner\n"
            "\n"
            "    ~~~md\n"
            "    | A | B |\n"
            "    | --- | --- |\n"
            "    | x | longer |\n"
            "    ~~~\n"
            "\n"
            "| A | B |\n"
            "| --- | --- |\n"
            "| x | longer |\n"
        )
        expected = (
            "- Outer\n"
            "  - Inner\n"
            "\n"
            "    ~~~md\n"
            "    | A | B |\n"
            "    | --- | --- |\n"
            "    | x | longer |\n"
            "    ~~~\n"
            "\n"
            "| A   | B |\n"
            "| --- | --- |\n"
            "| x   | longer |\n"
        )

        self.assertEqual(align_markdown(source), expected)


if __name__ == "__main__":
    unittest.main()
