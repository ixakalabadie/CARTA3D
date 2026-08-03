#!/usr/bin/env python3

# Script to monitor the performance of processes by parent process. Made for the backend part.

import subprocess
import psutil
import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
plt.style.use('tableau-colorblind10')
from pynvml import *
from collections import defaultdict

from functions import *

regions = ['region0', 'region1', 'region2', 'region3','region4', 'region5']
spectral = ['spec0', 'spec1', 'spec2', 'spec3', 'spec4', 'spec5']
rebin = [ '5_3', '8_4', '12_6']

for r in regions:
    for s in spectral:
        for n in rebin:
            # Command to run playwright test within anaconda prompt and carta_3d environment. Modify as required for your system.
            cmd = (
                'cmd.exe /C '
                '"C:\\Users\\ixaka\\miniconda3\\Scripts\\activate.bat carta_3d && '
                'cd C:\\Users\\ixaka\\Documents\\CARTA\\performance_test && '
                f'npx playwright test tests/{r}_{s}_rebin_{n}.spec.ts --headed"'
            )

            # Run carta
            process = subprocess.Popen(["carta-backend/build/carta_backend", "--frontend_folder", "carta-frontend/build", "--debug_no_auth"])
            parent = psutil.Process(process.pid)
            # Run playwright test
            subprocess.Popen(cmd, shell=True)
            # Monitor performance for 200 seconds. From the parent process of carta-backend.
            log = performance_from_parent(parent, duration = 200)
            process.kill()

            # Save the log to a CSV file and generate plots
            log = pd.DataFrame(data=np.array(log), columns=['Time (s)', 'Tot_CPU (%)', 'Tot_RAM (MB)', 'Tot_GPU (MB)', 'Max_CPU (%)', 'Max_RAM (MB)', 'Max_GPU (MB)', 'Max_GPU_acti (%)'])
            path = f"tests/backend_log_{r}_{s}_rebin_{n}.csv"
            log.to_csv(path, index=False, mode='x')
            make_plot(log, path)