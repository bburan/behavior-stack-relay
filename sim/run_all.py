"""Simulate the relay box from its KiCad schematic. Run: python sim/run_all.py  (needs numpy and KiCad)"""
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
import numpy as np, ngs
from board import board
OK = []
def check(name, good, msg): OK.append(good); print('%-4s %-36s %s' % ('ok' if good else 'FAIL', name, msg), flush=True)

def run(src, pos='auto', load='', n=3, stop=60e-3, extra=(), step=10e-6):
    """Channel n with a control source. The switch is added here: pin 3 to +5V (on), GND (off) or open (auto)."""
    sw = {'on': 'RSW P5 CH%d_GATE 0.1' % n, 'off': 'RSW 0 CH%d_GATE 0.1' % n, 'auto': ''}[pos]
    return ngs.run("""* relay channel
.include models.lib
V5 P5 0 5
V12 P12 PG 12
VV VIN PG 28
RPG PG 0 1Meg
%s
VS S 0 %s
RS S CH%d_CTL 75
%s
%s
.options method=gear reltol=0.001
.tran %g %g 0 %g
.end""" % (board(), src, n, sw, load, step, stop, step), 'out/r.txt', ['v(ch%d_ctl)' % n, 'v(ch%d_in)' % n, 'v(ch%d_cmp)' % n, 'v(ch%d_sw)' % n, 'v(pg)', 'i(v.x_k%d_0.vm)' % n, 'i(v12)'] + list(extra))

if __name__ == '__main__':
    SOL = 'LC P12 L1 100m\nRC L1 CH3_SW 51'
    d = run('PWL(0 0 30m 3 60m 0)', load=SOL); t = d['time']; hi = d['vch3_cmp'] > 2.5; e = np.flatnonzero(np.diff(hi.astype(int)))
    von, voff = d['vch3_ctl'][e[0]], d['vch3_ctl'][e[-1]]
    check('input thresholds', len(e) == 2 and 1.1 < von < 1.5 and 0.6 < voff < 1.0, 'on above %.2f V, off below %.2f V' % (von, voff))
    IL = [k for k in d.dtype.names if 'vm' in k][0]
    for name, v in (('UCX II at +4 dBu, 1.7 V', 1.7), ('3.3 V logic, weakest high 2.4 V', 2.4), ('5 V logic', 5), ('UCX II at +19 dBu, 9.5 V', 9.5), ('wrong polarity, -9.5 V', -9.5)):
        d = run('PULSE(0 %g 5m 10u 10u 25m 1)' % v, load=SOL); t = d['time']; m = (t > 25e-3) & (t < 29e-3); off = t > 50e-3
        i = -d['iv12']; want = v > 0; on = i[m].mean() > 0.2
        check(name, on == want and i[off].mean() < 0.02 and -0.4 < d['vch3_in'].min() and d['vch3_in'].max() < 5.45,
              'load %s, relay LED %.1f mA, comparator input %.2f..%.2f V' % ('on' if on else 'off', 1e3*d[IL][m].mean(), d['vch3_in'].min(), d['vch3_in'].max()))
    d = run('PULSE(0 5 5m 10u 10u 25m 1)', load=SOL); vsw = d['vch3_sw'] - d['vpg']
    check('solenoid release', vsw.max() < 45, 'relay sees %.1f V peak (60 V limit)' % vsw.max())
    for pos, src, want in (('on', '0', 1), ('off', '5', 0)):
        d = run(src, pos, load=SOL); m = d['time'] > 50e-3; on = (-d['iv12'][m].mean()) > 0.2
        check('override %s, control says %s' % (pos, 'on' if src == '5' else 'off'), on == bool(want), 'load %s' % ('on' if on else 'off'))
    d = run('PULSE(0 3.3 5m 10u 10u 25m 1)', n=3, load='RD VIN CH3_SW 10k'); m = (d['time'] > 25e-3) & (d['time'] < 29e-3); w = d['vch3_sw'] - d['vpg']
    check('dispenser operate line', w[m].max() < 0.5 and w[d['time'] > 50e-3].min() > 27, 'pulled to %.2f V when on, %.1f V when off (10k pull-up assumed)' % (w[m].mean(), w[-1]))
    d = run('PULSE(0 5 5m 10u 10u 25m 1)', n=1, load='RB P12 CH1_SW 16.4'); m = (d['time'] > 25e-3) & (d['time'] < 29e-3); i = -d['iv12']
    check('light, 733 mA', abs(i[m].mean() - 0.73) < 0.02 and i[d['time'] > 50e-3].max() < 0.01, '%.0f mA on, relay drops %.0f mV' % (1e3*i[m].mean(), 1e3*(d['vch1_sw'] - d['vpg'])[m].mean()))
    d = run('PULSE(0 5 5m 10u 10u 25m 1)', n=2, load='DQ P12 Q RED\nRQ Q CH2_SW 560', extra=['v(q)'])
    m = (d['time'] > 25e-3) & (d['time'] < 29e-3); il = ((d['vq'] - d['vch2_sw'])[m]).mean() / 560
    check('12 V cue light, LED with 560 ohm', 0.012 < il < 0.025 and abs(d['vq'][d['time'] > 50e-3] - d['vch2_sw'][d['time'] > 50e-3]).max()/560 < 1e-4, 'cue LED %.1f mA on, off after' % (1e3*il))
    print('%d of %d checks passed' % (sum(OK), len(OK))); sys.exit(not all(OK))
