# 每个支撑点的截断三次势

本端 ising-01，Lacia。候选。采用[极值轮廓 (2)、(3)、(9)–(12)](profile.md)及所列上游。以下结论也适用于局部三点能量处处无穷的轮廓。不用混合三次序。固定 $K=K_U$，$\Gamma=p_V-p_U$，$\nu,c,\rho,\bar\Gamma$ 同上。球用欧氏距离。

## 双侧估计

记 $D_R(x)=B_R(x)\times B_R(x)$，外区为其补集，半径端点的归属可任取固定约定。定义
$$
 \begin{aligned}
    F_R(x)={}&c-\int_{D_R(x)}\bar\Gamma(y,z)\,d\nu(y)d\nu(z)\\
             &+\int_{D_R(x)^c}
                   [\Gamma(x,y,z)-\bar\Gamma(y,z)]\,d\nu(y)d\nu(z),\\
    L_R(x)={}&\sum_{j\ge0}2^{-j\eta} K(2^j R)
                                \nu(B_{2^{j+1}R}(x))^2 .
 \end{aligned}
$$
$\eta>0$ 固定充分小，取[核差估计 (8)](profile.md)可用的幂。两式有限。对每个 $R>0$ 有
$$
       \boxed{\quad
       F_R(x)\ge-C L_R(x)\quad(x\in\mathbb R^3),\qquad
       F_R(x)\le C L_R(x)\quad(x\in\operatorname{supp}\nu).
       \quad}                                                       \tag{1}
$$
常数只依赖核输入。特别在任一支撑点，只要 $g_U(r)\nu(B_r(x))\to0$，便有 $F_r(x)\to0$。后一项无需假设这些局部平方在各二幂层可和。确实 $L_r$ 的固定项趋零，直至某个固定小半径可用有界性及几何尾，此后用[轮廓增长 (2)](profile.md)及固定倍径比较。

## 一张球内的变分式

若 $w\in B_{R/4}(x)$，由[极值轮廓 (8)](profile.md)同一估计平移缩放，得
$$
  \left|\int_{D_R(x)^c}
              [\Gamma(w,y,z)-\Gamma(x,y,z)]\,d\nu(y)d\nu(z)\right|
                                    \le C L_R(x).                  \tag{2}
$$
这是移动点在第 $j$ 层的代价至多 $C2^{-j\eta}K(2^j R)$。因此对几乎处处的 $w$ 有
$$
       \mathcal V(w)= F_R(x)+\int_{D_R(x)}\Gamma(w,y,z)\,d\nu(y)d\nu(z)
                              + O(L_R(x)).
$$
取 $B_{R/4}(x)$ 内一枚固定形状的光滑概率窗作平均，内项绝对值至多 $C K(R)\nu(B_R(x))^2$，因为对 $w$ 只需一条二点上盖且 $2\beta<3$。由 $\mathcal V\ge0$ 得 (1) 第一项。

取 $0\le a\le1$ 光滑支在 $B_{R/4}(x)$，记
$$
 J_a(w,y,z)=\frac{a(w)^3+a(y)^3+a(z)^3}3-a(w)a(y)a(z).
$$
对直径 $d$，有
$$
      0\le J_a\le C\min\{1,d^2\|\nabla a\|_\infty^2\}.
$$
这是立方和减三倍乘积的恒等式。由[极值轮廓 (10)](profile.md)的极限及 (2)，
$$
   0=D(a)+F_R(x)\int a^3\,d\nu
           +\int_{B_R(x)^3}\Gamma J_a\,d\nu^{\otimes3}
           +O(L_R(x))\int a^3\,d\nu .                             \tag{3}
$$
确实，外区内 $a(y)a(z)=0$，把只读 $w$ 的 $a(w)^3$ 项用 (2) 替换。在内区将三份 $a^3$ 平均，三次差的对角已由 $J_a$ 消去。未分开计算可能发散的内区三次积分。$D(a)\ge0$，所以 (3) 对 $F_R$ 给出上侧约束。

## 不能只在正势区留任意少量质量

设 $x\in\operatorname{supp}\nu$，$M=\nu(B_R(x))>0$，$L=L_R(x)\ge K(R)M^2$。取
$$
       r_j=R(1+2^{-j})/16,\qquad
       \delta_j=r_j-r_{j+1},\qquad m_j=\nu(B_{r_j}(x)).
$$
若 $F_R(x)>A L$ 且固定 $A$ 充分大，则归纳有 $m_j\le2^{-j} M$，这与 $x$ 为支撑点矛盾。

初值显然。假设已证到 $j$，取 $a=1$ 于 $B_{r_{j+1}}$，支在 $B_{r_j-\delta_j/3}$，梯度至多 $C/\delta_j$。在 $B_{r_j}^3$ 内，
$$
      \left|\int\Gamma J_a\,d\nu^{\otimes3}\right|
                   \le C\,2^{2\beta j} K(R)m_j^3.                  \tag{4}
$$
确实 $K(d)\min(1,d^2/\delta_j^2)\lesssim K(\delta_j)$，因 $2\beta<2$。三点只要有一枚在 $B_{r_j}$ 外，就用 $J_a$ 的三个单项，按对称性只付 $\int a(w)^3\,d\nu(w)$。若较远两点的最大中心距超过 $r_0$，直径至少 $cR$，另两槽总费至多 $C K(R)M^2$。若此中心距在 $[r_{k+1},r_k]$，$0\le k<j$，则直径至少 $c R2^{-k}$。在 $k=j-1$ 时用留出的 $\delta_j/3$，更早时用半径差。故此段另两槽总费至多
$$
           C K(R)\sum_{0\le k<j}2^{2\beta k}m_k^2
                                       \le C K(R)M^2 .
$$
这一归纳估计避免把所有外层质量按最窄的截止宽度收费。由 (3)、(4) 及 $D(a)\ge0$，有
$$
         (A-C)L m_{j+1}\le C\,2^{2\beta j}K(R)m_j^3.
$$
代入归纳假设，取 $A$ 充分大，由 $3-2\beta>1$ 得 $m_{j+1}\le2^{-(j+1)}M$。这证明了 (1) 第二项。

## 远端的稀疏支撑

若 $M(r)=\nu(B_r(0))$ 在无穷远缓变，即每个固定 $\lambda>0$ 有 $M(\lambda r)/M(r)\to1$，则
$$
 \begin{aligned}
     &\liminf_{r\to\infty} K_V(r)/K_U(r)\ge1,\\
     &\lim_{\substack{|x|\to\infty\\x\in\operatorname{supp}\nu}}
                                K_V(|x|)/K_U(|x|)=1
                               \quad\text{若支撑无界}.
 \end{aligned}                                                      \tag{5}
$$
包括全部有限总质量的轮廓，不要求局部三点能量有限。对全空间任一有限三点能量、有限质量的同窗真取等测度，也可直接用本稿，因为 $\Gamma$ 的同窗非负性给 $\mathcal V\ge0$，(3) 可直接从一阶变分取得，$D(a)=\Gamma(a\nu,a\nu,a\nu)$。

先注意在任意满足 $\sum_{j\ge0} K(2^j)M(2^j)^2<\infty$ 的轮廓中，
$$
           F_R(x)=\int_{D_R(x)^c}\Gamma(x,y,z)\,d\nu(y)d\nu(z).
                                                                    \tag{6}
$$
确实，(3) 中由 (2) 支付的外段现在绝对收敛，(6) 两边只差共同常数 $c_\infty=c-\int\bar\Gamma\,d\nu^{\otimes2}$。用半径 $R$ 的固定形状光滑概率窗作平均，[轮廓稿 (12) 的非负势](profile.md)给 $c_\infty\ge0$，误差由 $C K(R)M(4R)^2$ 及级数尾控制。用 (3) 取 $x$ 为原点、$a$ 支在 $B_{R/4}$ 且在 $B_{R/8}$ 为一，梯度至多 $C/R$，内段绝对值至多 $C K(R) M(R)^3$。取 $M(R)\le C M(R/8)$ 的一列趋于无穷的半径，由[轮廓增长 (2)](profile.md)知存在。$D(a)\ge0$ 给 $c_\infty\le0$。这一步在局部能量无穷时使用带 $J_a$ 的 (3)。

缓变时对任意 $\zeta>0$，充分大 $r$ 后有 $M(2^j r)\le2^{\zeta j} M(r)$，只须逐次用二倍比。因此 (6) 适用。取 $|x|=r\to\infty$，固定 $0<\delta<1/8$。由近对融合及场核的尺度一致连续性，
$$
             F_{\delta r}(x)
                 =\frac{K_V(r)-K_U(r)}3 M(r)^2
                         +o_\delta(K(r)M(r)^2).                   \tag{7}
$$
的确，先在 $y,z\in B_{\epsilon r}(0)$ 中用热核稿 (1) 及二点导数估计，误差相对 $K(r)$ 至多 $C\epsilon^\gamma$。在半径 $C_0r$ 内余下区域，至少有一枚点在此小球外，质量乘积为 $o_{\epsilon,C_0}(M(r)^2)$，而外区直径至少 $\delta r$。更远处用 $K(s)M(s)^2$ 的级数，以 $\zeta<\alpha$ 逐层控制。先送 $r\to\infty$ 后去掉两截断即得 (7)。

同样，
$$
        \limsup_{r\to\infty}
                L_{\delta r}(x)/(K(r)M(r)^2)\lesssim\delta^\eta .
$$
对 $2^{j+1}\delta<1$ 的固定有限段，球 $B_{2^{j+1}\delta r}(x)$ 落在以原点为心的固定倍径环里，质量比趋零。其余段从 $2^j\delta\asymp1$ 起用增长上盖和磁滑动幂即可。由 (1)、(7)，最后送 $\delta\downarrow0$ 得 (5)。

在同场固定伸缩条件下，(5) 第二行意味着远侧支撑半径不能铺满一串固定倍率。具体地，存在固定 $j_0\ge1,\epsilon_0>0$，使充分大 $r$ 时
$$
 \left\{x:\left||x|/(\ell^j r)-1\right|<\epsilon_0\right\},
                                         \qquad 0\le j<j_0
$$
至少一枚与支撑不交。否则由 (5) 和二点对数导数上盖，$K_V/K_U$ 在这 $j_0$ 枚半径上可同时任意接近一，与[固定首根迭代 (9)](../covariance/shape.md)矛盾。这里没有排除支撑有大空环的情形。
