import wmi

def zjisti_gpu_info():
    w = wmi.WMI()
    gpu_list = []
    for gpu in w.Win32_VideoController():
        gpu_list.append(gpu.Name)
    return gpu_list

for gpu in zjisti_gpu_info():
    print(gpu)
