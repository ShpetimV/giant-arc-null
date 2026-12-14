"""Where the scripts read and write. Override with GA_RESULTS / GA_DATA if needed."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.environ.get("GA_RESULTS", os.path.join(HERE, "..", "results"))
DATA = os.environ.get("GA_DATA", os.path.join(HERE, "..", "data"))
FIGS = os.path.join(DATA, "lopez_figs")   # downloaded from arXiv by the fetch scripts, not redistributed

import sys
for _s in (sys.stdout, sys.stderr):   # scripts print Greek letters and symbols; Windows consoles default to cp1252
    try:
        _s.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
