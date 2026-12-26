import csv,math
from pathlib import Path
p=Path(__file__).resolve().parent/'results'
def read(n):return list(csv.DictReader((p/n).open(encoding='utf-8-sig')))
a=read('gsm8k_conditions.csv');assert len(a)==12
for r in a:
    n=sum(int(r[k]) for k in ('correct','wrong','format_fail','blank','length','missing','transport_error'))
    assert n==100,(r['experiment'],n)
    # Strict accuracy is saved in source-specific percent or fraction convention.
    x=float(r['strict_accuracy']);assert math.isclose(x,int(r['correct'])/n,abs_tol=.001) or math.isclose(x,100*int(r['correct'])/n,abs_tol=.1)
b=read('T42_metrics.csv');assert len(b)==3 and all(int(r['correct'])<=int(r['requests']) for r in b)
assert len(read('T41_metrics.csv'))==2 and len(read('T45_metrics.csv'))==2
print('PASS aggregate dimensions and 1200 GSM8K outcome counts')
