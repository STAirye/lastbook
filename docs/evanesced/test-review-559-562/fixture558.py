import sys; sys.path.insert(0, '.')
from engine import page_tables as T
P = '\n'.join([
'   Age                  Dose                          Water to mix it in',
'   Under 1 year         125 mg, 2 times a day         2 teaspoons',
'   1 to 4 years         250 mg, 2 times a day         1 tablespoon',
'   5 to 9 years         250 mg, 3 times a day         2 tablespoons',
'   10 to 14 years       500 mg, 2 times a day         1/4 cup',
'   15 years and         500 mg, 3 times a day         1/2 cup',
'   older'])
for t in T.tables(P): print(t['sure'], t['mixed'], t['rows'])
print(T.for_model(P))
