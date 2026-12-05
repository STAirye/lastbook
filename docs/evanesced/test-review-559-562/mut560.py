import sys
p='engine/page_tables.py'; L=open(p,encoding='utf-8').read().split('\n')
[i]=[k for k,l in enumerate(L) if l.startswith('    return re.sub(') and ".join(out))" in l]
add={'printed':"['Table as printed (again):', '      2 kg', 'Third crate', 'packed']",
     'pipe':"['Table (one row per line, columns split by |):', 'Crate | Quantity', 'Third crate packed | 2 kg']"}[sys.argv[1]]
L.insert(i,"    out += "+add+" if printed else []")
open(p,'w',encoding='utf-8').write('\n'.join(L))
