"""Exact partial-wave weights of a pair of free magnetic gradients."""

import json
from fractions import Fraction as F
from math import comb, factorial


def phase_moment(power):
    # Integral over E>p>0 of exp(-E) p^(3+power) sqrt(E^2-p^2).
    beta_integer = 2 + power // 2
    beta = F(2, 3)
    for k in range(1, beta_integer):
        beta *= F(2 * k, 2 * k + 3)
    return factorial(power + 5) * beta / 2


def bessel_coefficient(m, k):
    return F(4 * m, 2 ** (4*m + 4*k - 1) * factorial(k) * factorial(2*m + k))


def weight_coefficient(m, power):
    count = (power + 2 - 4*m) // 2
    return phase_moment(power) / 4 * sum(
        bessel_coefficient(m, k) * bessel_coefficient(m, count-k)
        for k in range(count + 1)
    )


def wick(t):
    return 2 * ((1 - t*t) ** -3 - 1)


def curl_fraction(t):
    return 6*t*t / (1 - t*t/4)**8 / wick(t)


def stress_interval(t, degree):
    exact = wick(t)
    all_known = sum(2*comb(n+2, 2)*t**(2*n) for n in range(1, degree//2+1))
    spin_two = sum(weight_coefficient(1, p)*t**p for p in range(2, degree+1, 2))
    return spin_two / exact, (spin_two + exact - all_known) / exact


def decimal_lower(x):
    return str(x.numerator * 10**12 // x.denominator).zfill(13)


def decimal_interval(lo, hi):
    low = decimal_lower(lo)
    high = str((hi.numerator * 10**12 + hi.denominator - 1) // hi.denominator).zfill(13)
    return [x[:-12]+'.'+x[-12:] for x in (low, high)]


def main():
    degree = 80
    for p in range(2, degree + 1, 2):
        total = sum(weight_coefficient(m, p) for m in range(1, (p+2)//4+1))
        assert total == 2 * comb(p//2+2, 2)
    free_lead = weight_coefficient(1, 2)
    loss_stress = weight_coefficient(2, 6) / free_lead
    curl_num_t6 = F(6*comb(9, 2), 16)
    loss_curl = (2*comb(5, 2)-curl_num_t6) / free_lead
    assert loss_stress == F(5, 12) and loss_curl == F(13, 12)
    tower_loss = {
        2*cutoff: weight_coefficient(cutoff+1, 4*cutoff+2) / free_lead
        for cutoff in range(1, 7)
    }
    assert [tower_loss[j] for j in (2, 4, 6)] == [F(5, 12), F(21, 256), F(3, 256)]
    rows = []
    for t in (F(1, 8), F(1, 4), F(1, 2), F(3, 4)):
        lo, hi = stress_interval(t, degree)
        one = curl_fraction(t)
        assert one < lo < hi < 1 and hi-lo < F(1, 100000)
        rows.append({'t':str(t), 'single_curl':str(one),
                     'single_curl_interval':decimal_interval(one, one),
                     'full_stress_interval':decimal_interval(lo, hi)})
    print(json.dumps({'even_degree_verified_through': degree,
                      'leading_relative_curl_loss': str(loss_curl),
                      'leading_relative_stress_loss': str(loss_stress),
                      'leading_loss_by_current_spin_cutoff': {
                          k: str(v) for k, v in tower_loss.items()
                      },
                      'stress_projection': rows}, indent=2))


if __name__ == '__main__':
    main()
