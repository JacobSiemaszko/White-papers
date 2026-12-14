# Aggregate klock3 output (mode 3 = every class): for each case, the largest class is "main"; report the other classes.
import sys,re,collections
cases=collections.defaultdict(list)
for line in sys.stdin:
    if not line.startswith('CLASS'): continue
    d=dict(re.findall(r'(\w+)=(\S+)',line)); key=(d['n'],line.split()[2],len(cases)) 
    cases[(d['n'],d['v'],d.get('ncls'))].append((int(d['size']),int(d['good']),int(d['A']),int(d['B']),int(d['C']),int(d['rigid']),int(d['sumiota']),'TIGHT' in line,'ALLRIGID' in line))
