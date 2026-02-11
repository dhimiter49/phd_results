import os
import sys
import csv
from pathlib import Path
import numpy as np


np.set_printoptions(precision=2)
exp_names = sys.argv[1:]
if len(exp_names) == 1 and os.path.isdir(exp_names):
    exp_names = [f for f in os.listdir(exp_names) if os.path.isfile(join(exp_names, f))]

returns = []
ttg = []
success_rates = []
col_rates = []
col_speeds = []
col_agent_speeds = []
col_intersection_areas = []
col_intersection_percents = []
col_severity_index = []
braking_instances = []
freezing_instances = []
severity_exists = False
braking_exists = False
braking_exists = False
x_axis = []


for exp_name in exp_names:
    path = Path.home() / "Documents" / "RAM" / "results" / exp_name
    x_axis.append(exp_name.split('_')[1])

    with open(path, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            returns.append(float(row["return"]))
            ttg.append(float(row["ttg"]))
            success_rates.append(float(row["success_rate"]))
            col_rates.append(float(row["col_rate"]))
            col_speeds.append(float(row["col_speed"]))
            col_agent_speeds.append(float(row["col_agent_speed"]))
            col_intersection_areas.append(float(row["col_intersection_area"]))
            col_intersection_percents.append(float(row["col_intersection_percent"]))
            if severity_exists or "col_severity_index" in row.keys():
                severity_exists = True
                col_severity_index.append(float(row["col_severity_index"]))
            if braking_exists or "braking_instances" in row.keys():
                braking_exists = True
                braking_instances.append(float(row["braking_instances"]))
            freezing_instances.append(float(row["freezing_instances"]))

success_rates = np.array(success_rates) / 10
col_rates = np.array(col_rates) / 10
braking_instances = np.array(braking_instances) / 10.

print("returns", " & ".join([str(i) for i in np.round(returns, 2)]))
print("TTG", " & ".join([str(i) for i in np.round(ttg, 2)]))
print("Success Rate", " & ".join([str(i) for i in np.round(success_rates, 2)]))
print("Col rate", " & ".join([str(i) for i in np.round(col_rates, 2)]))
print("Col speed", " & ".join([str(i) for i in np.round(col_speeds, 2)]))
print("Col agent speed", " & ".join([str(i) for i in np.round(col_agent_speeds, 2)]))
print("Col intersection percentage", " & ".join([str(i) for i in np.round(col_intersection_percents, 2)]))
print("Braking rate", " & ".join([str(i) for i in np.round(braking_instances, 2)]))
