import csv
from pathlib import Path
p=Path(__file__).resolve().parent/'results'
print('| Experiment | GPU | Model | Correct / 100 | Wall s |')
print('|---|---|---|---:|---:|')
for r in csv.DictReader((p/'gsm8k_conditions.csv').open(encoding='utf-8-sig')):
    print('|',r['experiment'],'|',r['gpu'],'|',r['model'],'|',r['correct'],'|',r['wall_total_s'],'|')
