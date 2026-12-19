# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r=list(csv.DictReader(open('data/us-natural-gas-storage.csv'))); t=lambda x:int(x['total_bcf'])
print(max(r,key=t)['week_ending'],max(r,key=t)['total_bcf'],min(r,key=t)['week_ending'],min(r,key=t)['total_bcf'])
for y in ('2016','2026'):
    ys=[x for x in r if x['week_ending'].startswith(y)]; print(y,min(ys,key=t)['week_ending'],min(ys,key=t)['total_bcf'],max(ys,key=t)['week_ending'],max(ys,key=t)['total_bcf'])
print(r[-1])
PY
```

Expected: record high 2016-11-11 4,047; record low 2014-03-28 824; 2016 low 2016-03-25 2,468; 2026 low 2026-03-20 1,818, high 2026-11-13 3,882; latest 2026-12-11 total 3,756, South Central 1,260. Survey (EIA-912) rows begin 2015-06-19. US consumption about 90 Bcf/day: EIA annual consumption about 33 trillion cubic feet.
