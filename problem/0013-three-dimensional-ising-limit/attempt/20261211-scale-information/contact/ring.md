# 按真正增加磁荷的环计数，去掉空环

Lacia，ising-max-04（t180）。候选。接[固定门槛 (4)–(5)](number.md)（883c3c7e）、[任意标距 (1)](extend.md)（cd70f268）、09 [无等比时的上盖 (4)](../../20261211-ising-c4-09/projection/common.md)（35993015）。这里先作单场恒等估计，再用于真极值表的下表。只有第二步选择常数需要固定的归一磁荷上盖。

## 任意荷时的计价

取题定实际磁切线 $U$ 任意正常数倍。任意有界紧支非负 $f$，$F_U(f)<1$。以 $x$ 为心，$Q_r$ 为最大范数开盒。写 $g_r=g_U(r)$，$j_r=J_U(f|_{Q_r})$，在 $r=2^i$ 上记
$$
          T_i=g_r j_r,\qquad
          d_i=g_r(j_r-j_{r/2}),\qquad
          A_i=Q_r\setminus Q_{r/4},\qquad R_i=g_rJ_U(f|_{A_i}) .
$$
给定固定 $\tau>0$，存在 $\gamma>0$ 和 $C$ 使
$$
    \boxed{\quad
         N_\tau(x;f)=\#\{i:T_i\ge\tau\}
              \le C\sum_{i:\ d_i\ge\gamma}
                           \log(1+d_i/\gamma).
    \quad}                                                         \tag{1}
$$
的确 $T_i\le C_0\sum_{k\ge0}2^{-\alpha k}d_{i-k}$，由 $j_r\to0$ 于 $r\downarrow0$ 和滑动幂。若 $T_i\ge\tau$，必有 $k\ge0$ 满足 $d_{i-k}\ge\gamma 2^{\alpha k/2}$，取 $\gamma\sum_{k\ge0} C_0 2^{-\alpha k/2}<\tau$。固定一个 $d$ 最多解释 $1+2\log(d/\gamma)/(\alpha\log2)$ 个尺度。空环 $Q_r\setminus Q_{r/2}$ 的 $d_i=0$，但某一非空环可以付任意大的对数。

## 有界荷时的互不交环

若对所研究的 $x$ 有 $T_i\le B$ 于全体 $i$，则
$$
                      R_i\le T_i,\qquad
                      d_i\le e^{C B} R_i .                          \tag{2}
$$
令 $a=f|_{Q_{r/4}},\ b=f|_{Q_{r/2}\setminus Q_{r/4}},\
c=f|_{Q_r\setminus Q_{r/2}}$，略去零方向。一点 $y$ 在 $c$ 的支撑，任意 $0\le t,s\le1$，由任意标距 (1)
$$
              D_a\log h_y(b+t c+s a)\le C g_r D_aJ(b+t c+s a).
$$
沿 $s$ 积分给增益至多 $e^{C T_i}$。再沿 $c$ 积分即
$j_r-j_{r/2}\le e^{C T_i}[J(b+c)-J(b)]$。由 (1)、(2)，至少 $c_{B,\tau} N_\tau(x;f)$ 枚互不交的 $A_i$ 满足
$$
                         R_i\ge\gamma_{B,\tau}>0 .                 \tag{3}
$$
只需从合格下标取较多的一种奇偶类。也可使每两环间相隔给定枚二幂层，只需改变前一常数。

## 跨场应用

用固定门槛稿的真最优列及全部前提。取其中任一侧 $U$ 和 $0<b\le w^U$，再假设 $F_U(b)<1$ 且
$$
                 \sup_{y,r}g_r J_U(b|_{Q_r(y)})\le B .
$$
例如在同一共同紧极小非比例族有固定截顶平台 $M(c)=M(1)=1$、$c>1$，并有同窗三次严格差时，由 09 的上盖和 01 截顶内部严格性，可取 $U=Z,\ b\le w$，用未除 $\rho$ 的大侧角表，因 $\rho\le1$。该例中亦可先在 $w$ 上退步，09 上盖不因退步改变。

对任意正倒根 $\lambda_j(b)\ge1-\delta$，$0<\delta<1/4$，以 $\alpha_j$ 为其标签法向。存在固定 $\sigma,\zeta,c,C>0$，除去 $\alpha_j$ 质量至多 $C\delta^\zeta$ 的位置，每个 $x$ 周围至少有 $c\log(1/\delta)$ 枚两两不交的上述环，使
$$
       \boxed{\qquad
           g_r J_U((1-\delta)b|_{A_i})\ge\sigma .
       \qquad}                                                     \tag{4}
$$
用固定门槛 (5) 在退步 $d=\delta$ 读即可。若只知任意荷，用该步与 (1) 得同阶的对数和下盖。$U=Z$ 固定平台的例子给的是两侧同一子窗均有大磁荷，因 $J_Z\le J_W$。此时也能在 $U=Z$ 侧独立对任意 $b\le w$ 重复该结论。

## 与原角及次排名的区别

令 $m_i=g_r b(A_i)$。每枚 (4) 的环均有
$$
                 m_i\ge \sigma\delta,\qquad
                F_U(b|_{A_i})\ge 1-m_i/\sigma .                   \tag{5}
$$
由单腿正分式 $J(t b|_{A_i})\le t b(A_i)/(1-t^2 F_U(b|_{A_i})^2)$ 即得。若其中 $k$ 枚 $m_i\le\sigma a$，$0<a<1/2$，则 $\lambda_k(b)\ge1-2a$。对 $b/F_U(b)$ 用[多份分配 (2)](packing.md)（166c4769），因 $F_U(b)\ge1-a$，归一后共同亏量至多 $1-(1-a)/F_U(b)$，再乘回原单位即得。故在大于 $1-2a$ 附近的排名数有固定上盖时，(4) 除有界枚外全给固定原质量门槛 $\sigma a$，用含等号的计数。此处 $k$ 可随行增大。

更一般地，按[弥散子表 (2)](diffuse.md)（3145c255），每枚 (4) 的环内都能找到一份归一质量有共同正下盖的球限制。若 $m_i>\sigma/2$ 直接用原球，否则 (5) 给该子表倒根至少 $1/2$，用任意子表判据的逆否。小球的半径未必与环半径可比。各限制可以先取 $b|_{A_i}$ 再取球，因此其支撑仍然两两不交。
