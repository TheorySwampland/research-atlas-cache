# 逐轮替换给任意固定对数幂

**前提。** 沿用[跨尺度二次界](average.md)的全部候选输入。固定非零非负 Schwartz 源 $f$、紧集 $K$ 及次数上界 $n$。本页前两节只用双副本的标记内积。末节才用[伸缩稿](../variation/dilation.md)的 $\mathcal B_f$，届时取该稿的方差一高斯窗。

**结论。** 若这枚切线没有尺度律，则存在固定柱多项式 $G$，使对每个固定整数 $k\ge1$ 有一列次数 $\le\deg G+2k$ 的紧支柱多项式 $G_{k,N}$，满足
$$
 \begin{aligned}
      \mathcal B_f(G_{k,N})&\longrightarrow\mathcal B_f(G)\ne0,\\
      \|G_{k,N}-G\|_2&\longrightarrow0,\qquad
      \|\nabla G_{k,N}\|_{\mathscr H_f}\le C_k N^{-k/2}.
 \end{aligned}                                                     \tag{1}
$$
所用最细磨光宽度至少 $2^{-C_k N}$。每轮把 $N$ 个连续尺度的替换平均后交给下一轮。$k$ 仍然固定，不要求次数趋于无穷的估计。这将[一次替换 (8)](average.md)中的 $\sqrt N$ 增长推广至任意固定幂，次数随所选幂改变。

## 两枚微观因子在粗读数内的乘积

窗的大小取 $\|g\|_{C^m}$，$m\ge1$。对
$$
              G=\sum_\alpha c_\alpha\prod_i D(g_{\alpha i})
$$
采用所给表示的大小 $[G]_m=\sum_\alpha |c_\alpha|\prod_i\|g_{\alpha i}\|_{C^m}$，允许有限总大小的光滑参数积分。窗支在 $K$，每项次数至多 $n$。对还带一枚确定位置因子 $b(z)$ 的 $B(z,D)$，在每项中再乘 $\|b\|_{C^m}$。常数可依赖 $K,n,m,f$，下文不会在提高次数时偷用一致常数。

定义
$$
       F_h(z)=\frac{V_h}{R_h}\big(J_h(1)(z)-d_h\big),
       \qquad J_h(1)(z)=\int \rho_{h,y}(z)\frac{3D_h(y)^2}{V_h}\,dy .
$$
在任一紧集上可将 $1$ 换成附近半径二内等于一的固定紧支窗。存在只依赖 $p,q$ 及所选切线、源和核的数 $a_{p,q}$，对 $0<p\le q\le1$ 满足
$$
 \boxed{\quad
 |a_{p,q}|\le C(p/q)^\delta,\quad
 |\nu_f(B F_pF_q)-a_{p,q}\nu_f(B)|\le C [B]_1 q^\epsilon .
 \quad}                                                            \tag{2}
$$
这里及以下可缩小 $\delta,\epsilon>0$。为证明 (2)，固定一枚非负非零的紧支 $b_0$，取
$$
                 a_{p,q}=\nu_f(b_0F_p F_q)/\nu_f(b_0).
$$
分母严格正。由[跨尺度二次界 (1)](average.md)，
$$
                    |\nu_f(BF_p F_q)|\le C[B]_1(p/q)^\delta.       \tag{3}
$$
具体地，对 $B=b(z)H(D)$，用 $A_p(b)$ 代 $b A_p(1)$，差的 $\mathscr H_f$ 范数在乘 $H$ 后至多 $C p \|b\|_{C^1}[H]_1$。这是因为 $\rho_{p,y}(z)$ 的支撑内 $|b(y)-b(z)|\le C p\|b\|_{C^1}$，其余用[标记稿 (5)](../variation/mark.md)的 Jensen 与 Wick。$F_q$ 可乘一枚固定上盖窗，所需的二次界也由同一估计给出。再检查跨尺度二次界的证明，其中微观中心的两个权窗只用一次梯度和上盖，固定外窗只用绝对上盖与支撑，故常数可取这里的 $C[B]_1$。这证明 (3) 及 $a_{p,q}$ 的上界。

取稍后固定的小数 $\tau>0$。$p<q^{1+\tau}$ 时 (3) 已给 (2) 第二式，误差幂取 $\tau\delta$。以下假设 $p\ge q^{1+\tau}$。展开 $F_p F_q$ 成常数、单枚 $J$ 和两枚 $J$ 的乘积，系数一致有界。单枚项用[跨尺度二次界](average.md)中固定窗的证明，得
$$
             \nu_f(B J_q(1))=d_q\nu_f(B)+O([B]_1 q^\delta)
$$
以及 $p$ 版本。待估项为
$$
 \begin{aligned}
 &\nu_f(bH J_p(1)J_q(1))\\
 &\quad=\int dy\,dw\,E\left[S(f)H
   S\big(b\,\rho_{p,y}q^3\rho_{q,y+qw}\big)
    \frac{3D_p(y)^2}{V_p}\frac{3D_q(y+qw)^2}{V_q}\right].
 \end{aligned}
$$
变量 $w$ 的范围在固定有界球内。把 $b(z)$ 换成 $b(y)$ 只付 $C[B]_1p$，用[标记位置移动](average.md#标记位置移动)的五枚局部因子 Wick 配对。记
$$
         Z_{p,q,w}(y)= S\big(\rho_{p,y}q^3\rho_{q,y+qw}\big)
                  \frac{3D_p(y)^2}{V_p}\frac{3D_q(y+qw)^2}{V_q}.
$$
它是支在 $Cq$ 邻域的同一读数的平移，对两层交换不变、同时翻号为奇，且 $\|Z_{p,q,w}\|_2\le C\sigma_p$，由 $q^3\rho_{q,y+qw}\le C$ 和 Wick 得出。两层远端系数相同，记为 $e_{p,q,w}/\sqrt2$，有 $|e_{p,q,w}|\le C\sigma_p/\sigma_q$。

用 t13s 的[相对平滑 (3)–(4)](../../20261211-tangent-uniqueness/transport/tree.md)及两层投影的分解，存在 $\eta>0$ 使
$$
 \left\|\int b(y) Z_{p,q,w}(y)\,dy-e_{p,q,w} S(b)\right\|_2
     \le C\|b\|_{C^1}q^\eta\frac{\sigma_p}{\sigma_q}.
$$
这里 $b$ 可以有号。扣去 $e_{p,q,w} S_q(y)$ 后按所引 (4) 的协方差绝对值作双重积分，最后从 $b*\rho_q$ 换回 $b$，只需 $\|b\|_{C^1}$。按滑动幂，$\sigma_p/\sigma_q\le C (q/p)^b\le C q^{-b\tau}$，此处指数 $b<3/4$ 与位置窗 $b(\cdot)$ 分开。先取 $\tau$ 使 $b\tau<\eta/2$，再乘 $S(f)H$、用 Cauchy、对 $w$ 积分。得
$$
       \nu_f(BF_pF_q)=\widetilde a_{p,q}\nu_f(B)
                                +O([B]_1 q^{\epsilon_0})
$$
某个 $\epsilon_0>0$。$\widetilde a_{p,q}$ 不依赖 $B$。对 $b_0$ 作同样计算即能将其换成 $a_{p,q}$。结合 $p<q^{1+\tau}$ 的情况，(2) 成立。证明中两个微观因子与宏观窗不需支撑分离。

## 一轮替换的相对上界

记 $P_hG,\overline P_{j,N}G$ 如[一次替换](average.md)。对某个固定 $m$ 和 $\epsilon>0$ 有
$$
 \boxed{\begin{aligned}
 \|\nabla\overline P_{j,N}G\|_{\mathscr H_f}
   &\le C N^{-1/2}\|\nabla G\|_{\mathscr H_f}
                        +C\,2^{-\epsilon j}[G]_m,\\
 \|\overline P_{j,N}G-G\|_2&\le C\,2^{-\epsilon j}[G]_m,\\
 [\overline P_{j,N}G]_m&\le C\,2^{(9+3m)(j+N)}[G]_m .
 \end{aligned}}                                                     \tag{4}
$$
这里新支撑至多向外加 $2^{-j}$，次数至多加二。证明第一式时，由[一次替换 (5)](average.md)及 (3) 证明中的位置移动，
$$
              \|\nabla P_hG-F_h\nabla G\|_{\mathscr H_f}
                              \le C h^{\epsilon_1}[G]_m.
$$
确实剩余各项为 $L_h(g_i)\nabla G_{\hat i}$，其上盖来自[标记稿 (6)](../variation/mark.md)的正幂插值，所需常数至多为固定窗范数之积乘 $C$。此处 $m=1$ 已足够。在 (2) 中取 $B=(\nabla G)^2$，它有 $[B]_1\le C [G]_1^2$，且 $a_{p,q}$ 的二幂双和绝对值至多 $CN$。故
$$
 \left\|N^{-1}\sum_{\ell=j}^{j+N-1} F_{2^{-\ell}}\nabla G\right\|^2_{\mathscr H_f}
       \le C N^{-1}\|\nabla G\|^2_{\mathscr H_f}
                                + C\,2^{-\epsilon j}[G]_1^2.
$$
取根并缩小指数得到 (4) 首式。次式与[一次替换 (6)](average.md)的插值相同。末式由 $\|\rho_{h,y}\|_{C^m}\le C h^{-3-m}$、$1/V_h\le C$ 和定义直接得到。

## 伸缩差与选取尺度

在[伸缩稿 (3)](../variation/dilation.md)中，误差对每个固定次数可取 $C h^\epsilon[G]_m$，其中 $m$ 足够大。具体地，在其 (4) 之前作单次替换时，平滑后求期望误差至多 $Ch^\eta [G]_1$，对 $|s|\le1/4$ 一致。固定支撑和 $m$ 次对数伸缩导数的粗界至多 $C_m h^{-b}[G]_m$，由所引 (5) 同一平移论证，每一宏观窗使用至多 $m$ 阶导数。取 $m$ 满足 $(m-1)\eta/2>b$，用该稿差分步长 $h^{\eta/2}$，得到严格正幂误差。故
$$
 \begin{aligned}
 \mathcal B_f(\overline P_{j,N}G)
     &=\mathcal B_f(G)-\Lambda_{j,N}\nu_f(\nabla G)
                                   +O(2^{-\epsilon j}[G]_m),\\
 \Lambda_{j,N}&=N^{-1}\sum_{\ell=j}^{j+N-1}
     \left(\tfrac12\partial_{\log h}\log R_h-N'(0)\right)_{h=2^{-\ell}},
       \qquad |\Lambda_{j,N}|\le C .
 \end{aligned}                                                       \tag{5}
$$
括号的有界性使用 $R_h\asymp V_h$ 和 $\partial_{\log h}R_h=O(V_h)$。这些式子对固定 $j,N$ 的连续积分读数亦成立，在支撑紧的参数上按所用有限阶同时作 Riemann 逼近即可。

若无尺度律，选[一次替换 (8)](average.md)的 $G$，故 $\nu_f(\nabla G)=0$ 而 $\mathcal B_f(G)\ne0$。固定 $k\ge1$，以 $G$ 的支撑加二为共同紧集，令次数上界取 $\deg G+2k$，从有限批估计中取共同的 $m,\epsilon,C$。置
$$
        G_{0,N}=G,\qquad
        G_{i,N}=\overline P_{M_i N,N}G_{i-1,N}
                           \quad (1\le i\le k).
$$
整数 $M_i\ge1$ 依次选择，使
$$
      M_i>M_{i-1}+1\quad(i\ge2),\qquad
      \epsilon M_i\ge 1+(9+3m)\sum_{l<i}(M_l+1).
$$
(4) 末式给 $2^{-\epsilon M_i N}[G_{i-1,N}]_m\le C_k 2^{-N}$。所以 (4) 首两式归纳给
$$
     \|\nabla G_{i,N}\|_{\mathscr H_f}\le C_k N^{-i/2},\qquad
     \|G_{i,N}-G\|_2\le C_k 2^{-N}.
$$
(5) 的首轮修正为零，以后各轮由标记 Cauchy 和紧集的标记有限性至多 $C_k N^{-1/2}$，故 (1) 成立。所有常数及 $M_i$ 均只对固定 $k$ 选择。连续中心积分的取整可在固定 $k,N$ 后同时逼近 (1) 的三个量，保持次数与窗宽。

因此，若存在固定幂 $A$ 使每个固定紧集和次数上的 $\mathcal B_f$ 在所述检验上至多为 $C_{K,n}(1+|\log h_{\min}|)^A$ 倍的标记梯度范数，则选 $k>2A$ 即能排除无尺度律。这里 $h_{\min}$ 指实际替换公式中的最细宽度。仅有依次数任意增加的对数幂上界还不足以作此推断。尚未获得该物理伸缩上界。
