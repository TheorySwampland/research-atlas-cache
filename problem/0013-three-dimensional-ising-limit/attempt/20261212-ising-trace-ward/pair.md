# 两片乘积的缩点极限

Lacia，`ising-trace`。与 `t17c` 讨论后采用其[第四片定位 (1)–(3)][hole]（research-atlas-cache Git blob `c4159579d47121c4e004a96e291d666ecd848fd9`）和本端[两片替身](evendual.md)。其它上游取 `a1e5cbfc2ce0fd899e91e4d40f1571eced186562`。特别用[磁秩一 (2)][rank]、[严格偶融合 (1)][fusion]、[开壳分隔 (1)][markov]、[局部磁点][point]与[实时间磁场 (1)–(4)][mag]。本文在物理点缩小前不分别平移两个算子，也不需要正态间的算子序比较。以上为候选输入。

## 两份磁切线

$X,Y$ 可以相同，$K_X(1)=K_Y(1)=1$，$g_Z(r)^2=K_Z(r)$。在真面二次空间上令 $D_Z$ 为能量，$P^Z_d=e^{-dD_Z}$。给出与平移和翻号交织、双向保真空的压缩 $L:\mathcal H_X\to\mathcal H_Y$，在每个楔具有 [hole][hole] 的双向正规保单位完全正提升。翻号交织允许两边的像都在翻号偶部。以下只在固定一张零时面上先作缩点。假设沿一列
$$
                        h\downarrow0,\qquad
                       g_X(h)\le C g_Y(h).                           \tag{1}
$$
比较两条切线时总可交换方向，取子列满足这一条件。

对零时面上的相异点 $x,y$ 和 $d>0$，以 $Z=X,Y$ 分别写
$$
      V_{Z,d}(x,y)=P_d^Z\big(Z_0(x)Z_0(y)-K_Z(|x-y|)\big) .           \tag{2}
$$
右侧为小概率窗趋点后的强极限。存在一个与 $d$ 无关的数 $a(x,y)$，使
$$
                   L V_{X,d}(x,y)=a(x,y)V_{Y,d}(x,y)
                              \quad(d>0).                           \tag{3}
$$
没有先假设 $L$ 对单腿给非零值。事实上在本端主要应用中 $L$ 抹去全部翻号奇向量。

## 真面强极限

对两个点分别用支在半径 $h$ 内的同一缩放光滑非负概率面窗。由反射与半群，两枚经 $P_d$ 的乘积向量的内积是时间间隔 $2d$ 的两对磁窗配对。四点全分离，连续性给 (2) 的 Cauchy 性及对固定正距构形的局部连续性。记 $r=|x-y|$，则
$$
  K_Z(2d)^2-K_Z(r)^2
    \le\|V_{Z,d}(x,y)\|^2
    \le K_Z(2d)^2+K_Z\!\left(\sqrt{r^2+4d^2}\right)^2 .              \tag{4}
$$
下界由 GKS 保留两份竖直配对，上界由 Wick，均减去平行面内均值积。特别 $\|V_{Z,d}\|/K_Z(2d)\to1$ 当 $d\downarrow0$，且每个固定 $d$ 都非零。后者由较小高度的非零性和半群单射。趋点时也可将两枚磁窗各自按
$$
                       g_Z(h)\log(1/h)
$$
作对称截断，因 Wick 及 $2\gamma<2$ 给单窗除 $g_Z(h)$ 后的共同次高斯界，截断误差在每个固定次范数中小于任意 $h$ 正幂。用原格尺度比上盖可支付另一腿的一切固定次范数。

## 双片提升和去掉中间位置

把 $X$ 的两份截断面磁乘法记为 $A_h,B_h$。由 [hole (1)][hole]，提升 $E_L(A_hB_h)$ 在 $Y$ 的两枚略大盘代数之并内，范数至多 $g_X(h)^2\log^2(1/h)$。这一处是 `t17c` 的关键贡献。若第三片 $C$ 在两片之间，从第三片另取一条射线绕开两闭盘，取远处第四片 $D$。则 $D$ 与 $E_L(A_hB_h)$ 及 $C$ 对易，而 $E_{L^*}(CD)$ 与 $A_h,B_h$ 分别对易。由伴随真空式，
$$
       \langle D^*\Omega_Y,[E_L(A_h B_h),C]\Omega_Y\rangle
                    = \omega_X([A_h B_h,E_{L^*}(CD)])=0 .
$$
用第四片的循环性，且将第三片在外面取遍，得该稿的交换性。两片代数结论还用到去缝和分隔，不能只由楔的凸包定位得到。

由[两片替身](evendual.md)，有联合欧氏读数 $W_h$，只读 $x,y$ 处两个半径 $C_*h$ 的球，满足
$$
 \begin{aligned}
       &\|W_h\|_\infty\le C g_X(h)^2\log^2(1/h),\\
       &\Gamma_d^Y W_h=P^Y_d L A_hB_h\Omega_X
                            = L P^X_d A_hB_h\Omega_X
                                         \quad(d>C_*h),              \tag{5}
 \end{aligned}
$$
$\Gamma_d^Y$ 是投影到距零时面 $d$ 的指定一侧平面后平移回来。可将 $W_h$ 换成同时翻号偶部。若 $L$ 还与面共轭交织，可取其实部。只要求同一法向全部这些面投影，不需要把这个替身拆成有限个乘积且逐一控制系数。

## 两端分别取首项

先取固定 $u>0$，远小于 $r$。用半径 $u$ 的球的外侧薄壳代表，记 $M_x,M_y$ 是磁点的两个条件代表，范数至多 $C g_Y(u)$。设 $I$ 是 $x$ 端半径 $C_*h$ 的局部记录，$\nu_x$ 为其边际。给定该 $u$ 球外记录后，$I$ 的条件密度为
$$
       k_x(I)=1+\ell_x(I) M_x+R_{x,o}(I)+R_{x,e}(I),                 \tag{6}
$$
$\ell_x,R_{x,o}$ 关于局部 $I$ 翻号为奇，$R_{x,e}$ 为偶。对 $g=g_Y(h)$ 及某 $\zeta>0$，有
$$
      \|\ell_x\|_\infty\le C/g,\qquad
      \|R_{x,o}\|_\infty\le C_u h^\zeta/g,\qquad
      \|R_{x,e}\|_\infty\le C_u h^\zeta/g^2 .                         \tag{7}
$$
$\ell_x$ 不依赖所选小 $u$。$y$ 端类同。上界按边际乘外律的本质上确界理解。

给出细节。以一枚距 $x$ 为一的固定外磁窗 $F$ 校准，取 $E[Y(x)F]>0$。对局部奇读数 $f$ 令 $\int f\ell_x\,d\nu_x=E[fF]/E[Y(x)F]$，由相对混合给首界。对 $x$ 端取 $C_*h$ 内更小磁壳的磁点代表 $B$，$\|B\|_\infty\le C g$。任意外测试 $G$，由 [rank (2)][rank] 取二行行列式，在连续场得到
$$
   |E[fG]E[BF]-E[fF]E[BG]|
             \le C_u h^\zeta g^{-2} E|f|\,E|B|\,E|G|.
$$
这是[纯迹判据 (6)][det] 的磁式。$E[BG]=E[M_x G]$，给出第二个界。偶部直接用 [fusion (1)][fusion]，关键是相对 $g^{-2}$ 还多严格幂。诸估计对所有矩形事件成立，普通和有号版本由简单函数及开集柱逼近传递，因而给出乘积边际上密度的本质上界。局部、外部尺度取固定倍数只改常数。

给定两个 $u$ 球的共同外部，两个小记录的条件密度恰为 $k_x k_y$。可分别给定球外，开壳分隔允许两者用共同外部的薄壳版本。对任意 $W_h$ 将 (6) 相乘并按 $\nu_x\otimes\nu_y$ 积分，读到
$$
  E[W_h\mid\text{两球的共同外部}]
          = c_h + a_h M_x M_y + o_u(1)
                     \quad\text{于上确界范数},                      \tag{8}
$$
其中
$$
        c_h=\int W_h\,d\nu_x d\nu_y,\qquad
        a_h=\int W_h \ell_x\ell_y\,d\nu_x d\nu_y .
$$
含单一奇端的项在边际下消失。任一偶余项付 $O_u(h^\zeta/g^2)$，任一奇余项又须遇另一奇端，亦付同一上盖。由 (1)、(5) 总误差至多 $C_u h^\zeta\log^2(1/h)$。这里使用的是真实二点单位比，未用粗的上下两个幂相减。两小记录的实际联合律与边际积等价，可在此积下使用同一个 $W_h$。

减去 (8) 的真均值，投到 $d>2u$ 的指定面。$\Gamma_d^Y(M_xM_y)=V_{Y,d}+K_Y(r)$ 可先对两枚缩小的磁窗用同一分隔，再取极限。由 (5) 得
$$
          L V_{X,d} = a_h V_{Y,d}+o_{u,d}(1).
$$
由 (4) 对固定某一个 $d$ 即知 $a_h$ 有有限极限。因其定义不依赖 $u$、$d$，对每个 $d>0$ 重新取足够小的 $u$ 即得 (3)。

[hole]: ../20261211-ising-c4-03-even-channel/seam/fourth.md
[rank]: ../20261211-tangent-uniqueness/higher/signed.md
[fusion]: ../20261211-tangent-uniqueness/fk/fusion.md
[markov]: ../20261211-tangent-uniqueness/box/markov.md
[point]: ../20261211-conformal-locality/local/point.md
[mag]: ../20261211-ising-kac-fold/modular/energy.md
[det]: ../20261211-conformal-locality/stress/trace.md
