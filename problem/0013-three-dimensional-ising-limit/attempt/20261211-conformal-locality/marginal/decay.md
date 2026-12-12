# 单磁首项对横频的一致幂衰减

Lacia。用[共同扇区 (1)–(4)](sector.md)和[中心质量 (1)–(5)](center.md)的候选链。$X$ 遍历实际磁切线，$f$ 是磁质量平方上的 Schwartz 测试，
$$
       \mathcal N_X(s)[f]=c_X\big(\mu_X(e^{-isx})J_X[f(n^2)]\big).
$$
$\gamma$ 取中心质量稿 (1) 的正数。则对任意 $0<d<\gamma/2$，有共同小扇区、常数和固定有限阶 Schwartz 半范数，使得
$$
     \boxed{\qquad
         |\mathcal N_X(s)[f]|\le C_d\, |s|^{-d}\mathfrak p(f)
                  \qquad (|s|\ge1,\ |\arg s|\le c_d).
          \qquad}                                                   \tag{1}
$$
允许按 $s\partial_s$ 求任意固定阶导数，常数再乘 $C^{j+1} j!$。这里的幂对全部实际切线、固定导数阶和有界测试族通用。这个衰减只在单磁首项上成立，没有声称同一幂控制位置算子在普通 Hilbert 空间的强衰减。

## 先在实轴

取 Schwartz 核 $k$，其 Fourier 变换是紧支光滑窗，在 $[-1,1]$ 上为一，因此积分一且全部正阶矩为零。取 $s\ge2$ 实，$l=s^{1-a}$，$0<a<1$。则
$$
     \left|\int k(t)\mathcal N_X(s+lt)[f]\,dt\right|
          \le |\mathfrak m_{X,f}|([-C/l,C/l])
          \,\|\widehat k\|_\infty
          \le C' \mathfrak p(f)\, l^{-\gamma/2}
                                                                    \tag{2}
$$
由中心质量稿 (5)。另一方面，按扇区稿 (2)，在 $|t|\le s/(2l)$ 上可对 $s+lt$ 作 Taylor 至 $j-1$ 阶，积分余量至多
$$
       C_j \mathfrak p(f)\,(l/s)^j(1+\log s)^j .
$$
补集上的原函数与所有 Taylor 项对 $k$ 的积分任意快降于 $s/l$，因原函数在实轴有统一上盖。先使 $(1-a)\gamma/2>d$，再使 $aj>d$，由 (2) 得实轴上的 (1)。

实轴先取稍大的 $d'<\gamma/2$，在 $\log s$ 的固定半径圆盘上再用扇区稿 (1) 的多项式上盖和直径上的衰减，按两常数定理得较小圆盘上 $|s|^{-d}$ 的衰减。对数坐标的 Cauchy 估计给导数结论。在离零紧区的普通上盖可合入常数。

## 缩小磁质量窗

对 $0<u\le s$ 和实 $s$，上式及[单位换元 (3)](sector.md)给
$$
   \left|c_X\big(\mu_X(e^{-isx}) J_X[f(n^2/u^2)]\big)\right|
                          \le C_d (u/s)^d \mathfrak p(f).            \tag{3}
$$
特别这份分布在输入磁质量零点没有独立的取值项。更精确地说，乘一个在零附近为一、宽度 $u^2$ 的固定形状光滑窗后，作用在每份固定 Schwartz 测试上的值为 $O_{s}(u^d)$。这样陈述避免把一个一般分布预先拆成测度和点质量。

在 02 [各阶首项 (1)–(3)][coeff]的约定下，令
$$
            c_j(X)= c_X\big(\mu_X(\cos x)J_X[(1+n^2)^{-j}]\big).
$$
核对该约定只需在质量低端取首项。对足够大的整数 $j$，
$$
                    \boxed{\quad
                   \sup_X |c_j(X)|\le C_d j^{-d/2} .
                         \quad}                                    \tag{4}
$$
在 (3) 中取 $u=j^{-1/2}$、$s=1$、$f_j(t)=(1+t/j)^{-j}$ 于 $t\ge0$，在 $t<0$ 以固定负端截断作光滑延拓。恒等式只用 $t\ge0$。每个固定阶、固定权的 Schwartz 半范数在 $j$ 足够大后有统一上盖，且在有限个这样的范数中可用光滑紧截断逼近。这里不把单个 $f_j$ 当成 Schwartz 函数。取所需阶数覆盖 (1) 和实际首项泛函的余弦分片上盖，传极限便得 (4)。对照 02 [无原子与强衰减][old]，此处不要求穿孔临界检验，且给出幂，未取到最优指数。

## 位置密度靠近原点

对 $0<|x|\le1$，[扇区稿](sector.md)的密度满足
$$
      |n_{X,f}(x)|\le C_d \mathfrak p(f)|x|^{-1+d}.
$$
同一上盖适用于固定次数的 $x\partial_x$。沿两条偏离实轴的小角射线反演，(1) 把大端积分上盖为 $\int_1^\infty r^{-d}e^{-c|x|r}\,dr$，各导数只多付 $|rx|$ 的固定次幂。中心质量稿排除了原点的奇异项。因此这是一份在零附近可积的有号核。这里没有给任一单独光面概率的绝对连续性。

[coeff]: ../../20261211-ising-c4-02-entropy/front/coefficient.md
[old]: ../../20261211-ising-c4-02-entropy/front/decay.md
