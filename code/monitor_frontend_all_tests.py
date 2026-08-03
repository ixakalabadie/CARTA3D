#!/usr/bin/env python3

# Script to monitor the performance of processes by name. Made for the frontend part.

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
            # Monitor performance for 200 seconds. From name of the process "chrome.exe" (which is the process name of the browser used by playwright).
            log = performance_by_name("chrome.exe", duration=200, interval=0.5)
            log = pd.DataFrame(data=np.array(log), columns=['Time (s)', 'Tot_CPU (%)', 'Tot_RAM (MB)', 'Tot_GPU (MB)', 'Max_CPU (%)', 'Max_RAM (MB)', 'Max_GPU (MB)', 'Max_GPU_acti (%)'])

            path = f"tests/frontend_log_{r}_{s}_rebin_{n}.csv"
            log.to_csv(path, index=False, mode='x')
            make_plot(log, path)