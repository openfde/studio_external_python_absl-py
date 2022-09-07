# Copyright 2022 The Abseil Authors.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# Soong python build policy makes libs prior to built-in in sys.path, so `logging` can never be loaded because it found absl/logging before it.
# `import absl.import_helper` simply moves down these soong packages.
import sys

soong_path = []
for path in sys.path:
  if 'Soong' in path:
    sys.path.remove(path)
    soong_path.append(path)
sys.path += soong_path
