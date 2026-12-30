"""Every material the sweep looks at, in order: ten real ones, the kinds of vacuum, the four that are out, and the fourteen tricks."""
import importlib
from golden import GOLDEN
KINDS = [importlib.import_module('materials.' + x).MATERIAL for x in ('smooth', 'links_on', 'rows', 'ours', 'readings', 'flashes', 'links', 'strings')]
OUTS = importlib.import_module('materials.outs').MATERIALS
TRICKS = importlib.import_module('materials.tricks').TRICKS
VACUUMS = KINDS + OUTS + TRICKS
