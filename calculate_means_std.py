import os
import sys
import csv
from pathlib import Path
import numpy as np


np.set_printoptions(precision=2)
exp_name = sys.argv[1]
path = Path.home() / "Documents" / "RAM" / "results" / exp_name

returns = []
ttg = []
success_rates = []
col_rates = []
col_speeds = []
col_agent_speeds = []
col_intersection_areas = []
col_intersection_percents = []
col_severity_index = []
breaking_instances = []
freezing_instances = []
severity_exists = False
breaking_exists = False
braking_exists = False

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
        if breaking_exists or "breaking_instances" in row.keys():
            breaking_exists = True
            breaking_instances.append(float(row["breaking_instances"]))
        if braking_exists or "braking_instances" in row.keys():
            braking_exists = True
            breaking_instances.append(float(row["braking_instances"]))
        freezing_instances.append(float(row["freezing_instances"]))

success_rates = np.array(success_rates) / 10
col_rates = np.array(col_rates) / 10
freezing_instances = np.array(freezing_instances) / 10

print("Returns :", round(np.mean(returns), 2), "$\\pm$", round(np.std(returns), 2))
print("TTG:", round(np.mean(ttg), 2), "$\\pm$", round(np.std(ttg), 2))
print(
    "Success rate:", round(np.mean(success_rates), 2), "$\\pm$",
    round(np.std(success_rates), 2)
)
print(
    "Collision rate:", round(np.mean(col_rates), 2), "$\\pm$",
    round(np.std(col_rates), 2)
)
print(
    "Collision speed:", round(np.mean(col_speeds), 2), "$\\pm$",
    round(np.std(col_speeds), 2)
)
print(
    "Collision agent speed:", round(np.mean(col_agent_speeds), 2), "$\\pm$",
    round(np.std(col_agent_speeds), 2)
)
print(
    "Collision intersection area:", round(np.mean(col_intersection_areas), 2), "$\\pm$",
    round(np.std(col_intersection_areas), 2))
print(
    "Collision intersection percentage:", round(np.mean(col_intersection_percents), 2),
    "$\\pm$", round(np.std(col_intersection_percents), 2))
print(
    "Collision severity index:", round(np.mean(col_severity_index), 2),
    "$\\pm$", round(np.std(col_severity_index), 2)) if severity_exists else None
print(
    "Breaking rate:", round(np.mean(breaking_instances), 2) / 10.,
    "$\\pm$", round(np.std(breaking_instances), 2) / 10.) if breaking_exists else None
print(
    "Breaking rate:", round(np.mean(breaking_instances), 2) / 10.,
    "$\\pm$", round(np.std(breaking_instances), 2) / 10.) if braking_exists else None
print(
    "Freezing instances:", round(np.mean(freezing_instances), 2), "$\\pm$",
    round(np.std(freezing_instances), 2)
)


def create_str(list_of_whatever: list):
    str_to_ret = ""
    for i, element in enumerate(list_of_whatever):
        str_to_ret += str(element)
        if i < len(list_of_whatever) - 1:
            str_to_ret += " "
    return str_to_ret


severity_chunk = [
    "\\\\\\\\",
    round(np.mean(col_severity_index), 2),
    "$\\\\pm$",
    round(np.std(col_severity_index), 2),
] if severity_exists else []

breaking_chunk = [
    "\\\\\\\\",
    round(np.mean(breaking_instances), 2),
    "$\\\\pm$",
    round(np.std(breaking_instances), 2),
] if breaking_exists else []
str_to_copy = create_str([
    round(np.mean(returns), 2),
    "$\\\\pm$",
    round(np.std(returns), 2),
    "\\\\\\\\",
    round(np.mean(ttg), 2),
    "$\\\\pm$",
    round(np.std(ttg), 2),
    "s",
    "\\\\\\\\",
    round(np.mean(success_rates), 2),
    "$\\\\pm$",
    round(np.std(success_rates), 2),
    "\\\\%",
    "\\\\\\\\",
    round(np.mean(col_rates), 2),
    "$\\\\pm$",
    round(np.std(col_rates), 2),
    "\\\\%",
    "\\\\\\\\",
    round(np.mean(col_speeds), 2),
    "$\\\\pm$",
    round(np.std(col_speeds), 2),
    "m/s",
    "\\\\\\\\",
    round(np.mean(col_agent_speeds), 2),
    "$\\\\pm$",
    round(np.std(col_agent_speeds), 2),
    "m/s",
    "\\\\\\\\",
    round(np.mean(col_intersection_percents), 2),
    "$\\\\pm$",
    round(np.std(col_intersection_percents), 2),
    "\\\\%",
] + severity_chunk + breaking_chunk + [
    "\\\\\\\\",
    round(np.mean(freezing_instances), 2),
    "$\\\\pm$",
    round(np.std(freezing_instances), 2),
    "\\\\%",
])
print(str_to_copy)
os.system("wl-copy -- " + str_to_copy)
