# 一根纵窗下的正图与联合实边

固定题定临界最近邻模型，逐条实际磁切线。采用[正切口 (1)–(6)](../generator/cut.md)、06 [法向截宽 (1)–(4)](../../20261211-c4-06-exterior-response/jet/slit.md)、[两片导数 (1)–(5)](column.md)和 07 [四分之一圈 (1)–(8)](../../20261211-ising-c4-07-radial-comparison/pole/diamond.md)的候选前提。这里给 07 稿 (7) 到 (8) 所需的正图。第二步只在实轴搬动磁场，不搬动与剖面荷的整个对易子。

## 截宽残差

用 $2du\,dv-dy^2$ 和相位 $au+bv-ky$。$E=1+a+b$，普通能量为 $D=(a+b)/\sqrt2$。$b$ 与同一零面的剖面荷 $H_g$ 强对易。令 $I\Subset(0,1)$，正切口稿的密度满足
$\|\chi_q\|_{C^j}\le C_j q^{(j+1)\tau}$，$0\le\tau\le1/8$。对真实余弦、正弦组合，先按其中一枚横频 $\varepsilon q$ 说明。设
$$
    m^\sigma(\alpha,\gamma)=
       \int_I\frac{\chi_q(d)\,dd}
                 {2(\alpha-i\sigma0)(\gamma-i\sigma0)/q^2-1+d}.
$$
$T^\sigma$ 用此转移核，$T_r^\sigma$ 再乘位置截断 $\psi(u/r)$，$e^{-1}/q\le r\le e/q$，$\psi$ 实偶光滑，紧支，原点附近恒为一。对总平移实测试 $h(u,v,y)$，固定 $u,v$ 后，磁点的横测试用
$$
       \widehat f_{u,v}(k)=
        \theta((k+\varepsilon q)/q)\widehat h(u,v,k+\varepsilon q).
$$
在右端只变换横坐标。$\theta$ 实偶、光滑、零附近为一且支在 $|l|\le c$，使 $2c<\inf I$。右、左两楔包含任意横坐标，故这步不减少所需的楔余量。对两频作共轭组合时配套取这个截断。该操作在两岸负图估计里只付一次固定卷积的一次范数。远横尾用 $\widehat h$ 的迅降在任意固定负图可付任意逆幂。

把 $u$ 固定，只按 $v$ 平移涂抹，写
$$
   e^\sigma_r(u)=
      \int dv\,e^{ibv}
        (T^\sigma_r(f_{u,v})-T^\sigma(f_{u,v}))\Omega .
$$
若 $h$ 光滑紧支，允许各固定阶导数的一次范数和支撑直径至多为 $C_j q^{B_0}$，其中 $B_0$ 与阶数无关，则任意固定整数 $l,k_0\ge0$ 和 $J_0>0$ 有
$$
 \boxed{\qquad
    \sup_r\int\|E^l(r\partial_r)^{k_0}e^\sigma_r(u)\|\,du
                       \le C_{l,k_0,J_0}q^{-J_0}.
      \qquad}                                                       \tag{1}
$$
未截的两磁腿在此横窗下精确相同，因为在磁真空腿上
$Z=2ab/q^2=(m^2+k^2)/q^2\ge(1-c)^2>1-\inf I$，$m$ 是磁质量。故 (1) 在 $k_0=0$ 时给出**两截宽岸之差**的同一上盖。单个未截的纵窗磁腿未必有普通范数。

按 06 法向截宽稿 (2)，任取大整数 $j$，在正能真空腿上余项乘子可写成常数相位乘
$$
 \left(\frac{2b}{r q^2}\right)^j
        \int \widehat g_{j,k_0}(t)\,
           F^{(j)}\left(Z-1-\frac{2bt}{r q^2}\mp i0\right)
                                                  \,\frac{dt}{2\pi},
 \quad
 g_{j,k_0}(x)=x^{-j}(-x\partial_x)^{k_0}(\psi(x)-1),
$$
其中 $F(z)=\int_I\chi_q(d)/(z+d)\,dd$，边值只依 $\sigma$ 和 $b>0$。在 $\alpha$ 切换符号处无跳跃。对每个 $j\ge2$，$\widehat g_{j,k_0}$ 的任意固定次数绝对矩有限，因 $g$ 的任意阶导数可积。任选 $j\ge L$。在全实轴上
$$
     |F^{(j)}(w\pm i0)|
         \le C_{j,L}q^{(j+2)\tau}(1+|w|)^{-L}.
$$
大端直接微分，紧段把导数转给密度再在主值核处扣一次常数。于是被积乘子整体上盖为
$$
   C_{j,L} q^{-j+(j+2)\tau}
               b^j(1+b)^L(1+Z)^{-L} .                             \tag{2}
$$
这里 $1+Z\le C(1+|Z-1-2bt/(rq^2)|)(1+b)(1+|t|)$。先固定 $L>l+2$，用
$E^l\le C_l q^{2l}(1+b)^l(1+b^{-1})^l(1+Z)^l$。
在 $db\,dk\,d\rho_X(m)/b$ 内估计。$k$ 范围长 $O(q)$，质量平方积分至多多付 $C q^{2\beta-1}$，来自[磁谱累计界](../../20261211-conformal-locality/light/scalar.md)。$b<1$ 由 $j>l$ 支付，$b\ge1$ 用 $\widehat h$ 在 $v$ 的 Fourier 衰减至 $j+L+l+2$ 阶，对 $u$ 再取一次范数。所付幂不随 $j$ 增长，因为可直接用相应的 $dv\,dy$ 一次范数逐 $u$ 控制。令 $j$ 足够大即得 (1)。

## 两个方向各过一次

沿 07 四分之一圈稿 (2)，$A_i,C_i$ 是分居正、负楔的有余量实乘法经共同小平移光滑化，$F_0=\sum_i f_i\otimes h_i$ 为未磨光的联合读数。$P$ 一侧的单位方片覆盖数与 $\|F_0\|_\infty$ 均至多 $q^{B_*}$，$B_*$ 固定。先作实剖面和实横窗。对实 $|s|\le1$，移去两槽的共同推进及整体权后，$r'=e^s/q$。按 $p=(u,v)$ 写 $A_i'=U(-p)A_iU(p)$，$C_i'$ 同样。实部中出现
$$
 \begin{split}
    \Re\sum_i\int dp\ \langle A_i'\Omega,
           (T^+_{r'}H+HT^-_{r'})C_i'\Omega\rangle
     =\Re\sum_i\int dp\big\{&
         \langle T^+_{r'}\Omega,A_i'H C_i'\Omega\rangle\\
         &+\langle T^-_{r'}\Omega,C_i'H A_i'\Omega\rangle\big\}.
 \end{split}                                                        \tag{3}
$$
$T^\sigma$ 的横测试随 $p$。第二项先共轭。正岸磁场只越过 $A_i'$，负岸只越过 $C_i'$。两者在 $u$ 上的支撑外伸均为 $O(1/q)$，所以可用[正切口 (1)](../generator/cut.md)。平移光滑元保留半阶图，磁型在两槽的半阶图有界，$H$ 把光滑真空列送入该图，故型对易可由光滑向量延拓。没有要求 $e^{itH}C_i'e^{-itH}$ 还保有 $u$ 余量。

先将 $v$ 平移移回两枚磁腿。用 (1) 的 $l=2$ 与[两片导数 (1)](column.md)换为同一枚未截腿，代价对任意预定 $J$ 为 $O_J(q^{-J})$。在 (1) 中先把 $J_0$ 增加 $2B_*+2$ 即可。对相同磁腿，再用[两片导数 (5)](column.md)把 (3) 合成
$$
     \Re\int dp\,\sum_i
                \langle T^+\Omega,H A_i'C_i'\Omega\rangle
                             +O_J(q^{-J}).                           \tag{4}
$$
严格地，(5) 也在 $\operatorname{Dom}E^{1/2}(1+b)^{1/2}$ 中成立，因为平移光滑性、剖面荷半阶保图和 $b$ 对易。单个磁腿配对此图已足够，合成后整份 $u,v$ 平移涂抹使 $HT^+\Omega$ 成普通向量。这里的 $\|F_0\|_\infty$ 只乘前面的任意逆幂，后面按 $\|F_0\|_{L^2(\pi)}$ 读。在实剖面组合下取磁腿的共轭横频，图上盖及 $J$ 反射按 07 稿 (1) 的有限和使用。于是得到 07 稿 (3) 的实边输入，符号由 (8) 下方的约定给出。
