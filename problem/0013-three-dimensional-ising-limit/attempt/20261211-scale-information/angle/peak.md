# 同窗三次取等迫使全部欧氏微分集中在按幂变窄的频带

ising-max-04（t180），Lacia。沿用 01 [频率稿 (1)–(5)](../../20261211-c4-01-dilation-order/polar/frequency.md)、[转动稿 (1)–(8)](../../20261211-c4-01-dilation-order/polar/rotation.md)、[振荡过滤 (3)–(4)](../../20261211-c4-01-dilation-order/polar/filter.md)（均 82eb19d0）的假设和候选输入。这里不给二点幂，不假设每枚热核的穿孔谱处处正。频率均在三维体上。

## 假设

题定模型的共同短距对 $(U,V)$，$V=b U(\ell\,\cdot)$，采用全排名最佳比 $m(X,Y)=1<m(Y,X)$ 和 $0<|\log\ell|<\ell_0$，使上述频率下盖和转动结论可用。其它固定 $\ell\ne1$ 时需另有频率稿 (3)。以下反设非零非负 $h\in C_c^\infty$ 满足 $P_U(h)=P_V(h)$，$P_Z$ 为虚磁荷商的同窗三次系数。记
$$
     O=\{h>0\},\quad S=\overline O,\quad
     \Delta=P_V-P_U,\quad W_Z=B_Z*h .
$$
$A_Z(1)=1$，$N_Z=-\widehat A_Z$ 在非零频率上使用。按转动稿对两个 $N_Z$ 在某个有界球内光滑改成严格正值，之后令 $n_Z^2=N_Z,\ n_Z>0$。本页 $D=-i\nabla$，$R(r)=n_U(r)^2/n_V(r)^2$，$\lambda=\limsup_{\infty}R$。有
$$
   B_V=\lambda B_U,\qquad
   c\, n_V\le n_U\le C n_V,\qquad
   |\partial^\nu n_Z(\xi)|\le C_\nu\langle\xi\rangle^{-|\nu|}n_Z(\xi).
$$
这里 $\langle\xi\rangle=(1+|\xi|^2)^{1/2}$，常数可依赖所选场对和 $h$。

## 从紧性误差到一份负阶余差

若 $u$ 是平移、转动无穷小生成元的任意有限乘积作用于 $h$ 后的复线性组合，则对某个 $\eta>0$
$$
 \boxed{\quad
 \int |\lambda-R(|\xi|)|\, n_V(\xi)^2|\widehat u(\xi)|^2 d\xi
    \le C\int\langle\xi\rangle^{-\eta}
                          n_V(\xi)^2|\widehat u(\xi)|^2 d\xi .
 \quad}                                                             \tag{1}
$$
常数与微分阶数和系数无关。除非 $u=0$，这是一份取决于所选微分的频率权。

以下用酉 Fourier 约定或将相应的常数吸收到积分测度中。为避免歧义，卷积算子的乘子总指 $\int e^{-ix\cdot\xi}k(x)\,dx$。取实光滑紧支截断 $\chi$ 在 $S$ 的一个邻域恒一，置 $a=\chi\sqrt{W_U}$。这有意义，因为 $W_U$ 处处严格正且光滑。对所有支于 $S$ 的实或复光滑 $v$，有某个 $0<\eta_0<1$ 使
$$
 6\Delta(h,v,\bar v)=
     \int [\lambda-R(|\xi|)] n_V(\xi)^2
                             |\widehat{av}(\xi)|^2 d\xi
       + O\left(\int\langle\xi\rangle^{-\eta_0}
                          n_V(\xi)^2|\widehat v(\xi)|^2d\xi\right).
                                                                    \tag{2}
$$
具体地，用转动稿 (4)–(5) 在两端截断后的余核上。将
$$
     w_j(\xi)=n_V(\xi)\langle\xi\rangle^{-j/2}
$$
放在两边，取 $j$ 不超过该稿 (5) 的误差幂。将余核的 Fourier 矩阵除以 $w_j(\xi)w_j(\zeta)$，借 $n_V(\xi)/n_V(\zeta)\le C\langle\xi-\zeta\rangle^C$，两向积分一致有界。故余差确为 (2) 右端的负阶二次型。主项把 $W_U(y)$ 改成 $\sqrt{W_U(y)W_U(x)}$，在 $x=y$ 多一次消去，所有相对变量固定阶导数仍有相应的逐幂界。重复该稿 (4) 后的分层积分，只需 $\eta_0<1$。乘在两端的截断成为 $a$ 的一部分。低频改动及光滑余项在截断后给任意阶费用。这里 $W_V=\lambda W_U$ 是整空间等式。上式无需把主项换到近似零空间上再估算。

### 先控制反号的一侧

在 $O$ 的一枚内球取非零固定光滑函数 $\rho$。对 $v(x)=e^{ix\cdot\xi}\rho(x)$，按取等的二阶变分有 $\Delta(h,v,\bar v)\ge0$。将 (2) 中乘子换成中心值，误差 $O(\langle\xi\rangle^{-\eta_0}n_V(\xi)^2)$。这是因为 $a\rho$ 的 Fourier 变换为 Schwartz 函数，近频用一阶导数界，远频用乘子的多项式比值。主项中剩余 $\|a\rho\|_2^2>0$，故
$$
                        R(r)\le\lambda+C\langle r\rangle^{-\eta_0}.
                                                                    \tag{3}
$$
这个逐点上盖对低频可调常数，未用高频比值从某一侧接近上极限。

### 去掉空间系数

令
$$
      w(\xi)=n_V(\xi)\big[\lambda-R(|\xi|)
                         +C_1\langle\xi\rangle^{-\eta_0}\big]^{1/2}
$$
取 $C_1$ 充分大，方括号至少为 $\langle\xi\rangle^{-\eta_0}$。对任意固定光滑紧支乘子 $b_1(x)$ 都有
$$
     \|w(D)b_1v\|_2\le C_{b_1}\|w(D)v\|_2,
     \qquad
     \|w_{\eta_0}(D)b_1v\|_2\le C_{b_1}\|w_{\eta_0}(D)v\|_2 .
$$
只需 $w(\xi)/w(\zeta)$ 至多按 $\langle\xi-\zeta\rangle$ 的固定幂增长。若 $|\xi-\zeta|\le\langle\zeta\rangle/2$，方括号变化量至多 $C|\xi-\zeta|/\langle\zeta\rangle$，除以其下盖即得；否则直接用上下盖。对卷积取一次范数便得两式。

对 (1) 所列 $u$ 有 $\Delta(h,u,\bar u)=0$，用转动稿 (2) 的零空间结论。由 (2) 即
$$
       \|w(D)au\|_2^2\le C\|w_{\eta_0}(D)u\|_2^2 .
$$
取 $b_1$ 在 $S$ 附近为 $1/a$，由刚证的第一式恢复 $u$，再配 (3)，得 (1)，$\eta=\eta_0$。

## 一致的窄带和次数

对某个固定 $J<\infty,\ c>0$，在每个充分高的二幂环 $[2^k,2^{k+1}]$ 中可选至多 $J$ 枚中心，令
$$
     E_k=\bigcup_{i\le J_k}
           \{r\in[2^k,2^{k+1}]:|r-c_{ki}|\le 2^{(1-c)k}\}.
$$
令 $E$ 为这些区间在所有高环上的并。对 (1) 的全部 $u$ 有
$$
 \boxed{\quad
    \int_{|\xi|\notin E}\langle\xi\rangle^{-\eta/2}
                          n_V(\xi)^2|\widehat u(\xi)|^2d\xi
        \le C\int\langle\xi\rangle^{-\eta}
                          n_V(\xi)^2|\widehat u(\xi)|^2d\xi .
     \quad}                                                        \tag{4}
$$
低频没有纳入 $E$，其费用直接入右端。

确实，$\lambda-R(2^k\,\cdot)$ 在 $[1,2]$ 上的每个高频极限均实解析且不恒为零，沿用振荡过滤 (4) 的证明，关键是远侧热核比例与二点严格迭代。族在稍大紧段上光滑预紧。存在统一整数 $m$ 和 $a_0>0$，每个充分高频函数的每一点至少有零至 $m$ 阶中的一阶导数的绝对值大于 $a_0$；否则极限有无限阶零点。用下一阶一致上盖，将 $[1,2]$ 分成固定有界块数，每块上有同一阶导数保有下盖的一半。零阶时无小量集，正阶 $j$ 时 $|\,\lambda-R\,|\le 2^{-\eta k/2}$ 的集合至多为固定有限段，端点个数用 Rolle，每段长度至多 $C_j 2^{-\eta k/(2j)}$，由 $j$ 次差商得出。取 $c<\eta/(2m)$ 即可覆盖。套 (1) 证明 (4)。

(4) 允许绝对宽度随频率发散。后续[导数增长](moment.md)中必须保留左侧对全部频率的积分，不能从这步直接断言存在固定的离散谱格。
