# 两类格面上的谱与 Coulomb 子列

令 $G$ 为原三维最近邻临界零场自由态的自旋二点，$g$ 为谱密度，$\chi_R=\sum_{|x|_\infty\le R}G(x)$。使用[子列稿的谱估计][scale]与[谱极限][energy]。写
$$
 s_R(k)=g(k/R)/\chi_R,\qquad
 \mathcal D=\{e_1,e_2,e_3\}\cup\{(e_i\pm e_j)/\sqrt2:1\le i<j\le3\}.
$$
其中 $k$ 属于 $R[-\pi,\pi]^3$。考虑一列 $R\to\infty$，使 $s_R$ 在开卦限局部一致收敛到 $s$。

**结论。** 若常数 $c,C>0$ 使得
$$
             c|k|^{-2}\le s(k)\le C|k|^{-2},                         \tag{1}
$$
则某个 $A>0$ 满足
$$
             \lim_{L\to\infty}L^2 s(Lk)=A/|k|^2                    \tag{2}
$$
于 $\mathbb R^3\setminus\{0\}$ 局部一致成立。这里先将 $s$ 连续延拓到坐标面。沿一列二幂 $L\to\infty$，(2) 可由原格半径 $R/L$ 实现，归一化至多相差一个固定正因子的极限。[严格滑动上界](upper.md)说明所需的比较和取列次序。证明只使用轴向和面对角法向的反射正性。

## 两类截面

对 $e\in\mathcal D$、$u\perp e$，函数 $s(te+u)$ 是 $t^2$ 的 Stieltjes 函数，即对 $t\ne0$ 可写成
$$
 s(te+u)=a+\int_{[0,\infty)}\frac{\mu(d\lambda)}{t^2+\lambda},
 \qquad a\ge0,\qquad \int\frac{\mu(d\lambda)}{1+\lambda}<\infty,
 \qquad\mu\ge0 .                                                      \tag{3}
$$
先仅要求对几乎每个 $u$，且只取 $te+u$ 不在坐标面上的 $t$。轴向见[子列稿 §6][energy]。下面核实面对角方向，尤其是截面穿过坐标面时两段使用同一个测度。

在次临界模型，定 $p+q,b$，则
$$
       g_\beta(p,q,b)+g_\beta(p+\pi,q+\pi,b)                         \tag{4}
$$
是 $\omega(p-q)=2(1-\cos(p-q))$ 的 Stieltjes 函数。确实，[子列稿 §2][scale]中
$$
 c_m=\sum_{n,z\in\mathbb Z} e^{-i((p+q)n+bz)}
                         G_\beta(n+m,n-m,z)
$$
有 $c_m=\int_{[0,\rho_\beta]}\lambda^{|m|}\,\nu(d\lambda)$，$\rho_\beta<1$。将 $\sum_m e^{-i(p-q)m}c_m$ 乘二得到 (4)，单个几何级数给
$$
          \frac{1-\lambda^2}{(1-\lambda)^2+\lambda\omega(p-q)}.
$$
这包括 $\lambda=0$ 的常数项。取 $e=(e_1-e_2)/\sqrt2$ 时 $(p,q,b)=(te+u)/R$，自变量可换为 $R^2\omega(\sqrt2t/R)/2$，趋于 $t^2$。其余面对角方向由坐标置换和翻号给出。

为同时取得临界极限与放大极限，可沿[子列稿 §2][scale]中实现 $g$ 的次临界序列，在每个 $R$ 先取足够接近临界的 $\beta_R$，使 $g_{\beta_R}(k/R)/\chi_R$ 与 $s_R(k)$ 的差在一列穷竭开卦限的紧集上趋零。紧集可取增长足够慢，使 $|k|/R\to0$ 一致成立。对每个固定有界 $k$，(4) 的第二项除以 $\chi_R$ 后因红外界趋零。固定一般的 $u$，直线 $te+u$ 只在有限多个 $t$ 碰坐标面。任取其余某个 $t_0>0$，(4) 归一后在相应自变量上的值有界，故在自变量 $1$ 的值也有界。将测度乘 $(1+\lambda)^{-1}$，在 $[0,\infty]$ 弱抽取，常数项视作无穷点原子。核 $(1+\lambda)/(z+\lambda)$ 在 $z>0$ 的紧子集上一致连续到两端。于是对这一整条直线上所有适用的 $t$ 同时得到 (3)。

## 坐标面上的连续延拓

由 (3)，在 $e\cdot k\ne0$ 上有分布导数估计
$$
                  |\partial_e s(k)|\le 2s(k)/|e\cdot k|.            \tag{5}
$$
的确，在几乎每条平行线的同一表示中微分，再用 Fubini。穿过其他坐标面的有限个漏点不产生跳跃项。给定 $k_0\ne0$，选取最大绝对坐标的下标 $i$。使用 $e_i$ 和两个 $(e_i\pm e_j)/\sqrt2$，各选使内积绝对值较大的符号，得到一组基，在 $k_0$ 的固定比例邻域上其内积均有 $c|k_0|$ 下界。由 (1)、(5)，$s$ 有唯一局部 Lipschitz 代表，且
$$
                         |\nabla s(k)|\le C'|k|^{-3}                 \tag{6}
$$
几乎处处成立。横频用一般的 $u$ 逼近，按 (3) 的紧性再取极限，使 (3) 适用于任意 $u$。此结论包括穿过原点的轴。所有格立方对称性均保留。

## 两个斜率

对 $e\in\mathcal D$，$t^2s(te)$ 随 $t>0$ 非减，由 (1) 有正有限极限 $A_e$。设轴向极限为 $A$，面对角极限为 $B$。任意 $L\to\infty$ 都可由 (1)、(6) 取子列，使 $L^2s(Lk)$ 在穿孔空间局部一致趋于 $S(k)$。极限具有同样的 (1)、(3)、(6)，且
$$
             S(te)=A_e/t^2,\qquad
             \lim_{t\to\infty}t^2S(te+u)=A_e \quad (u\perp e).
$$
后一式由 (6) 得到，左边的有界横移误差为 $O(|u|/t)$。

固定 $u\ne0$，记 $h(z)=S(\sqrt z\,e+u)$。上面的高频极限与 (3) 表明常数项为零，测度总量为 $A_e$。Cauchy–Schwarz 给
$$
        \left(\frac1h\right)'(z)
           =\frac{\int(z+\lambda)^{-2}\mu(d\lambda)}{h(z)^2}
           \ge 1/A_e .                                              \tag{7}
$$
故 $1/S(te+u)-t^2/A_e$ 随 $t^2$ 非减，连续包含 $t=0$。当 $u=0$ 时由轴上公式直接成立。

在平面 $k_3=0$，从 $(0,q,0)$ 沿第一坐标增加到 $(p,q,0)$，得 $S(p,q,0)\le A/(p^2+q^2)$。取 $p=q\ne0$ 得 $B\le A$。换成该平面的两个正交对角坐标重复，取轴上点得 $A\le B$。由此
$$
                        F(k)=1/S(k)-|k|^2/A
$$
沿每个 $e\in\mathcal D$ 都随该坐标的平方非减。连续取 $F(0)=0$。逐轴增加可见 $F\ge0$。在二维坐标面内令 $p,q\ge0$，保持 $p+q$ 固定，把 $|p-q|$ 增至 $p+q$，终点在一条轴上，故 $F(p,q,0)\le0$。于是 $F$ 在三个坐标面上均为零。对 $(p,q,b)$ 保持 $b$ 固定，同样走到 $(p+q,0,b)$，可得 $F\le0$ 于全空间。翻号由格对称处理。这说明每个子列极限都是同一个 $A/|k|^2$，证明 (2)。

[scale]: ../../20261211-critical-magnetic-path/paper/scale.tex
[energy]: ../../20261211-critical-magnetic-path/paper/energy.tex
