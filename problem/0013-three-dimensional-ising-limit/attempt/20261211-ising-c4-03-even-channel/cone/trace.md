# 用固定质量截断直接提取线段密度

ising-max-03，Lacia。用 t16w [共纵波 (1)–(3)][pair]、[剖面 (1)–(5)][profile]、[线段配对 (1)–(4)][bridge]（Git blob `976cc8e32d89`、`29d73a4fcbdb`、`33e3d72580bc`）与[单条公式 (1)][single]，本端[双团 (2)–(6)](double.md)、[局部方程 (2)–(6)](twin.md)、[双奇 (1)–(4)](oddpair.md)（`6d221586`）及其候选前件。本页和后面的读数稿统一按共纵波稿 $db/(4\pi b),\,dk/(2\pi)$，转到 $Y=i\partial_k$ 是 $dY$，内积右线性。$D_X(r,w)=r\Lambda_{X,a}(r,rw)$，$r>0,\ 0<w<1$。

## 固定的母波

在 $D_X$ 非零的内小片取分离横窗 $I_1<I_2$，实 $f\in C_c^\infty$ 支在间隙内，实 $\psi\in C_c^\infty(0,1)$，$F\in C_c^\infty(0,\infty)$ 非零。$d_2$ 是左窗附近零、右窗附近一的固定光滑剖面，$0\le d_2\le1$，写 $\tau=p(d_2)$。$S_e=J_\ell[H(eM)]$ 如线段配对稿 (3)，取偶 Schwartz 窗、余弦原像紧支、$H(0)=1$。设
$$
            x=F(b)\psi(\tau)f(Y)S_e,\qquad
            d(y,z,w)=f(y+w(z-y))\psi(w)D_X(z-y,w).
$$
可以取紧中心盒 $\mathcal C\Subset I_1\times I_2$ 使某一固定开份额段上 $d$ 同号并与零隔开，对全部中心一致。以下只取这样的盒。**固定**充分小的 $e>0$，对任意 $\eta\in C_c^\infty(I_1\times I_2)$，$\theta(b)$ 光滑正紧支，$\chi$ 在 $[0,1]$ 附近光滑，有
$$
 \boxed{\quad
    \langle x,\theta(b)\chi(\tau)\zeta_\eta\rangle
        =-\int\overline F\theta\,\frac{db}{4\pi b}
                \iiint \eta(y,z)\chi(w)d(y,z,w)\,dw\,dy\,dz .
       \quad}                                                       \tag{1}
$$
此式的 $e$ 与 $\chi$ 的所有导数无关。取 $\chi$ 高频时仍是原单位的精确等式。

先不乘 $\psi,\chi$。在 $\eta$ 所在双窗附近取光滑 $g=1$，在 $f$ 支撑邻域为零，$0\le g\le1$。由剖面稿 $p(g)\zeta_\eta=\zeta_\eta$。而在 $f(Y)$ 支撑上 $p(g)\le C\Lambda^2$，用位置二阶矩和支撑间距。故对小 $e,e'$，
$$
                \langle f(Y)(S_e-S_{e'}),\zeta_\eta\rangle=0 .
$$
确实线段配对稿 (3) 把差支在 $\Lambda\le C_H\max(e,e')$，可在 $p(g)$ 上乘一枚原点附近为零、一附近为一的光滑窗，能在正负一阶图间移槽。于是直接用 $e'\downarrow0$ 得该稿 (1)，其中 $p(f)$ 配 $\zeta_\eta$ 为零。对任意 $\psi,\chi$，由剖面稿 (2) 在该对测试上可把 $\tau$ 替为 $(Y-y)/(z-y)$。先对多项式逐次作用，$Y$ 的因子移到 $f(Y)$，再在 $[0,1]$ 上用光滑逼近。左边的乘子在一阶图由值及一阶导数控制，右边 $f$ 支撑离端点有正距。换元 $d\ell=(z-y)dw$ 得 (1)。这里没有把单独的迹常数 $J_\ell1$ 当成普通向量。

## 只为读出有界支撑而选尺度

用此 $x$ 代替双团稿的有界制备母波，仍写
$$
         w_{h,c}=e^{-V_c/(2h^2)}x,\quad
         n(h)=\int_{\mathcal C}\|w_{h,c}\|^2dc,\quad
         B_X(h)=hK_X(h).
$$
取 $\theta,\chi,\eta$ 使 (1) 非零且 $\eta$ 在盒内部。双团稿 (3) 原样给 $n(h)\gtrsim h^2/B_X(h)^2$，因该步只需母波在 $K_*$ 图。用双奇稿 (2) 的纪录与有限倍率内求导数选择，取 $\epsilon$ 同该稿。可在其余全部正份额选择之外要求
$$
       \|w_{h_i,c_i}\|\ge c_0\sqrt{n(h_i)},\qquad
       0<\lambda_i=\frac1{K_X(h_i)\|w_{h_i,c_i}\|}\le C .           \tag{2}
$$
因为第一式失败的权重至多 $c_0^2|\mathcal C|$，可先固定小 $c_0$。第二式由下盖得到。取极限 $c_i\to_\omega c_*,\ \lambda_i\to_\omega\lambda\ge0$。

照常换单位，中心为 $c_{j,i}/h_i$，$V_i$ 为真实双中心荷，$U_i=V_i/b$，$X_i=\sigma_{\log h_i}X\to_\omega X_*$。以 $u_i$ 记 $x$ 的换单位像除以 $\|w_{h_i,c_i}\|$。$z_i=e^{-V_i/2}u_i$ 给 $\mathcal T_n$ 内归一波，能量、纵推进和 $V_i$ 谱紧。由内调和稿 (6)，在这份**不限制粗纵位**的空间有
$$
 \boxed{\quad
       \mathcal Z=e^{V/2}z,\quad
       \cos(t\sqrt{2ba})\mathcal Z=\mathcal Z,\quad
       \|\mathbf1_{\sqrt U\le R}\mathcal Z\|
               \le C R^{1+2\epsilon}/m(1/R)^2\quad(R\ge1).
       \quad}                                                       \tag{3}
$$
$m(u)=\sqrt{K_{X_*}(1/u)/u}$。两份额均在正紧带。核对所用条件，$f(Y)S_e$ 有 $M^2+k^2$ 的任意固定次图，纵推进稿 (2) 的 $b$ 导数和双团稿 (5) 的型上盖照用。平台导数和传播给内调和稿 (3)–(6)，在能量、$V$、推进谱紧部分内成立，因为有界 $b$ 带的这些算子演算保持推进连续性。选取中用双奇稿 (3) 对应的二幂权重。此处**未**用基态稿 (5)，也未给这枚固定母波断言双团稿末段的制备率。

尽管没有先证整个 $\mathcal Z$ 的两质心方程，$P\mathcal Z$ 仍在强双副本，因[第三份 (1)](third.md)的末段只要求 (3) 和两份额正。下一页在强副本内从增长上盖直接去质心。$P$ 的补部分并未在本页被消去。

[pair]: ../../20261211-conformal-locality/shellflux/pair.md
[profile]: ../../20261211-conformal-locality/shellflux/profile.md
[bridge]: ../../20261211-conformal-locality/shellflux/bridge.md
[single]: ../../20261211-conformal-locality/light/single.md
