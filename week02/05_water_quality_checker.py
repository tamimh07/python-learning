import csv
from pathlib import Path

folder = Path(__file__).parent
data_file = folder / 'water_samples.csv'
report_file = folder / 'water_report.txt'

# Practice limits
PH_MIN, PH_MAX = 6.5, 8.5
DO_MIN = 5.0
TURB_MAX = 50.0

def check_sample(ph, do, turb):
    """Return a list of problems found in one sample."""
    problems = []
    if ph < PH_MIN: 
        problems.append('acidic')
    elif ph > PH_MAX:
        problems.append('alkaline')
    if do < DO_MIN: 
        problems.append('low oxygen')
    if turb > TURB_MAX: 
        problems.append('high turbidity')
    return problems


# 1. Read the csv into a list of dictionaries
rows = []
with open(data_file, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader: 
        row['ph'] = float (row['ph'])
        row['do_mg_l'] = float (row['do_mg_l'])
        row['turbidity_ntu'] = float(row['turbidity_ntu'])
        rows.append(row)

# 2. Check every sample
report_lines = []
flagged = 0
for row in rows: 
    problems = check_sample(row['ph'], row['do_mg_l'], row['turbidity_ntu'])
    if problems: 
        flagged = flagged + 1
        status = ','.join(problems)
    else: 
        status = 'OK'
    report_lines.append(f"{row['site']} {row['date']}: {status}")

# 3. Summary statistics
ph_list = [row['ph'] for row in rows]
do_list = [row['do_mg_l'] for row in rows]
report_lines.append('')
report_lines.append('')
report_lines.append(f'Samples: {len(rows)}, flagged: {flagged}')
report_lines.append(f'Mean pH: {sum(ph_list)/ len(ph_list): .2f}')
report_lines.append(f'Mean DO: {sum(do_list)/ len(do_list): .2f} mg/L')


# 4. Mean pH per site
site_ph = {}
for row in rows: 
    if row['site'] not in site_ph:
        site_ph[row['site']]= []
    site_ph[row['site']].append(row['ph'])
for site, values in site_ph.items():
    report_lines.append(f'Site{site}: mean pH {sum(values)/ len(values): .2f}')


# 5. Print and save the report
for line in report_lines:
    print(line)
with open(report_file, 'w', encoding= 'utf-8') as f:
    f.write('\n' .join(report_lines) + '\n')

print(f'Report saved to {report_file.name}')

