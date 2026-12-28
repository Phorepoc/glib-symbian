# Copyright The Phorepoc Authors
# SPDX-License-Identifier: BSD-2-Clause
#
# A program is an .exe: the process runs as uid 0 and stat() never sets the x bits of a file, so G_FILE_TEST_IS_EXECUTABLE was false for every program and
# GDesktopAppInfo refused every .desktop file. The name decides, as in GLib on Windows.
p = "/wk/glib-2.56.4/glib/gfileutils.c"
s = open(p, newline="").read()
if "PHE_EXE" not in s:
    a = "      if (getuid () != 0)\n\treturn TRUE;\n"
    assert s.count(a) == 1
    b = ("      gsize n = strlen (filename); /* PHE_EXE */\n\n"
         "      if (getuid () != 0 || (n > 4 && g_ascii_strcasecmp (filename + n - 4, \".exe\") == 0))\n\treturn TRUE;\n")
    open(p, "w", newline="\n").write(s.replace(a, b))
