"""Hostile table layouts for engine/page_tables.py. For each: is it called sure, and if so, are the rows right?
Run from the worktree root: python -B ../hostile560.py"""
import sys
sys.path.insert(0, '.')
from engine import page_tables as T

def J(*l):
    return '\n'.join(l)

H = '    Water                          Bleach'
CASES = {
    # an amount the regex doesn't know ("a capful" has no number): its label may be taken by a neighbour
    'unknown amount mid-table': (J(H,
        '    For 1 liter                    2 drops',
        '    For 1 gallon                   a capful',
        '    For 5 gallons                  1/2 teaspoon',
        '    For a barrel                   5 teaspoons'),
        {'For 1 liter': '2 drops', 'For 5 gallons': '1/2 teaspoon', 'For a barrel': '5 teaspoons'}),
    # a cell with a second line that is not an amount: "(or 3 drops)" continues the row?
    'amount with note below': (J(H,
        '    For 1 liter                    2 drops',
        '                                   (if cloudy 4)',
        '    For 1 gallon                   8 drops',
        '    For 5 gallons                  1/2 teaspoon'),
        {'For 1 liter': '2 drops (if cloudy 4)', 'For 1 gallon': '8 drops', 'For 5 gallons': '1/2 teaspoon'}),
    # CRLF text (a file read in binary and decoded, or a Windows tool)
    'CRLF line ends': ('\r\n'.join([H,
        '    For 1 liter                    2 drops',
        '    For 1 gallon                   8 drops',
        '    For 5 gallons                  1/2 teaspoon']),
        {'For 1 liter': '2 drops', 'For 1 gallon': '8 drops', 'For 5 gallons': '1/2 teaspoon'}),
    # tabs instead of spaces
    'tab separated': (J('Water\t\t\tBleach',
        'For 1 liter\t\t\t2 drops',
        'For 1 gallon\t\t\t8 drops',
        'For 5 gallons\t\t\t1/2 teaspoon'),
        {'For 1 liter': '2 drops', 'For 1 gallon': '8 drops', 'For 5 gallons': '1/2 teaspoon'}),
    # two amount columns
    'adult and child dose': (J(
        '    Medicine             Adult            Child',
        '    Paracetamol          500 mg           250 mg',
        '    Ibuprofen            400 mg           200 mg',
        '    Amoxicillin          500 mg           250 mg'),
        None),
    # amount on the left, label on the right
    'amount first': (J(
        '    Amount               What',
        '    2 drops              for 1 liter',
        '    8 drops              for 1 gallon',
        '    1/2 teaspoon         for 5 gallons'),
        None),
    # a two-line label where the second line lines up with the NEXT amount (tight layout, no blank lines)
    'label second line on next amount': (J(H,
        '    For 1 liter or                 2 drops',
        '    1 quart',
        '    For 1 gallon or                8 drops',
        '    4 liters',
        '    For 5 gallons or               1/2 teaspoon',
        '    20 liters'),
        {'For 1 liter or 1 quart': '2 drops', 'For 1 gallon or 4 liters': '8 drops',
         'For 5 gallons or 20 liters': '1/2 teaspoon'}),
    # the mirror: first label line above, amount on the second
    'label first line above amount': (J(H,
        '    For 1 liter or',
        '    1 quart                        2 drops',
        '    For 1 gallon or',
        '    4 liters                       8 drops',
        '    For 5 gallons or',
        '    20 liters                      1/2 teaspoon'),
        {'For 1 liter or 1 quart': '2 drops', 'For 1 gallon or 4 liters': '8 drops',
         'For 5 gallons or 20 liters': '1/2 teaspoon'}),
    # labels that are themselves amounts ("1 liter") so the label column also looks like an amount column
    'labels are amounts too': (J(
        '    Water            Bleach',
        '    1 liter          2 drops',
        '    4 liters         8 drops',
        '    20 liters        1/2 teaspoon'),
        {'Water': 'Bleach', '1 liter': '2 drops', '4 liters': '8 drops', '20 liters': '1/2 teaspoon'}),
    # a page break (form feed) inside the table
    'form feed in table': (J(H,
        '    For 1 liter                    2 drops',
        '    For 1 gallon                   8 drops',
        '\f    For 5 gallons                  1/2 teaspoon',
        '    For a barrel                   5 teaspoons'),
        {'For 1 liter': '2 drops', 'For 1 gallon': '8 drops', 'For 5 gallons': '1/2 teaspoon', 'For a barrel': '5 teaspoons'}),
    # footnote marks and a caption line under the table
    'footnote marks': (J(H,
        '    For 1 liter*                   2 drops',
        '    For 1 gallon                   8 drops†',
        '    For 5 gallons                  1/2 teaspoon',
        '    * boiled water is better       Note: use unscented bleach'),
        {'For 1 liter*': '2 drops', 'For 1 gallon': '8 drops†', 'For 5 gallons': '1/2 teaspoon'}),
    # an empty row: the label exists, the amount is a dash
    'dash for none': (J(H,
        '    For 1 liter                    2 drops',
        '    For a cup                      -',
        '    For 1 gallon                   8 drops',
        '    For 5 gallons                  1/2 teaspoon'),
        {'For 1 liter': '2 drops', 'For 1 gallon': '8 drops', 'For 5 gallons': '1/2 teaspoon'}),
    # one space between label and amount on one row (pdftotext squeezing a wide label)
    'squeezed row': (J(H,
        '    For 1 liter                    2 drops',
        '    For 1 gallon of very dirty water 8 drops',
        '    For 5 gallons                  1/2 teaspoon',
        '    For a barrel                   5 teaspoons'),
        {'For 1 liter': '2 drops', 'For 1 gallon of very dirty water': '8 drops', 'For 5 gallons': '1/2 teaspoon',
         'For a barrel': '5 teaspoons'}),
    # a three-line label centred on its amount, rows separated by one blank line
    'three-line labels': (J(H,
        '    For 1 liter',
        '    or 1 quart                     2 drops',
        '    of clear water',
        '',
        '    For 1 gallon',
        '    or 4 liters                    8 drops',
        '    of clear water',
        '',
        '    For 5 gallons',
        '    or 20 liters                   1/2 teaspoon',
        '    of clear water'),
        {'For 1 liter or 1 quart of clear water': '2 drops', 'For 1 gallon or 4 liters of clear water': '8 drops',
         'For 5 gallons or 20 liters of clear water': '1/2 teaspoon'}),
    # a three-line label, no blank lines
    'three-line labels tight': (J(H,
        '    For 1 liter',
        '    or 1 quart                     2 drops',
        '    of clear water',
        '    For 1 gallon',
        '    or 4 liters                    8 drops',
        '    of clear water',
        '    For 5 gallons',
        '    or 20 liters                   1/2 teaspoon',
        '    of clear water'),
        {'For 1 liter or 1 quart of clear water': '2 drops', 'For 1 gallon or 4 liters of clear water': '8 drops',
         'For 5 gallons or 20 liters of clear water': '1/2 teaspoon'}),
    # a dose by weight where the weight column is the one with units, and the dose has none
    'unitless doses': (J(
        '    Weight          Tablets',
        '    5 kg            1/2',
        '    10 kg           1',
        '    20 kg           2'),
        None),
    # a row whose amount sits one line below its one-line label (the rest are on the same line)
    'one amount dropped a line': (J(H,
        '    For 1 liter                    2 drops',
        '    For 1 gallon',
        '                                   8 drops',
        '    For 5 gallons                  1/2 teaspoon',
        '    For a barrel                   5 teaspoons'),
        {'For 1 liter': '2 drops', 'For 1 gallon': '8 drops', 'For 5 gallons': '1/2 teaspoon', 'For a barrel': '5 teaspoons'}),
    # the reverse: one amount a line above its label
    'one amount raised a line': (J(H,
        '    For 1 liter                    2 drops',
        '                                   8 drops',
        '    For 1 gallon',
        '    For 5 gallons                  1/2 teaspoon',
        '    For a barrel                   5 teaspoons'),
        {'For 1 liter': '2 drops', 'For 1 gallon': '8 drops', 'For 5 gallons': '1/2 teaspoon', 'For a barrel': '5 teaspoons'}),
}

for name, (text, right) in CASES.items():
    found = T.tables(text)
    out = T.for_model(text)
    pipe = {}
    for l in out.split('\n'):
        if ' | ' in l:
            a, _, b = l.partition(' | ')
            pipe[a] = b
    pipe.pop(H.split()[0] + '', None)
    hdr = [k for k in pipe if k.strip() in ('Water', 'Medicine', 'Amount', 'Weight', 'Crate')]
    for k in hdr:
        pipe.pop(k)
    state = ','.join('sure' if t['sure'] else f"printed(mixed={t['mixed']})" for t in found) or 'no table'
    verdict = ''
    if pipe and right is not None:
        verdict = 'OK' if pipe == right else 'WRONG ROWS'
    elif pipe and right is None:
        verdict = 'REBUILT (check)'
    print(f'{name:34} {state:28} {verdict}')
    if verdict and verdict != 'OK':
        for k, v in pipe.items():
            print(f'      {k!r} | {v!r}' + ('' if right and right.get(k) == v else '   <--'))
