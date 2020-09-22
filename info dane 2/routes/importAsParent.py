"""
Este archivo permite importar desde el paquete actual como en el paquete padre,
a los archivos que lo importen.

@author Stiven Muñoz Murillo
@version 31/05/2020
"""

import sys
from pathlib import Path  # If you haven't already done so
file = Path(__file__).resolve()
parent, root = file.parent, file.parents[1]
sys.path.append(str(root))

# Additionally remove the current file's directory from sys.path
try:
    sys.path.remove(str(parent))
except ValueError:
    pass  # Already removed
