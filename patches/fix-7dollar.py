#!/usr/bin/env python3
"""Inline the 7Dollar theme's shared model() helper into its templates.

Upstream ships the helper as a local ucode module ``ucode/7dollar.uc``, referenced
from the templates via ``import { model } from 'luci.7dollar'``. During the OpenWrt
packaging stage the host ucode compiler cannot resolve that file module, failing
with ``Unable to resolve path for module 'luci.7dollar'``. The helper is only eight
lines, so inline it into the two templates and drop the ``.uc`` module, making the
templates self-contained.
"""
import pathlib
import sys

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(".")

MODEL_FN = r"""const boardModel = (board) => {
	const m = board?.model;
	if (m && !match(m, /default string|to be filled|o\.e\.m|system product name|not (specified|applicable)/i))
		return m;
	return trim(replace(replace(board?.system ?? '', /\((R|TM)\)|\bCPU\b|@.*$/g, ''), /\s+/g, ' '))
		|| board?.release?.distribution || 'OpenWrt';
};"""


def patch(rel, old, new_name):
    path = ROOT / rel
    text = path.read_text()
    if old not in text:
        sys.exit(f"ERROR: import line not found in {rel}")
    fn = MODEL_FN.replace("boardModel", new_name)
    text = text.replace(old, "\n" + fn + "\n")
    path.write_text(text)


patch(
    "ucode/template/themes/7dollar/header.ut",
    "\timport { model as boardModel } from 'luci.7dollar';\n",
    "boardModel",
)
patch(
    "ucode/template/themes/7dollar/sysauth.ut",
    "\timport { model } from 'luci.7dollar';\n",
    "model",
)

uc = ROOT / "ucode/7dollar.uc"
uc.unlink(missing_ok=True)
print("7dollar templates inlined; local ucode module removed")
