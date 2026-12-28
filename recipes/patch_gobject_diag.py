#!/usr/bin/env python3
# Copyright The Phorepoc Authors
# SPDX-License-Identifier: BSD-2-Clause
# patch_gobject_diag.py -- in the build container: GObject 2.56.4 gobject.c, idempotent. Name the type (and the class flags) when
# g_object_new_internal finds no notify queue, right before its g_assert (nqueue != NULL).
import re

p = "/wk/glib-2.56.4/gobject/gobject.c"
s = open(p, newline="").read()
if "PHE nqueue" not in s:
    msg = ('if (nqueue == NULL) g_printerr ("PHE nqueue NULL: type=%s class=%p flags=%x qdata=%p refcount=%u\\n", '
           'g_type_name (class->g_type_class.g_type), (void *) class, (unsigned) class->flags, (void *) object->qdata, (unsigned) object->ref_count);\n      ')
    s = s.replace("      g_assert (nqueue != NULL);", "      " + msg + "g_assert (nqueue != NULL);", 1)

# A source tree of an older recipe has two traces for every new object: they are taken out.
s = re.sub(r'^ *if \(strncmp \([^\n]*g_printerr \("PHE (?:init|queue removed|queue created|new)[^\n]*\n', "", s, flags=re.M)
open(p, "w", newline="\n").write(s)
