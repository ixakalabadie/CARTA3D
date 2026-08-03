#!/usr/bin/env python3

# Several funtions to be used in the performance monitoring scripts. These functions are designed to monitor CPU, RAM, and GPU usage of processes.

import subprocess
import psutil
import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
plt.style.use('tableau-colorblind10')
from pynvml import *
from collections import defaultdict

def monitor_processes(procs, gpu=True):
    total_cpu = total_ram = total_gpu = 0.0
    max_cpu = max_ram = max_gpu = max_gpu_acti = 0.0
    for p in procs:
        try:
            mem = p.memory_info().rss / 1024 ** 2  # in MB
            cpu = p.cpu_percent()  # in %
            total_ram += mem
            total_cpu += cpu
            if mem > max_ram: max_ram = mem
            if cpu > max_cpu: max_cpu = cpu
            if gpu:
                gpu, gpu_acti = get_gpu_memory_by_pid(p.pid)
                if gpu > max_gpu: max_gpu = gpu
                if gpu_acti > max_gpu_acti: max_gpu_acti = gpu_acti
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
    
    return total_cpu, total_ram, total_gpu, max_cpu, max_ram, max_gpu, max_gpu_acti

def find_processes_by_name(name):
    return [p for p in psutil.process_iter(['pid', 'name']) if p.info['name'] == name]

def performance_by_name(name, duration=10, interval=0):
    log = []

    print(f"Monitoring {len(procs)} instance(s) of '{name}' for {duration} seconds...\n")
    print(f"{'Time (s)':<10} {'name':<12} {'CPU (%)':<8} {'RAM (MB)':<10} {'GPU Mem (MB)':<13}")

    start_time = time.time()
    while time.time() - start_time < duration:
        procs = find_processes_by_name(name)
        total_cpu = total_ram = total_gpu = 0.0
        max_cpu = max_ram = max_gpu = max_gpu_acti = 0.0
        if len(procs) > 0:
            vals = monitor_processes(procs, gpu=True)
            log.append([(time.time() - start_time), *vals])
        else:
            log.append([(time.time() - start_time), 0, 0, 0, 0, 0, 0, 0])
            time.sleep(0.01)  
        
        print(f"{(time.time() - start_time):<10f} {"chrome.exe":<12} {total_cpu:<8.2f} {total_ram:<10.2f} {total_gpu:<13.2f}")
        if interval > 0.0001: time.sleep(interval)
    return log

def performance_from_parent(parent, duration=10, interval=0):
    log = []

    start_time = time.time()
    while time.time() - start_time < duration:
        children = parent.children(recursive=True)
        all_procs = [parent] + children

        vals = monitor_processes(all_procs, gpu=True)

        log.append([(time.time() - start_time), *vals])

        if interval > 0.0001: time.sleep(interval)

    return log

def get_gpu_memory_by_pid(pid):
    used_gpu_mem = 0
    gpu_acti = 0
    try:
        nvmlInit()
        device_count = nvmlDeviceGetCount()

        # I only have one nvidia GPU, it doesn't detect intel
        for i in range(device_count):
            handle = nvmlDeviceGetHandleByIndex(i)
            try:
                procs = nvmlDeviceGetComputeRunningProcesses(handle)
                # Always get overall GPU utilization for this card
                util_rates = nvmlDeviceGetUtilizationRates(handle)
                gpu_acti = util_rates.gpu
                for proc in procs:
                    if proc.pid == pid:
                        used_gpu_mem += proc.usedGpuMemory or 0
            except NVMLError_NotSupported:
                pass
        nvmlShutdown()
    except NVMLError as e:
        print(f"NVML Error: {str(e)}")
    return used_gpu_mem / 1024 ** 2 , gpu_acti # MB, %

def make_plot(log, path):
    """
    Make a plot of the performance log.

    Parameters:
    -----------

    log : list
        A list of performance log entries, where each entry is a list containing:
        [time, total_cpu, total_ram, total_gpu, max_cpu, max_ram, max_gpu, max_gpu_acti].
    path : str
        The path to the file where the plot will be saved. The filename will be derived from this path.
    """
    try:
        i = np.where(log['Tot_CPU (%)'] > 0)[0]
        offset = log['Time (s)'][i[0]]
    except:
        offset = 0.0
    
    fig, ax = plt.subplots(ncols=3, figsize=(20,6))
    ax[0].plot(log['Time (s)']-offset, log['Tot_CPU (%)'], label='Total')
    ax[0].set_ylabel('CPU usage (%)')
    ax[0].set_xlabel('Time (s)')
    ax[0].legend()
    ax[1].plot(log['Time (s)']-offset, log['Tot_RAM (MB)'], label='Total')
    ax[1].set_ylabel('RAM usage (MB)')
    ax[1].set_xlabel('Time (s)')
    ax[1].legend()
    ax[2].plot(log['Time (s)']-offset, log['Max_GPU_acti (%)'], label='Max.')
    ax[2].set_ylabel('GPU activity (%)')
    ax[2].set_xlabel('Time (s)')
    ax[2].axhline(100, linestyle='dashed', color='k')
    fig.savefig(f'{path.split(".")[0]}', dpi=300)
    plt.close()
