"""FP-002. Printed oxide mass equivalents, not a speciation or availability model."""
from fractions import Fraction as F
from pathlib import Path
import csv, io, sys

D = Path(__file__).resolve().parent
# Fixed conventional molar masses in g/mol, used as model constants.
O = F('15.999')
chemistry = {
    'SiO2': ('Si', '28.085', 1, 2), 'TiO2': ('Ti', '47.867', 1, 2),
    'Al2O3': ('Al', '26.9815385', 2, 3), 'FeO': ('Fe', '55.845', 1, 1),
    'MgO': ('Mg', '24.305', 1, 1), 'CaO': ('Ca', '40.078', 1, 1),
    'Na2O': ('Na', '22.98976928', 2, 1), 'K2O': ('K', '39.0983', 2, 1),
    'MnO': ('Mn', '54.938044', 1, 1), 'Cr2O3': ('Cr', '51.9961', 2, 3)
}

def triplet(s):
    w = F(s)*10  # wt% to g/kg
    delta = F(5,10**len(s.split('.')[1]))
    return (w-delta,w,w+delta)

def display(v, direction=0):
    q = v*1000000
    j = q//1 if direction<0 else -(-q//1) if direction>0 else round(q)
    return ('-' if j<0 else '')+str(abs(j)//1000000)+'.'+str(abs(j)%1000000).zfill(6)

def write(name, rows):
    f=io.StringIO()
    csv.writer(f,lineterminator='\n').writerows(rows)
    if '--write' in sys.argv:
        (D/name).write_bytes(f.getvalue().encode())
    assert (D/name).read_text()==f.getvalue(), name

def run():
    with (D/'oxide-input.csv').open() as f:
        data=list(csv.DictReader(f))
    with (D/'materials.csv').open(encoding='utf-8-sig') as f:
        soils={r['sample'] for r in csv.DictReader(f) if r['workshop']=='yes'}
    assert len(data)==len({r['material'] for r in data})==12
    assert {r['material'] for r in data if r['scope']=='soil'}==soils
    sums=[['scope','material','oxide_count','sum_wt_pct','printed_sum_wt_pct',
           'sum_minus_printed_pp','gap_g_kg','gap_lo','gap_hi','status']]
    stocks=[['scope','material','element','from_oxide','lo_g_kg','nominal_g_kg','hi_g_kg']]
    for row in data:
        keys=[row['scope'],row['material']]
        ox={k:triplet(row[k]) for k in chemistry if row[k]}
        assert len(ox)==(8 if keys[0]=='region' else 10)
        total=[sum(v) for v in zip(*ox.values())]
        balance=[F(0)]*3
        oxygen=[F(0)]*3
        for oxide,values in ox.items():
            e,m,a,b=chemistry[oxide]
            frac=a*F(m)/(a*F(m)+b*O)
            assert 0<frac<1
            for i,v in enumerate(values):
                balance[i]+=v*frac
                oxygen[i]+=v*(1-frac)
            stocks.append(keys+[e,oxide]+[display(v*frac,i-1) for i,v in enumerate(values)])
        assert [a+b for a,b in zip(balance,oxygen)]==total
        stocks.append(keys+['O_equivalent','listed']+[display(v,i-1) for i,v in enumerate(oxygen)])
        lo,gap,hi=[1000-v for v in reversed(total)]
        status='excess' if hi<0 else 'shortfall' if lo>0 else 'spans_zero'
        pub=row['published_sum']
        sums.append(keys+[len(ox),display(total[1]/10),pub,display(total[1]/10-F(pub)) if pub else '',
                          display(gap),display(lo,-1),display(hi,1),status])
    assert [r[3] for r in sums[1:]]==[display(F(s)) for s in
        '99.84 99.23 98.81 99.85 101.17 100.77 99.79 100.47 100.42 100.36 100.82 100.51'.split()]
    assert triplet('0.20')==(F('1.95'),F(2),F('2.05'))
    assert triplet('0.2')[0]==F('1.5')
    assert len(stocks)==127 and sums[3][-1]=='shortfall' and sums[5][-1]=='excess'
    write('closure.csv',sums)
    write('element-equivalents.csv',stocks)
    print('PASS: 12 budgets, 114 oxide entries, 126 equivalent rows, exact stoichiometric sums')

if __name__=='__main__':
    if not __debug__: raise SystemExit('Enable assertions')
    run()
