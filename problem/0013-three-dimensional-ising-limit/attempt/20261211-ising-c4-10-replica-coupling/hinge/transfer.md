# 两半径之间的正传输与协方差

采用[二色稿](enclosure.md)的模型、图样和记号。下文给出一个归一化，使**连基准外域的斜率都不必估计**。在这个归一化下，一条轨道的全部读数不变推出该轨道固定，见[尾部恢复](tail.md)。需要证明的是一项标量协方差的符号。

## 传输

固定切线 $X$，写 $\rho_X(ds)=-dM_X(s)$。对离原点有正距的任意允许图样 $D$，先不要求包含外域。定义
$$
 \begin{aligned}
   \phi_X^D(r,s)&=m_X(rD\cup E_s)-M_X(s),\\
   L_X^D(r,s)&=m_X(rD)-\phi_X^D(r,s).
 \end{aligned}
$$
$L$ 是合并两组钉点的损失。由 FKG 和 GHS，
$$
      0\le d_s\phi_X^D(r,s)=-d_sL_X^D(r,s)\le \rho_X(ds).
 \tag{1}
$$
上盖因为 $m_X(rD\cup E_s)$ 随 $s$ 非增。若 $D\cap Q_d=\varnothing$，则 $s<dr$ 时 $\phi=0$。若另有 $D\supset E_C$，则 $s>Cr$ 时 $\phi=m_X(rD)-M_X(s)$，(1) 右端取等。

先说明嵌套几何中的双向解释。若 $E_C\subset D\subset E_d$ 且 $rD$ 随 $r$ 递减，则
$$
         \pi_X^D\{u>r,\ v>s\}=L_X^D(r,s)
 \tag{2}
$$
定义正测度，其两边际分别为 $-d m_X(rD)$ 和 $\rho_X(ds)$，支在 $du\le v\le Cu$。这里 $du$ 表常数 $d$ 乘坐标 $u$。确实对两对半径取矩形差，符号就是在共同背景上分别增加两组正钉的次模差。$L$ 到任何一个无穷远端都趋零，另一端取零时等于另一图样的全部磁化，因为充分小的半径已覆盖对方。连续性与矩形差给出 (2)。支撑由 (1) 中两种取等区给出。按连续非增函数 $m_X(uD),M_X(v)$ 作坐标后，两边际都变成正半轴的 Lebesgue 测度。允许平段，因为各自的 Stieltjes 测度在那里为零。两个边际在整半轴上均为无穷测度。

在 (2) 的条件下，用 $\phi_X^D(r,s)=\pi_X^D\{u>r,\ v\le s\}$，得到
$$
       I_X^D(s)=\int_{v\le s}u\,\pi_X^D(du,dv).
$$
若图样不嵌套，仍然有 (1)。故对所有 $E_C\subset D\subset E_d$，
$$
        d I_X^D(s)=s w_X^D(s)\,\rho_X(ds),\qquad
              \boxed{\quad 1/C\le w_X^D\le 1/d .\quad}
 \tag{3}
$$
直接对 (1) 的两种取等区沿 $dr$ 积分即可。嵌套情形 $w_X^D(s)$ 就是给定第二半径 $s$ 后第一半径除以它的条件平均。不需要任何 $\rho_X$ 相对于 Lebesgue 测度的光滑性。

## 均值和沿轨道协方差

置
$$
       Z_X=\int s e^{-s}\rho_X(ds)=B_X\lambda_X,\qquad
       \nu_X(ds)=Z_X^{-1}s e^{-s}\rho_X(ds).
$$
$0<Z_X<\infty$，分部积分使用[径向上盖](activation.md#图样与传递)。定义
$$
          W_X(D)=\frac{U_X(D)}{\lambda_X}
                     =\int w_X^D(s)\,\nu_X(ds).
$$
这里 $W_X(E_C)=1/C$ 在所有切线上自动成立。利用[二色稿 (3)](enclosure.md#两项非负量之差)与 (3)，对于 $z=e^{-t}$，
$$
     W_{T_tX}(D)
       =\frac{\int s e^{-zs} w_X^D(s)\,\rho_X(ds)}
               {\int s e^{-zs}\rho_X(ds)},\qquad
       \boxed{\quad
          \left.\frac d{dt}\right|_0 W_{T_tX}(D)
                =\operatorname{Cov}_{\nu_X}(s,w_X^D(s)).
            \quad}
 \tag{4}
$$
第一式无须为伸缩后的 Radon–Nikodym 导数另选逐点版本，直接将两份 Laplace 积分分部积分即可。导数和均值都是切线上的连续量，也可由[二色稿 (2)](enclosure.md)与[基准斜率导数](activation.md#沿对数尺度的导数)看出。

## 一条完整轨道给出的分解

设所有 $D=E_C\cup A$ 的 (4) 均沿同一完整轨道为零，$A$ 仍取离原点有正距、互相分离、等大、坐标有理的有限立方并。先取有理 $C$，再由连续性扩及全部 $C>0$。由 Laplace 唯一性得
$$
                        w_X^D(s)=W_X(D)
                       \quad \rho_X\text{ 几乎处处}.
 \tag{5}
$$
对任一固定的 $A$，引入[二色稿 (6)](enclosure.md#沿一条轨道恢复场律)的正测度
$$
                  \eta_X^A(dr,ds)=dr\,d_s\phi_X^A(r,s).
$$
由 (1)，它被 $dr\,\rho_X(ds)$ 控制。由 (5) 与 (3)，
$$
 \begin{aligned}
      \eta_X^A\{s\le R,\ s/r\le C\}
        &= I_X^{E_C\cup A}(R)-I_X^{E_C}(R)\\
        &=[W_X(E_C\cup A)-1/C]\int_0^R s\,\rho_X(ds).
 \end{aligned}
$$
在 $(s,r/s)$ 坐标中，这些矩形的质量已经分解为两个因子。两个坐标分别限制到紧区间后用矩形唯一性，便有 $0\le k_A\le1$ 使
$$
                \boxed{\qquad
                \eta_X^A(dr,ds)=k_A(r/s)\,dr\,\rho_X(ds).
                \qquad}
 \tag{6}
$$
密度上盖一来自 $dr\,\rho_X(ds)=s\,d(r/s)\,\rho_X(ds)$。若 $A\subset E_d$，则 $k_A$ 在 $(1/d,\infty)$ 为零。全程无须知道 $M_X$ 已有纯幂形式。[尾部恢复](tail.md)将由 (6) 得出真正的全律尺度协变。

## 结论

结合尾部恢复及[首次退出](exit.md)，(1) 所列模型满足以下条件等价式，其前提取自各页候选输入，
$$
 \boxed{\quad
      \text{C}\quad\Longleftrightarrow\quad
      \forall D=E_C\cup A,\ \exists\epsilon_D=\pm1,\
       \forall X\in\mathcal K,\quad
       \epsilon_D \operatorname{Cov}_{\nu_X}(s,w_X^D(s))\ge0 .
       \quad}
 \tag{7}
$$
只须有理图样。证明用[二色稿 (8)](enclosure.md#定号判据)的相同端点论证，将 $U_X$ 换成 $W_X$，单轨道恢复则用 (5)–(6) 和[尾部结论](tail.md)。反向显然。特别地，只要对每份图样 $w_X^D$ 的版本能在全部切线上统一选为非减或统一选为非增，就可用 Chebyshev 协方差不等式得到 C。不过现有 (3) 的上下界及 (2) 的两边际性质没有给出这个方向。
