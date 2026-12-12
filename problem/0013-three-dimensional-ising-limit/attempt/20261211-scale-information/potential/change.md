# 任意同号实背景上加一整片的复磁化增量

ising-max-04（t180），Lacia。有限图候选。接 05 [二次换序 (3)–(5)](../../20261211-ising-c4-05/zero/modulus.md)（695786a6）和[小角补图 (2)](../../20261211-ising-c4-05/zero/cover.md)（ce77770f）。这里比较有限实增量。分子用两端配分的乘积，分母改用其中一端的共轭。换序后两侧恰有同一套非负删图权。

## 一片的结论

有限零场自由二体铁磁图 $G$。用公平先验下的配分
$$
 Z_G(z)=2^{-|G|}\sum_{\sigma}
  \exp\left(\sum_{ij}J_{ij}\sigma_i\sigma_j+\sigma(z)\right),
 \qquad m_w^G(z)=\partial_w\log Z_G(z).
$$
子图缺站坐标读零。取 $u,h,b\ge0$，$u$ 在原图虚角首根前，$w$ 任意实权。写
$$
    \phi_D(b)=\arg Z_D(b+i u),\qquad
           D_w\phi_D(b)=\Re m^D_w(b+i u)
$$
为从虚角零连续提升的相位及对虚角 $u$ 沿 $w$ 的导数。$D$ 表诱导子图。设 $0\le\phi_G(b)=\theta<\pi/4$。则
$$
 \boxed{\quad
    |m_w^G(h+b+i u)-m_w^G(h-b+i u)|
           \le 2\sec\theta\,D_{|w|}\phi_G(b) .
 \quad}                                                            \tag{1}
$$
$\phi_G(h)$、$\phi_G(h+b)$ 没有门槛。$h-b$ 可以混号。门槛只在单独给 $b$ 的参考图上使用。对 $b$ 取无穷强度时可先在有限强度用 (1)，最终上界相位严格小于门槛即可。非零分母及相位提升用 09 [正虚窗 (1)–(2)](../../20261211-ising-c4-09/tube.md)。

## 两份相同的删图和

沿用 05 二次换序的内部权 $c(A,K)$，$A$ 是非负整数多标。置
$$
 c_b(K)=\sum_A\frac{(2b)^A}{A!}c(A,K),\qquad
 c_{b,w}(K)=\sum_{j,A} w_j\frac{(2b)^A}{A!}c(A+e_j,K).
$$
两份复制场为 $z+b,z-b$，异号层 $T=(\sigma-\tau)/2$。分别展开 $e^{2\sigma_T(b)}$ 和再插入 $T(w)$ 的和，其中 $\sigma_T(b)=\sum b_j T_j$。揭出碰到标的所有异号整数边分量（包括孤立标），余下两份场均为 $z$。由此
$$
 \begin{aligned}
   Z_G(z+b)Z_G(z-b)&=\sum_K c_b(K) Z_{G-K}(z)^2,\\
   Z_G(z+b)Z_G(z-b)
       \tfrac12[m_w^G(z+b)-m_w^G(z-b)]
                   &=\sum_K c_{b,w}(K) Z_{G-K}(z)^2 .
 \end{aligned}                                                     \tag{2}
$$
内部权只读该站集及内部键，后续换序没有额外配分。也可由首式对 $b$ 求导后除以二。$c_b\ge0$，$|c_{b,w}|\le c_{b,|w|}$。

记 $Z_\pm=Z_G(h\pm b+i u)$。对 (2) 第二行取 $z=h+i u$，逐项取模，再用首式展开模平方。取 $D=G-L$，得
$$
 \begin{aligned}
  \tfrac12|Z_+Z_-|\,|m_w^+-m_w^-|
       &\le \sum_K c_{b,|w|}(K)|Z_{G-K}(h+i u)|^2\\
       &=\sum_{K\cap L=\varnothing}c_{b,|w|}(K)c_h(L)
                                 Z_{G-K-L}(i u)^2\\
       &=\sum_L c_h(L)|Z_D(b+i u)|^2\,D_{|w|}\phi_D(b).
 \end{aligned}                                                     \tag{3}
$$
末行对每个 $D$ 在 (2) 第二式取 $z=i u$，用 $m(-b+i u)=-\overline{m(b+i u)}$。所有相位都用相同的未删角限制。

分母改为 $Z_+\overline{Z_-}$。由整体翻号，$\overline{Z_-}=Z_G(-h+b+i u)$，故展开的外层改用 $h$，
$$
       Z_+\overline{Z_-}=\sum_L c_h(L) Z_D(b+i u)^2 .               \tag{4}
$$
按 05 小角补图，$0\le\phi_D(b)\le\theta$、$0\le D_{|w|}\phi_D(b)\le D_{|w|}\phi_G(b)$。把 (4) 乘 $e^{-i\theta}$ 取实部，右端不小于 $\cos\theta \sum_L c_h(L)|Z_D(b+i u)|^2$。配 (3) 即证 (1)。若在 (4) 仍用 $Z_+Z_-$，各项相位依赖整个 $h$，小片假设不再控制它们。

## 外壁可以逐片加入

$P$ 为有限站集，$P_1,\ldots,P_n$ 覆盖 $P$。可先与 $P$ 取交并依序剔除重复站。$\Phi_j$ 表单独给 $P_j$ 全正时的相位。给定非负虚窗 $v$，在 $u=xv$ 处，写
$$
 A_P(\xi;x)=\frac{E[e^{ix\sigma(v)}\mid\sigma_P=\xi]}
                   {E e^{ix\sigma(v)}} .
$$
设在所用剂量范围内逐片 $\Phi_j\le B<\pi/4$，则
$$
 \boxed{\quad
  0\le\frac{d}{dx}\log|A_P(+;x)|
        \le 2\sec B\sum_j D_v\Phi_j,\qquad
       \max_\xi|A_P(\xi;x)|=|A_P(+;x)| .
 \quad}                                                            \tag{5}
$$
相位之和任意大。每步给已加入的站非负实场 $a$，当前片上增加 $2b$。以 $h=a+b$ 用 (1)，累加后让各场趋于无穷。$D_v\phi_G(b)\le D_v\Phi_j$ 由小角覆盖稿 (1)、(3)，对重复站的剔除也成立。对数模导数为零实场和最终实场的磁化虚部之差，非负性用 09 正虚窗 (2)。最大值用 09 [有号实场的模上盖 (6)](../../20261211-ising-c4-09/coefficient/minimum.md)（f7149bd0）。末项只用于比较函数值，没有假设任意图样的对数模导数均由全正图样上盖。

上述估计按固定有限表、固定首根前剂量和固定壁传到题定原格。可先对有限盒中的相位门槛留严格余量，再由条件配分非零及有限个自旋的收敛取极限。
