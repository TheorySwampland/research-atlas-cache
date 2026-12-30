# 从三个正外场读取高温四点缺口

在三维最近邻铁磁 Ising 原模型中，取 $\beta<\beta_c$ 的无限体积自由态。写 $m(h)=\langle\sigma_0\rangle_{\beta,h}$，场 $h$ 无量纲且空间均匀。沿用 $r=\lceil\xi_{\exp}(\beta)\rceil$、$u_r=\sum_{Q_r}G_c$、$\chi=\sum G_\beta$、$D=-m'''(0)$，其中 $Q_r=[-r,r]^3\cap\mathbb Z^3$。以下近临界估计在 $r\ge2$ 时常数一致。置

$$
 z=\chi/u_r,\quad g=D/(r^3\chi^2),\quad A=gz^2,\qquad
 h_0=\frac{\sqrt\chi}{r^{3/2}u_r},\qquad \ell(x)=1+\log_+(1/x).
$$

已知 $z,g\le C$，而 $D\ge2$ 由四个重合点给出。若一列 $\beta\uparrow\beta_c$ 有 $\limsup A>0$，已可在临界点提取四个固定、支撑两两分离的光滑探针，其方差归一化的四阶缺口有正下界。[四点的空间截取与传回，式 (4)–(5)](thermal-four-point.md)

## 三个外场的判据

固定 $\lambda>0$，取 $h=\lambda h_0$，$f(s)=m(s)/s$。定义

$$
 {\cal R}_\beta(h)=\frac{f(2h)-f(4h)}{f(h)-f(2h)}.
$$

分母严格为正。对所有上述温度有

$$
 \frac14\le {\cal R}_\beta(h)\le4,\qquad
 c_\lambda A\ \le\ 4-{\cal R}_\beta(h)\
 \le C\lambda^2 z^2\sqrt g\,\ell(g)^{3/2}.                         \tag{1}
$$

特别是 $A\to0$ 当且仅当 ${\cal R}_\beta(\lambda h_0)\to4$。右端在 $A$ 小时至多 $C'\lambda^2\sqrt A\,\ell(A)^{3/2}$，因为 $z^2\sqrt g=z\sqrt A$、$g\ge A/C^2$。沿子列观察到 ${\cal R}_\beta\le 4-\eta$（固定 $\eta>0$）就能提取上述临界非高斯见证。测量量用了三个正场的实际磁化，场强标定还需二点函数；不需在零场估计三阶导数。系数 4 来自 $f(s)=\chi-Ds^2/6+\cdots$ 的两个相邻倍尺度差分。随温度变化时仍能识别此系数，需要一致控制余项。

具体地，$L(h)=1-m(h)/(h\chi)$ 满足

$$
 \frac{1}{1+C\lambda^2 z^2\sqrt g\,\ell(g)^{3/2}}
 \ \le\ \frac{6L(\lambda h_0)}{\lambda^2 A}\ \le\ 1 .                \tag{2}
$$

因此当 $A\to0$ 且 $\lambda^2\sqrt A\,\ell(A)^{3/2}\to0$，真实磁化的首项损失为 $\lambda^2 A/6$，相对误差趋零。这也允许 $\lambda$ 随温度增长。下面证明统一于温度的六阶余项界。

## 六点积分的空间估计

令 $H=-u_{4,\beta}$，$T=u_{6,\beta}$，以及 $D_6=\sum_{x_2,\ldots,x_6}T(0,x_2,\ldots,x_6)=m^{(5)}(0)$。零场下 $H,T\ge0$，允许格点重合。以下证明给出

$$
 \frac{10}{3}g^2\ \le\ \frac{D_6}{r^6\chi^3}\
 \le C g^{3/2}\ell(g)^{3/2}.                                        \tag{3}
$$

[Ursell 函数的符号及单调性](https://arxiv.org/abs/2207.12247) · [证明勘误](https://arxiv.org/abs/2611.09151)

给六个端点加标号，任取一个标号 $j$。随机流中，一份流带六个标号的奇偶源，一份无源。在两流之和里，含 $j$ 的连通分量也含另一个标号。对其余五个标号取并集上界，再逐项换源，得到

$$
 \Big\langle\prod_{k=1}^6\sigma_{x_k}\Big\rangle
 \le \sum_{i\ne j}G_{ij}
       \Big\langle\prod_{k\notin\{i,j\}}\sigma_{x_k}\Big\rangle ,
 \qquad G_{ij}=G_\beta(x_i-x_j).
$$

重合的两标号可由零长路径相连。展开矩与累积量，所有三对划分在两边各出现一次，含 $j$ 的二点块乘四阶累积量也消去。于是

$$
 T(x_1,\ldots,x_6)\le
 \sum_{\{a,b\}\subset\{1,\ldots,6\}\setminus\{j\}}
          G_{ab}\,H(x_k:k\notin\{a,b\}).                             \tag{4}
$$

[随机流换源及四点配对上界](https://arxiv.org/abs/1912.07973)

为使 (4) 保留指数衰减，令 $s$ 为六端的最大直径（最大范数）。当 $s>0$ 时，用长度 $<s/6$ 的边连接标号。图不能连通，否则直径两端有一条至多五条边的路径。取一个分量及其补集作割，跨割距离均至少 $s/6$。若两侧大小为 $2,4$，取 $j$ 在两标号的一侧；其余割任取 $j$。在 (4) 每项中，若 $ab$ 不跨割，则余下四标号必跨割。否则 $ab$ 正好占据完整的两标号一侧，已由 $j$ 的选择排除。对跨割的四标号，在 $H\le2G_{kl}G_{mn}$ 的三种配对中选择含跨割边的一个。因此每项至多是三个二点函数之积的两倍，其中至少一条边长 $\ge s/6$。

在壳 $L\le s\le2L$ 固定 $x_1=0$。用 $\widetilde G(x)=e^{b|x|_\infty/r}G_\beta(x)$，前文已证 $\|\widetilde G\|_1\le C\chi$。对所有可能的三对划分求和，每一划分中，根所在对有一个自由末端，其余两对各有至多 $C L^3$ 个起点。长边提出指数因子后，壳和至多 $CL^6\chi^3 e^{-bL/(6r)}$。求和二幂壳得

$$
 \sum_{s>Kr} T(0,x_2,\ldots,x_6)\le C e^{-cK}r^6\chi^3,\qquad K\ge1. \tag{5}
$$


对 $s\le Kr$，将根在 $Q_{\lceil Kr\rceil}$ 内平移，所有端点落在 $B=Q_{2\lceil Kr\rceil}$。设 $S_B=\sum_B\sigma_x$，$U_B=-\kappa_4(S_B)\le |B|D$。由 $T\ge0$，每根的近区质量至多 $\kappa_6(S_B)/|Q_{\lceil Kr\rceil}|$。有限盒内对局部场 $t1_B$ 用 Lee–Yang 乘积，记上半虚轴零点为 $i\alpha_j$，计重数和周期重复。以 $b_j=\alpha_j^{-2}$ 记，便有 $U_B=12\sum_j b_j^2$、$\kappa_6(S_B)=240\sum_j b_j^3\le240(U_B/12)^{3/2}$。这两式来自对 $\log\prod_j(1+t^2 b_j)$ 求导，配对乘积绝对收敛。局部场可由盒外加严格正的趋零场权后取极限得到虚轴零点性质。固定 $B$ 作自由边界耗尽，矩界传给无限态。因此近区至多 $C(Kr)^{3/2}D^{3/2}$。与 (5) 合用，取 $K=C_0\ell(g)$ 足够大使 $e^{-cK}\le Cg^{3/2}$，得到 (3) 上界。

对于均匀场，在有限自由盒 $\Lambda$ 中，令 $\chi_\Lambda,D_\Lambda,D_{6,\Lambda}$ 分别为总自旋的二、负四、六阶累积量除以体积。它们依次等于 $2\sum b_j/|\Lambda|,\ 12\sum b_j^2/|\Lambda|,\ 240\sum b_j^3/|\Lambda|$。由 Cauchy–Schwarz 得 $\chi_\Lambda D_{6,\Lambda}\ge(10/3)D_\Lambda^2$。固定 $\beta<\beta_c$ 耗尽时，三个量均趋于无限体积的逐根积分。具体地，符号修正后的逐项单调性给无限态可和上盖（六点用 (5)），固定直径的项在去掉相对体积趋零的边层后收敛。高温零场解析性将这些积分与上述磁化导数对应。这证明 (3) 下界。[Lee–Yang 配分函数乘积与累积量](https://doi.org/10.1103/PhysRevB.102.174418)

## 从六点到真实外场

仍在有限盒，将 $b_j$ 按 $b_j/\sum b_j$ 加权为概率 $\mu$，随机变量取 $t=h^2b_j$。以 $\nu=t\mu/E_\mu t$ 记再加权一次的概率。此段先把各热力学量理解成有限盒每站量，最后固定 $\beta,h$ 取极限。Lee–Yang 对数导数给

$$
 f(h)/\chi=E_\mu(1+t)^{-1},\quad
 E_\mu t=\frac{h^2D}{6\chi},\quad
 E_\nu t=\frac{h^2D_6}{20D}.
$$

于是 $L(h)/(E_\mu t)=E_\nu(1+t)^{-1}$ 在 $(1+E_\nu t)^{-1}$ 与 1 之间。热力学极限中，由 (3) 有

$$
 E_\mu t=\lambda^2 A/6,\qquad
 E_\nu t\le C\lambda^2 z^2\sqrt g\,\ell(g)^{3/2}\le C'\lambda^2.     \tag{6}
$$

此处期望也可始终理解为有限盒期望的极限。自由盒的平均磁化在正均匀场趋于体相值。这给出 (2)。

对相邻两次差分写 $d(t)=3t/[(1+t)(1+4t)]$。第一次差分除以 $\chi$ 等于 $E_\mu d(t)$。第二次与第一次的比值是 $4(1+t)/(1+16t)$ 按 $W=d\mu/E_\mu d$ 的均值，故在 $[1/4,4]$ 内，且

$$
       4-{\cal R}_\beta=60E_W[t/(1+16t)].
$$

由于 $d(t)/t$ 单调递减，$E_W t\le E_\nu t$，给出 (1) 上界。反向用 $t/(1+16t)\ge d(t)/12$ 和 Cauchy–Schwarz，得 $4-{\cal R}_\beta\ge5 E_\mu d(t)$。若 $M=E_\nu t$，由 $\nu(t\le2M)\ge1/2$ 得

$$
 \frac{E_\mu d(t)}{E_\mu t}
   =3E_\nu\frac1{(1+t)(1+4t)}
   \ge\frac{3}{2(1+2M)(1+8M)} .
$$

结合 (6)，第一次差分在无限体积仍严格正，且 (1) 下界成立。

## 方差减半温度上的磁化读数

把主窗乘常数使 $0\le w\le1$，令 $S=\sum w_x\sigma_x$、$V=\langle S^2\rangle_\beta$、$U=-\kappa_4(S)$、$b=U/V^2$。在 $\beta_R$ 有 $V=V_c(R)/2$。对局部场 $h w$ 的 Lee–Yang 乘积，每一个 $b_j=\alpha_j^{-2}$ 都满足 $b_j\le(\sum b_j^2)^{1/2}=\sqrt{U/12}$。以此逐项下估响应损失，再以 GHS 比较各点对在局部场和均匀场中损失的协方差（从零到 $h$ 积分），得到

$$
 \chi-\frac{m_\beta(h)}h
 \ \ge\ \frac{V-\langle S\rangle_{hw}/h}{\sum_x w_x}
 \ \ge\ \frac{V}{\sum_x w_x}\,
       \frac{\lambda^2 b}{6(1+\lambda^2\sqrt{b/12})},
 \qquad h=\lambda/\sqrt V .                                         \tag{7}
$$

非负实权的配对乘积同样成立，有限支撑磁化的矩母函数为偶的指数型整函数。正平台和 MMS 的固定倍尺度比较给 $V/\sum w_x\asymp u_R$。取 $\lambda=(\log R)^{1/4}$。在前文无穷多个二幂尺度上，四个互离探针均受 $Cw$ 支配，故 $H\ge0$ 给 $b\ge c/\log R$。在 $q_c(n)\asymp n^{-3/2}(\log n)^a,\ a\ge0$ 的分支上，对所有充分大 $R$ 都有该下界。由于 (7) 的右端随 $b$ 增加，在相应尺度上得到实际高温均匀磁化的绝对下界

$$
 \chi_{\beta_R}-\frac{m_{\beta_R}(h)}h
          \ \ge\ c\,\frac{u_R}{\sqrt{\log R}},
 \qquad h=\frac{(\log R)^{1/4}}{\sqrt{V_{\beta_R}(R)}} .              \tag{8}
$$

在固定 $\lambda=1$ 时同法给 $c u_R/\log R$。式 (8) 通过增大外场提高了下界，单位是窗内磁化率 $u_R$；它仍未给出 (1) 所需的固定差距。[实际选温的四点下界](thermal-four-point.md) · [正则对数分支，式 (8)](ATTEMPT.md)

还能给 (1) 的**比值离 4 的距离**一个下界。在同一正则对数分支，对每个充分近临界的高温态、每个固定 $\lambda>0$，有

$$
 4-{\cal R}_\beta(\lambda h_0)\ \gtrsim_\lambda\
 \frac{z^4}{\log r}\ \gtrsim\ (\log r)^{-1-8a}.                       \tag{8a}
$$

这里使用仓内的反泡图估计 $D\ge\chi^4/(16\sum G_\beta^2)$。在 $Q_r$ 内用 $G_c$ 上盖，在外侧用 $q_\beta(n)\le e^{-(n-r)/\xi}q_c(r)$ 按壳求和，得 $\sum G_\beta^2\le C(\log r)^{2a+1}$。将其代入 $A$ 并用 $u_r\asymp r^{3/2}(\log r)^a$，即得第一步。对第二步，sharp length $L(\beta)\ge c\xi$；在 $n=\lfloor c' r\rfloor\le L(\beta)$ 处以临界上界估计近临界二点下界 (1.13) 的分母，得 $q_\beta(n)\gtrsim r^{-3/2}(\log r)^{-a}$。在 $\ell^1$ 内球求和即得 $z\gtrsim(\log r)^{-2a}$。式 (8a) 的下界同样适用于 $L(\lambda h_0)$，用的是 (2)。在 $z$ 有常数下界时，两种实测量至少都有 $c_\lambda/\log r$ 的缺口。[仓内反泡图证明](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/marked-arm-recoloring.md#L196-L205) · [近临界二点下界及指数尾 (1.11)、(1.13)](https://arxiv.org/html/2404.05700v2#S1.SS1)

同样的选温还改善了温差的定位。在上述正则对数分支，对任意固定 $0<\theta<1$，令 $V_{\beta_R}=\theta V_c,\ t_R=\beta_c-\beta_R,\ l=\log R$。则

$$
                t_R\ \gtrsim_{\theta,w,a}\ \frac{R^{-3/2}l^{-a}}{\log l}.
                                                                         \tag{8b}
$$

原先式 (6) 给 $R^{-3/2}l^{-a-1}$。为看出改善从何而来，取固定小 $\eta>0$。距离 $<\eta R$ 的点对贡献至多 $C_w\eta^{3/2}R^{9/2}l^a$，故在 $\eta R\le |x|_\infty\le R$ 有一点满足 $(G_c-G_{\beta_R})(x)\ge cR^{-3/2}l^a$。在热距离 $s=\beta_c-\beta$ 处，Lebowitz 不等式给 $\partial_\beta G_\beta(x)\le\sum_{|e|_1=1}(G_\beta*G_\beta)(x+e)$。用 sharp length $L_s=L(\beta)$，轴向指数尾与临界二点上界给

$$
 G_\beta(y)\le C(1+|y|)^{-3/2}\log^a(e+|y|)\exp(-c|y|/L_s),
 \qquad |y|=|y|_\infty .
$$

在 $|y|\le3R$ 的卷积中，对 $0,x+e$ 各取一个半径 $\eta R/4$ 的球。球内有一个因子 $\le CR^{-3/2}l^a$，另一个的和 $\le CR^{3/2}l^a$；余部两因子均 $\le CR^{-3/2}l^a$。外侧按壳求和的上界为 $C\sum_{n\ge3R} n^{-1}\log^{2a}(e+n)e^{-cn/L_s}$。合计卷积至多

$$
 C\log^{2a}(e+R+L_s)[1+\log_+(L_s/R)] .
$$

在 $n\asymp L_s$ 的内球用 (1.13) 又有 $\chi(s)\gtrsim L_s^{3/2}(\log L_s)^{-a}$。结合前文 $\chi(s)\lesssim s^{-1}\log^{2a+1}(1/s)$、$L_s=s^{-2/3+o(1)}$，得 $L_s\lesssim s^{-2/3}\log^{2(3a+1)/3}(1/s)$。写 $s=t_Re^{-v}$，用原先式 (6) 的下界 $t_R\gtrsim R^{-3/2}l^{-a-1}$ 可知 $\log(e+R+L_s)\le C(l+v)$，$\log_+(L_s/R)\le C(\log l+v)$。从 $s=0$ 到 $t_R$ 的温度积分遂至多 $Ct_R\int_0^\infty e^{-v}(l+v)^{2a}(1+\log l+v)\,dv\le Ct_R l^{2a}\log l$。与选中宏观距离的损失下界合用即得 (8b)。[原先温差界与热微分不等式](ATTEMPT.md) · [近临界二点下界](https://arxiv.org/html/2404.05700v2#S1.SS1)

## 用磁化率的分位半径选择尺度

另一个可以直接检验的条件只涉及两次固定比例的测量。令 $\rho=\min\{n:\sum_{Q_n}G_\beta\ge3\chi/4\}$，取 $s>0$ 满足 $m_\beta(s)=s\chi/2$。该场存在，因 $m(h)/(h\chi)$ 连续且从 1 趋于 0。此时

$$
 \liminf_{\beta\uparrow\beta_c}\frac{s\,\rho^{3/2}u_\rho}{\sqrt\chi}
       <\infty
 \quad\Longrightarrow\quad \text{临界场存在非高斯子列}.             \tag{9}
$$

这里 $\rho\to\infty$ 由 $\chi\to\infty$ 得到。这个检验容许承载大部分磁化率的半径远小于指数长度。

取固定大整数 $K$，$B=Q_{K\rho}$，则 $V_B=\langle S_B^2\rangle\ge |Q_{(K-1)\rho}|\,3\chi/4\ge (1/2+\epsilon)|B|\chi$，$\epsilon>0$ 固定。由正场比较，局部场 $s1_B$ 中的块平均磁化至多 $m_\beta(s)=s\chi/2$。局部 Lee–Yang 乘积又给 $V_B-\langle S_B\rangle_{s1_B}/s\le s^2U_B/6$。所以 $U_B\ge 6\epsilon|B|\chi/s^2$。若 (9) 左侧沿子列有界，便有 $U_B\gtrsim \rho^6u_\rho^2$。用四点单调性把这个界传到临界点。为检验外端分离，把一对距离小于 $\delta\rho$ 的贡献用另一种交叉配对 $H_c\le2G_cG_c$ 上盖，在 $B$ 内求和至多 $C_K(\delta+1/\rho)^3\rho^6u_\rho^2$，这里 $u_{2K\rho}\le C_Ku_\rho$ 由 MMS 给出。选小 $\delta$ 后用有限个互离小盒组覆盖所余四端，抽子列并用平滑正包络，即得同一组临界见证。当前缺少对原三维模型中 (9) 左端有界，或 (1) 中比值与 4 保持固定距离的证明。
