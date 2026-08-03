#!/usr/bin/env python3

# This script generates test files for different combinations of regions, spectral ranges, and rebinning parameters.
# It is based on the example test file "example_test.spec.ts" located in the "tests" folder and replaces placeholders with specific values for each combination.

import os
from pathlib import Path

# Regions corresponding to subcubes with (4000x4000), (3605.551x3605.551), (3162.278x3162.278), (2645.751x2645.751), (2000x2000), (1000x1000) pixels from the original 4000x4000 image.
REGION_XY_VALUES = [
    (153, 0),
    (171.046, 18.736),
    (191.326, 39.792),
    (214.957, 64.327),
    (244.5, 95.0),
    (290.25, 142.5)
]
 
# Spectral range corresponding to subcubes with 2000, 1623, 1250, 874, 502, 125 channels from the original 2000 channel spectral range.
SPEC_VALUES = [
    -6209416.5029,
    -4965416.5029,
    -3742416.5029,
    -2495416.5029,
    -1269416.5029,
    -30416.502900018
]

# Rebin parameters to create subcubes of the same total number of voxels with different regions and spectral ranges.
REBIN_VALUES = [
    (5, 3),
    (8, 4),
    (12, 6)
]

example = "tests/example_test.spec.ts"

for i, (x, y) in enumerate(REGION_XY_VALUES):
    for j, spec in enumerate(SPEC_VALUES):
        for k, (r1, r2) in enumerate(REBIN_VALUES):
            title = f"region{i}_spec{j}_rebin_{r1}_{r2}"

            with open(example, "r") as f:
                content = f.read()

                content = content.replace("example_test", title)

                content = content.replace("X1", str(x))
                content = content.replace("Y1", str(y))
                content = content.replace("S1", str(spec))
                content = content.replace("R1", str(r1))
                content = content.replace("R2", str(r2))
            
            with open(f"tests/{title}.spec.ts", 'w') as f:
                f.write(content)
