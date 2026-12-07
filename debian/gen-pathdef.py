#!/usr/bin/python3
# SPDX-License-Identifier: BSD-2-Clause
# Copyright (c) 2026 The Blueberry Pie OS Authors

import argparse
import json
from pathlib import Path
import re

parser = argparse.ArgumentParser(description="Write Vim build metadata.")
parser.add_argument("output", type=Path)
for name in ("tree", "source", "objects", "sysroot", "cflags", "lflags"):
    parser.add_argument("--" + name, required=True)
args = parser.parse_args()

paths = {
    args.tree: "/usr/src/pie",
    args.source: "/usr/src/pie/src",
    args.objects: "/usr/src/pie/obj",
    args.sysroot: "/usr/src/pie/sdk",
}
pattern = re.compile("|".join(re.escape(p) for p in sorted(paths, key=len, reverse=True)))

values = {
    "default_vim_dir": "/usr/share/vim",
    "default_vimruntime_dir": "",
    "all_cflags": pattern.sub(lambda m: paths[m[0]], args.cflags),
    "all_lflags": pattern.sub(lambda m: paths[m[0]], args.lflags),
    "compiled_user": "PIE",
    "compiled_sys": "",
}
lines = [
    "/* SPDX-License-Identifier: BSD-2-Clause */",
    "/* Copyright (c) 2026 The Blueberry Pie OS Authors */",
    '#include "vim.h"',
]
lines.extend(f"char_u *{name} = (char_u *){json.dumps(value)};" for name, value in values.items())
args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
