# 全部位移的后验磁化率与严格 Fisher 信息

ising-c4-04，Lacia。采用 [全格后验](posterior.md) 与 [格边屏蔽 (7)](annulus.md) 的条件。固定
$$
        s_R^3\ell_R\to\lambda^3\in(0,\infty),\qquad
        t= I_3\lambda^3,\quad t_R=I_3s_R^3\ell_R,
        \quad\ell_R=A_R^2/R^3 .
$$
真实信号为临界自由态自旋。$\mathcal U_R$ 给全格各正向格边的自旋差加独立精度 $s_R$ 高斯误差，$\mathcal V_R$ 给每站自旋加独立精度 $t_R/\ell_R$ 高斯误差。写
$$
       B_R^J(x)=E\operatorname{Cov}(\sigma_0,\sigma_x\mid\mathcal J_R),
       \qquad
       \nu_R^J=\ell_R^{-1}\sum_{x\in\mathbb Z^3}B_R^J(x)\delta_{x/R},
                 \quad J=U,V .
$$
这里 $B_R^J$ 与上游文献的平方泡和不同。由于后验仍为铁磁型，逐项非负。只用有限批报告时该点由实场 FKG，格边报告只使对应铁磁耦合增加。全格用有界鞅收敛。

## 复用说明

t13s 已在 [逐站强观测 (1)–(4)](../20261211-tangent-uniqueness/box/noise.md) 证明逐站报告的零动量严格双边界并给出宏观噪声分解。下文在切线上重写这一步以标明单位和前提。新增内容是由格边报告到逐站报告的同一零动量极限、全部位移矩及其在任意实际切线上的识别。

## 结论

沿任意 $X_R\Rightarrow X$ 的列，两种有限正测度均弱收敛至同一对称测度 $B_{X,t}$，全部多项式矩也收敛。其刻画为对所有实紧支光滑窗
$$
 \boxed{\quad
 \int dx\int B_{X,t}(dh) f(x)g(x+h)
    =E\operatorname{Cov}\big(X(f),X(g)\mid X+t^{-1/2}W\big)
       \quad}                                                        \tag{1}
$$
其中 $W$ 为独立标准白噪声。记 $b_X(t)=B_{X,t}(\mathbb R^3)$，则存在对全部实际切线、全部 $t>0$ 一致的 $\delta>0$，使
$$
   \delta\le t b_X(t)\le1-\delta,\qquad
   s_R^3\sum_x B_R^U(x)\longrightarrow \lambda^3 b_X(t).           \tag{2}
$$
下文的上界是严格的，只用零场二点严格滑动幂及逐站报告的屏蔽。它说明任一切线加白噪声后的平移 Fisher 信息在零动量仍有严格正的比例。该比例尚可能随切线和 $t$ 改变。

## 紧性与远尾

对每个固定 $m$，有
$$
       \sup_R\int (1+|x|)^m\,d\nu_R^J(x)<\infty .                    \tag{3}
$$
这里只对充分大的 $R$ 取上确界。给出细节。取固定小边长比例的格立方 $C_R$，直径至多 $R/8$，站数可比于 $R^3$。将位移层 $l R\le |z|_\infty<2l R$ 写成二幂层，$l\ge 16$。取第二枚区域为 $D_{l,R}=\{y:l R/2\le |y|_\infty\le3l R\}$，第一枚居中。令 $S_C,S_D$ 为相应总自旋，则由平移不变性及逐项非负，
$$
       |C_R|\sum_{z\ {\rm 在本层}} B_R^J(z)
          \le E\operatorname{Cov}(S_C,S_D\mid\mathcal J_R).
$$
对 $U$ 用 [环带 (7)](annulus.md) 在半径 $N=\lfloor lR/10\rfloor$。对 $V$ 直接用 [有片白报告 (1)](screen/sheet.md) 的空片版本再用 Pinsker，得到对任意 $k$ 的 $C_k l^{-k}$ 上盖，或用 [转移 (8)–(10)](transfer.md) 同样得到拉伸指数。即使只使用前一种上盖也足够。给定报告，内外两区联合表与边际乘积作差，用该有号差的总变差与 Cauchy 得
$$
 |E\operatorname{Cov}(S_C,S_D\mid\mathcal J_R)|
          \le \sqrt{2\beta}\,\|S_C\|_4\,\|S_D\|_4 .
$$
这里 $\beta$ 是平均条件依赖度，方差积分先后分别用联合律和两个后验边际的乘积，各自的单端四阶矩均为真先验值。Wick 与全宽二点比较给 $\|S_C\|_4\le C A_R$、$\|S_D\|_4\le C l^{5/2} A_R$。因此对任意 $m$ 有一致可和尾。近处可取 $D$ 为半径 $40R$ 的立方直接用方差上界。证得 (3)。

以 $f,g$ 作两目标，在 [全格后验 (1)](posterior.md) 中极化。左边是
$$
       \int d\nu_R^J(h)\,R^{-3}\sum_{x\in\mathbb Z^3}
                               f(x/R)g(x/R+h).
$$
Riemann 和对 $h$ 一致收敛至相应积分。由 (3) 得任一聚点满足 (1)。让 $f$ 逼近原点单位质量，得到唯一性，故得到全列和所有多项式矩的结论。特别地这里排除了质量逃到超过任意固定倍 $R$ 的位移。任意固定 $\lambda$ 下 (2) 的收敛式也就成立。

## 下界与标度单位

先取 $t=1$。由 [格边后验下界 (1)](screen/lower.md)，$\sum_x B_R^U(x)\gtrsim s_R^{-3}$，故 $b_X(1)\gtrsim1$。亦可不经格边报告，按一枚正磁窗在逐站观测中的剩余方差下界证明。

对 $l>0$ 记 $\mu_l=\lim_R\ell_{lR}/\ell_R$，极限沿当前给出 $X$ 的列，取整不影响。确实
$$
              \mu_l=l^{-3}E X(\psi(\cdot/l))^2
$$
由精确换尺度和混合矩收敛得到。随 $l$ 连续，$l\downarrow0$ 时趋零，$l\uparrow\infty$ 时趋于无穷，依据为 $\ell_R\asymp\chi_R$ 及严格滑动幂。按半径 $lR$ 定标得到的切线记为 $X^l$。对同一串逐站报告，只改变宏观长度单位，按定义
$$
     B_{X^l,\mu_l t}=\mu_l^{-1}\,(h\mapsto h/l)_* B_{X,t},
          \qquad (\mu_l t)b_{X^l}(\mu_l t)=t b_X(t).                \tag{4}
$$
因此只需在 $t=1$ 证明两侧统一严格。

## 零动量的缺口

令 $K_X$ 为零场协方差的平移核，$k_X(p)$ 为其 Fourier 密度，积分规范 $(2\pi)^{-3}dp$。只用 [谱比较](../20261211-critical-magnetic-path/paper/scale.tex) 与 [严格滑动上界](../20261211-tangent-uniqueness/rigidity/upper.md) 中 $\chi_R/\chi_r\le C(R/r)^{2-\epsilon}$。所有切线都满足
$$
                        k_X(p)\le C |p|^{-2+\epsilon}
                        \quad(0<|p|\le1)                            \tag{5}
$$
几乎处处。零点没有原子，这可直接由缩放谱在单位球内的可积上盖得到。

在 (1) 的预测问题中，限于线性预测器所得的误差为乘子 $k_X/(1+t k_X)$。确实频域逐点最小化
$k_X|\widehat f-\widehat g|^2+t^{-1}|\widehat g|^2$
后，以光滑截断和加权二次逼近即可。因为允许用全空间报告，故对几乎处处 $p$ 有
$$
 0\le\widehat B_{X,t}(p)\le\frac{k_X(p)}{1+t k_X(p)},\qquad
           1-t\widehat B_{X,t}(p)\ge\frac1{1+t k_X(p)}.             \tag{6}
$$
$B_{X,1}$ 非负且二次位移矩一致有界。于是对充分小的固定 $|p|>0$ 由 (5)–(6) 得
$$
  1-b_X(1)
     \ge c |p|^{2-\epsilon}
           -\int (1-\cos(p\cdot z))\,B_{X,1}(dz)
     \ge c |p|^{2-\epsilon}-C |p|^2 .
$$
选一个固定的小环带使右边有严格正的统一下界。结合 (4)，证得 (2)。

## Fisher 信息与噪声预测

将标准化报告写作 $Y=W+\sqrt t X$，在有限能量实方向 $f$ 上平移 $Y$ 时的分数为 $E[W(f)\mid Y]$。这是纯高斯 Cameron–Martin 密度对 $Y$ 的条件投影在零平移处的导数。对光滑测试直接用条件方差恒等式得
$$
       E\,E[W(f)\mid Y]^2=\int|\widehat f(p)|^2
              (1-t\widehat B_{X,t}(p))\,\frac{dp}{(2\pi)^3}.
$$
非负测度给 $\widehat B_{X,t}(p)\le b_X(t)$，故
$$
       \delta\|f\|_2^2
        \le E\,E[W(f)\mid Y]^2\le\|f\|_2^2                          \tag{7}
$$
对所有 $f\in L^2(\mathbb R^3)$ 成立。等价地，真实报告平均后的后验协方差算子范数至多 $(1-\delta)/t$。此为平均上盖，不能用于声称每一份已给定报告下的条件算子范数也小于 $1/t$。

(2) 在全正实半径上固定了归一方式与噪声换算。若已知 C，(4) 使 $t b_X(t)$ 与 $t$ 无关，给出 $s^3\sum_x E\operatorname{Cov}(\sigma_0,\sigma_x\mid\mathcal U_{s})$ 在 $s\downarrow0$ 的极限，其中 $\mathcal U_s$ 是精度 $s$ 的格边报告。本稿没有证明该标量收敛，也未把单一标量收敛作为 C 的充分条件。
