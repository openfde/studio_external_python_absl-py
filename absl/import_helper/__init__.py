# Import logging may fail due to Soong path policy, so import this helper simply move Soong paths to the end.

import sys
soong_path = []
for path in sys.path:
  if 'Soong' in path:
    sys.path.remove(path)
    soong_path.append(path)
sys.path += soong_path