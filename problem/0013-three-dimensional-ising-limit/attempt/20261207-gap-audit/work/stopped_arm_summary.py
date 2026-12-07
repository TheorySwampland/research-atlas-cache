"""Paired whole-group errors and independent-group products for the magnetic denominator."""
import sys
import numpy as np

labels = ('T/G2', 'inverse', 'single', 'survive', 'single_D', 'survive_D',
          'dual_D', 'dual_survive', 'first_is_X', 'candidates',
          'single/G2', 'single_D/G2', 'dual_D/G2')

def estimate(data):
    rate = data[:, 5:] / data[:, 3, None]
    g = rate[:, 0]
    g2 = (sum(g)**2 - g @ g) / (len(g)*(len(g)-1))
    t = rate[:, 1].mean()
    s = rate[:, 3:].mean(axis=0)
    return np.r_[t/g2, s/t, s[1]/g2, s[3]/g2, 2*s[5]/g2]

def report(path):
    data = np.loadtxt(path)
    for width in sorted(set(data[:,0])):
        group = data[data[:,0] == width]
        assert len(set(group[:,1])) == len(group) >= 3
        vals = estimate(group)
        replicates = [estimate(np.delete(group, j, axis=0)) for j in range(len(group))]
        errors = np.std(replicates, axis=0) * np.sqrt(len(group)-1)
        print(int(width), ' '.join(f'{k}={v:.5f}({e:.5f})' for k,v,e in zip(labels,vals,errors)))

if __name__ == '__main__':
    for path in sys.argv[1:]:
        report(path)
