# glib-symbian

GLib 2.56.4 for [Phorepoc OS](https://github.com/Phorepoc): the C library that GTK, D-Bus and Hildon programs build on. It is a package for the 32-bit and the 64-bit PC and is not part of any Phorepoc OS image.

| Library | File |
|---|---|
| GLib | `pheglib.dll` |
| GObject, with libffi 3.4.6 | `phegobject.dll` |
| GModule | `phegmodule.dll` |
| GThread | `phegthread.dll` |
| GIO | `phegio.dll` |

The files have names of their own, so the older GLib of the system stays as it is. The upstream sources are downloaded at the versions in `recipes/pins.sh`, checked against their SHA-256, and are not copied into this repository.

## Using it

Programs link the DLLs through the import libraries of the build. These points differ from GLib on Linux:

- **Paths** can start with a drive letter: `c:/data/x` is an absolute path.
- **Programs** are files that end in `.exe`. `g_spawn` starts them with `posix_spawn`; there is no `fork`, so a child setup function is not called.
- **File monitors** use the change notification of the file server.

### Modules

`g_module_open` loads a DLL by name, and `g_module_symbol` finds its functions:

- `path/to/foo.so`, `foo.dll` and `foo` all mean the DLL `foo.dll`. The loader looks in `\sys\bin` of every drive, so the folder does not count.
- DLLs export by number. A DLL that is opened as a module needs a table of its names, `\resource\gmodule\<name>.sym` on any drive: text, one `name number` for each line. `recipes/gen_symtab.py <dll>.def <name>.sym` writes it.
- The DLL needs at least the capabilities of the program that loads it.
- `g_module_open (NULL)` works, but finds no symbols of the program itself.

## Building

The build runs in a container of the [toolchain](https://github.com/Phorepoc/toolchain), `ghcr.io/phorepoc/web`. The host needs Docker and `phe` from the [pdk](https://github.com/Phorepoc/pdk). Architectures are `x32` (the 32-bit PC) and `x64` (the 64-bit PC); a build tree is for one of them.

1. Clone the repositories next to each other:

   ```sh
   for r in pdk core cxxrt glib-symbian; do
     git clone https://github.com/Phorepoc/$r
   done
   ```

2. Say what is built, and in which container:

   ```sh
   export PHOREPOC_IMAGE=ghcr.io/phorepoc/web PHOREPOC_ARCH=x32
   PHOREPOC_ADAPTATIONS=
   for r in cxxrt glib-symbian; do
     PHOREPOC_ADAPTATIONS=$PHOREPOC_ADAPTATIONS${PHOREPOC_ADAPTATIONS:+:}$PWD/$r
   done
   export PHOREPOC_ADAPTATIONS
   . glib-symbian/package.conf
   ```

3. Get the source of the platform, and generate its headers:

   ```sh
   phe source fetch
   phe source export -a
   phe source mbg -a
   ```

4. Build the archives, then the components, then the package:

   ```sh
   phe image recipe prebuild
   phe component resources $COMPONENTS_x32
   phe component build -arch x32 $COMPONENTS_x32
   phe image recipe sis
   ```

The package is `build/sis/glib-symbian-x32.sis`. For the 64-bit PC, use `x64` in steps 2 and 4.

The exports of the DLLs are frozen: `recipes/gen_defs.py` adds new names at the end of a `.def` file and never changes a number that is there.

## Testing

The test programs are components as well. They are built like the DLLs and write their results to the system log:

| Program | What it tests |
|---|---|
| `phegiotest` | file monitors and the compression converters of GIO |
| `phegmoduletest` | modules, with `phegmoduleplugin.dll` as the module |
| `pheglibtest` of [gtk-symbian](https://github.com/Phorepoc/gtk-symbian) | GLib's own test programs and the libraries of gtk-symbian |

## Installing and updating

Open the `.sis` file in File Manager, or install the package from the Catalogue. A newer version is installed over the old one. The packages of gtk-symbian, dbus-symbian and hildon-ui need this one first.

## Folders

| Folder | What |
|---|---|
| `os/src/` | the DLLs, their `.def` files and the test programs |
| `overlay/` | the parts of GLib that are written for this system |
| `recipes/` | versions, download, patches, build, package |
| `registry/` | the components for the build tools |

## Licence

Phorepoc's files are BSD-2-Clause ([LICENSE](LICENSE)). GLib is LGPL-2.1-or-later and libffi is MIT. [NOTICE](NOTICE) names every part, [LICENSES](LICENSES) has the texts, and [SOURCE-OFFER.txt](SOURCE-OFFER.txt) says where the source of a package is. Every library is a DLL of its own that can be replaced.
