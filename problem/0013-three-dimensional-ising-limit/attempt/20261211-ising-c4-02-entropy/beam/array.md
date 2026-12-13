# 一排局域元的普通范数和真空范数

Lacia，ising-max-02。用[小真空腿 (1)](exterior.md)、[多盒表示 (1)](../vertex/surrogate.md)和[集中 (4)](../vertex/concentration.md)的同一模型与候选前提。下述界不要求奇偶性、能量升降或局域元的光滑性。

## 结论

在同一时刻、同一直线上取 $n$ 个单位半径菱形，中心间距有固定正下界。$A_j$ 为其增广局域有界元，$\|A_j\|\le B$。记 $v_j=\|A_j\Omega\|+\|A_j^*\Omega\|$。普通能带 $P_E=\mathbf1_{H\le E}$。对任意 $0<\epsilon<1$，
$$
 \boxed{\quad
         \left\|P_E\sum_{j=1}^n A_j P_E\right\|
          \le C_\epsilon\left[(1+E)n^\epsilon B+
                                      \sum_{j=1}^n v_j\right].
     \quad}                                                        \tag{1}
$$
全部实际切线及位置共同。允许各枚带独立相位。作对比，[平方根界](../vertex/concentration.md)的 $n^{1/2}$ 项不需任何真空腿小量，本式可在真空稀少的事件上多省接近半阶。

## 证明

可令 $B=1$ 并分别取实虚自伴部。取 $R=C n^{\epsilon/2}$，常数 $C$ 充分大。将中心分成 $O(R)$ 组，每组中间距大于 $20R$。每组记 $K=\sum A_j$，以下求和限于该组。由于局域性，$e^{\pm K}=\prod e^{\pm A_j}$。多盒表示在 $d=4R$ 的上下边面之间用普通变量 $\prod(1+Z_j(e^{\pm A_j}-1))$。

令每个中心的 $R$ 至 $2R$ 开壳资料为 $S_j$。由开壳分隔逐个条件化，乘积中每一份非恒定项均可换为其给定 $S_j$ 的条件均值，因为其余各代表、壳和上下边面均在这一壳外。又
$$
       \|e^{\pm A_j}-1\|\le e+1,\qquad
       \|(e^{\pm A_j}-1)\Omega\|\le e\,v_j .
$$
因此由小真空腿稿 (1)，给定 $S_j$ 的条件均值至多 $C_p(R^{-p}+v_j)$，它只给定全部半径 $R$ 外资料的一部分。乘积绝对值至多 $\exp(C_p\sum(R^{-p}+v_j))$。对边面单位向量用二次 Cauchy，
$$
              \log\|T_d e^{\pm K}T_d\|
                           \le C_p\sum_j(R^{-p}+v_j).
$$
此处不需迭代多时刻的指数矩。对 $P_E$ 中单位 $u$，由指数凸性
$$
          |\langle u,Ku\rangle|\le 2dE+C_p\sum_j(R^{-p}+v_j).
$$
合并各组，总代价 $C R^2 E+C_p(nR^{-p}+\sum v_j)$。取 $p\ge 2/\epsilon$ 即得 (1)。

## 两个不同带心

$P_i$ 是普通能量 $\le E$、沿任意同一个空间方向动量半宽 $\Delta$ 的两个投影，中心任意。对半径 $D\ge1$ 的菱形内任一有界元 $A$，有
$$
 \boxed{\quad
     \|P_1 A P_2\|
      \le C_\epsilon\big((1+D E)(D\Delta)^{1-\epsilon}\|A\|
                                  +\|A\Omega\|+\|A^*\Omega\|\big) .
     \quad}                                                        \tag{2}
$$
按 $D$ 换单位，现在能量为 $DE$，带宽 $D\Delta$。若它小于固定常数，取 $n$ 与 $1/(D\Delta)$ 同阶，中心移到间距固定的一列，平均时消去两带心相位。在两端投影内以 $2nD\Delta$ 的相对误差吸收，见集中稿 (5)；带宽大则用平凡上盖。无需对局域元求平移导数。(2) 在处理重标度后真空腿很小的元时，保留了真空范数本身，没有附加 $n^\epsilon$ 于该项。
