"""Load the corpus's net builder and whole-number operators as they stand, without running the
package's top-level start-up files (which need a library that is not on this machine)."""
import sys, types
SRC = "/home/user/ave-core/src"
for name, sub in (("ave", "ave"), ("ave.core", "ave/core"), ("ave.topological", "ave/topological")):
    m = types.ModuleType(name); m.__path__ = [f"{SRC}/{sub}"]; sys.modules[name] = m
from ave.topological.srs_dec import build_srs_dec  # noqa: E402
from ave.core.chiral_lattice import build_srs_net   # noqa: E402
