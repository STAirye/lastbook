import sys; sys.path.insert(0, '.')
from engine import page_tables as T
H = '    Age                            Dose'
R = ['    2 to 11 months                 1/4 tablet', '    Under 2 months                 do not give',
     '    1 to 4 years                   1/2 tablet', '    5 to 9 years                   1 tablet']
cases = {
 'dnG mid': [H] + R,
 'dash mid': [H, R[0], '    Under 2 months                 -', R[2], R[3]],
 'dash first': [H, '    Under 2 months                 -', R[0], R[2], R[3]],
 'dash last': [H, R[0], R[2], R[3], '    Over 9 years                   -'],
 'capful': [H, R[0], '    Under 2 months                 a capful', R[2], R[3]],
 'note': ['    Water                          Bleach', '    1 liter                        2 drops', '    4 liters                       8 drops', '    20 liters                      1/2 teaspoon', '    Note: use unscented bleach'],
 'note2': ['    Water                          Bleach', '    1 liter                        2 drops', '    4 liters                       8 drops', '    20 liters                      1/2 teaspoon', '                                   Note: unscented'],
}
for k, v in cases.items():
    for t in T.tables('\n'.join(v)): print(k, t['sure'], t['rows'])
    print(T.for_model('\n'.join(v))); print('----')
