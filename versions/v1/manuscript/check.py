"""Check the cyclic tuples in note.tex by exact integer arithmetic."""
import re
from pathlib import Path
from collections import defaultdict

import sys
text = Path(sys.argv[1]).read_text()
for key,p,L,n,support in [('S',6,4,None,5),('A',7,3,7,5),('B',8,3,None,5),
                          ('C',9,3,6,5),('T',4,3,None,3),('Q',1,4,None,1)]:
    row = text.split(key+'_'+str(p)+':',1)[1].split(r'\end{gather*}',1)[0]
    cycles = [[int(x) for x in match.split(',')] for match in re.findall(r'\(([\d,]+)\)', row)]
    assert len(cycles)==p and all(len(c)==L for c in cycles)
    assert sorted(sum(cycles,[])) == list(range(p*L))
    groups = defaultdict(list)
    for cycle in cycles:
        for j,x in enumerate(cycle):
            groups[cycle[j-1]-cycle[(j+1)%L]].append(x)
    assert set(groups)==set(range(1,support+1)) | set(range(-support,0))
    coeffs=[]
    for i in range(1,6):
        a,b=groups[i],groups[-i]
        coeffs.append((len(a)-len(b),sum(a)-sum(b)))
    if key == 'A':
        assert sorted(groups[1]) == [0,2,5,7] and sorted(groups[-1]) == [14,16]
    if key == 'T':
        assert [sorted(groups[d]) for d in (1,-1,2,-2,3,-3)] == [[3,8],[2,9],[0,11],[5,6],[4,7],[1,10]]
    if key in 'SABC':
        formulas = {'0':(0,0),'2(t-8)':(2,-16),'8-t':(-1,8),'t-7':(1,-7),'7-t':(-1,7)}
        values = text.split(key+'_'+str(p)+' &')[1].split(r'\\')[0].splitlines()[0].split('&')
        assert [formulas[v.strip()] for v in values] == coeffs
    if n is None:
        assert not any(a or b for a,b in coeffs)
    else:
        assert all(a*(n+1)+b==0 for a,b in coeffs)
    print(key, "support", list(range(1,support+1)), "coefficients", coeffs)

# Four directed triangles on the middle interval of Corollary 2.
def tuples(part):
    return [tuple(map(int,t.split(','))) for t in re.findall(r'\(([-\d,]+)\)',part)]

def weights(row):
    return tuple(row[j-1]-row[(j+1)%3] for j in range(3))

part = text.split('to the four triples',1)[1]
middle = tuples(part.split('They fill',1)[0])
assert len(middle)==4 and sorted(i for row in middle for i in row)==list(range(1,13))
assert [weights(row) for row in middle] == tuples(part.split('They fill',1)[1].split('At magnitudes',1)[0])
for k in (3,-3,5,-5,8,-8):
    labels = [i for row in middle for i,w in zip(row,weights(row)) if w==k]
    assert len(labels)==2 and sum(labels)==13
print('Middle interval: both signs at 3, 5, 8 have two offsets summing to 13.')
for q in range(3,101):
    n=3*q*q-14
    b=n+3*(q-1)
    last=n+3*(2*q+1)
    cycles=[(x,x+1,x+2) for x in range(n+1,b+1,3)]
    cycles.extend(tuple(b+i for i in row) for row in middle)
    cycles.extend((x+2,x+1,x) for x in range(b+13,last+1,3))
    assert len(cycles)==2*q+1
    assert sorted(i for row in cycles for i in row)==list(range(n+1,last+1))
    balance=defaultdict(int)
    for row in cycles:
        for i,w in zip(row,weights(row)):
            assert 0<abs(w)<=n
            balance[abs(w)] += i if w>0 else -i
    assert balance=={1:0,2:0,3:0,5:0,8:0}
print('For q = 3 through 100, the construction at n = 3q^2 - 14 balances at precisely 1, 2, 3, 5, 8.')
