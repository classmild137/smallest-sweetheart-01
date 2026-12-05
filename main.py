import json, os, re
os.umask(0o022)
W = re.compile(r'[^\W_]+').findall
M = {'happy': 'yay', 'sad': 'sorry', 'tired': 'rest', 'anxious': 'breathe', 'angry': 'vent', 'excited': 'thrilling', 'lonely': 'company', 'bored': 'game'}
N = lambda s: [w for w in W(s) if w != 'I' and w[0].isupper()]
i = os.listdir('/input')[0]
c = json.load(open('/input/' + i))
n, m, h, g = c['name'], c['mood'], c['history'], c['message']
u = [x[6:] for x in h if x[:6] == 'user: ']
s = {w.lower() for w in W(g) if len(w) > 2}
b = [l for l in u if any(len(w) > 2 and w.lower() in s for w in W(l))]
r = []
for l in b:
    for w in N(l):
        if w not in r:
            r.append(w)
t = n + ', ' + M[m] + (' ' + ' '.join(r) if r else '') + ' again'
o = {'reply': t, 'remember': N(g)}
open('/output/' + i[:-3] + '.out', 'w').write(json.dumps(o) + '\n')
