# -*- coding: utf-8 -*-
"""交付自检统一入口：等价于 python tools/validate_spec.py（保留 verify.py 这个别名）。

  python tools/verify.py
"""
import sys

from validate_spec import main

if __name__ == "__main__":
    sys.exit(main())
