"""用精确有理数检查 unit.md 的四维对合反例。"""

from fractions import Fraction as Q


def check():
    sine = Q(11, 61), Q(3, 5)
    cosine = Q(60, 61), Q(4, 5)
    first = ((Q(-15, 17), Q(8, 17)), (Q(8, 17), Q(15, 17)))
    second = ((Q(-12, 13), Q(-5, 13)), (Q(-5, 13), Q(12, 13)))
    index = range(2)
    for i in index:
        assert sine[i] ** 2 + cosine[i] ** 2 == 1
        for j in index:
            for reflection in (first, second):
                assert reflection[i][j] == reflection[j][i]
                assert sum(reflection[i][k] * reflection[k][j] for k in index) == (i == j)

    # T_0 为 ΘJ 左下块取反。
    t = [[sine[i] * first[i][j] * cosine[j] + cosine[i] * second[i][j] * sine[j]
          for j in index] for i in index]
    r = [int(i == 0) - sum(t[k][i] * t[k][0] for k in index) / 4 for i in index]
    tr = [sum(t[i][j] * r[j] for j in index) for i in index]
    target = 4 * sine[0] ** 2 - sum((cosine[i] * t[i][0]) ** 2 for i in index)
    slack = sum(4 * (sine[i] * cosine[i] * r[i]) ** 2 - tr[i] ** 2 for i in index)
    assert target == Q(-2778984364188, 3700450888478825)
    assert Q(491, 100000) < slack < Q(492, 100000)
    print(f"目标差值  {target}\n约束余量  {slack}")


if __name__ == "__main__":
    check()
