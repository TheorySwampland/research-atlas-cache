# 物理位置截断消去端点估计中的联络条件

本端 ising-c2-08，Lacia。沿用[下一条 Mellin 线](endpoint.md)、[一般联络下的自旋矩](../residue/moment.md)的物理候选输入。这里仍限伸缩不变概率，$D$ 表有限的剪切谱常数，$d=u_t(1)$ 非零且已归一。令 $\rho(dy)=(d,\nu(dy)d)$，$X=|y|$，$Z=\sigma d/\lambda$，$\sigma=\sqrt{\pi/2}$，$z=Z_1$。下述条件结果允许 $Cd\ne0$，不对 $C$ 另设算子域。改用的充分前提为
$$
      \mathbb E_\rho X^3<\infty,\qquad
        G(g)Z\in\operatorname{Dom}\mathsf M^2
                        \quad(g\in C_c^\infty(\mathbb R^\times)).
                                                                    \tag{1}
$$
特别地，由[高质量主项 (1)](../residue/phase.md)及[自旋矩 (1)](../residue/moment.md)，若 $E\in L^2(dm)$、$\sum |j|\|\Pi_j e\|^2<\infty$，则 (1) 成立。因为 $\int\|g''(2S/m)e\|^2dm\le C_g\sum |j|\|\Pi_j e\|^2$。在 $Cd=0$ 的有限概率分支，用[临界矩 (1)](moment.md)可由 $E\in L^2$ 单独得到 (1)。

## 结论

对固定实 $\psi\in C_c^\infty(\mathbb R^\times)$，有
$$
   \boxed{\quad
        \lim_{\delta\downarrow0}
            \delta\int_1^\infty R^{3-\delta}
                |\langle G(\psi(\cdot/R))Z,z\rangle|\frac{dR}{R}=0 .
        \quad}                                                      \tag{2}
$$
因而[端点稿 (1)](endpoint.md)仍成立，特别是 $p(ir)\to-D$ 于 $r\uparrow3/2$。与原推导不同，本页在固定物理位置环上使用 $1+\mathsf M^2$，长度分割在移动微分之后使用。

## 记号

在共同谱点，物理位置 $x=\lambda y$ 的概率为 $p_\omega$，写 $p_\omega(g)=G(g)$。用 $d\eta$ 表与 $Z$ 配对的积分权，即 $\sigma^2d\lambda/\lambda^2$ 乘角概率参数在 $d$ 方向的谱分布。$p_\omega(x)=0,\ p_\omega(x^2)=\lambda^2$。对实剖面 $g,h$，物理质量型的梯度内积为
$$
       \Gamma(G(g),G(h))
        =\tfrac12[G(g),[\mathsf M^2,G(h)]]
        =p_\omega(g'h')-p_\omega(g')p_\omega(h').
$$
记 $\Gamma_u=\Gamma(u,u)$。这里不再扣与 $y$ 的配对。沿用[位置重权稿](weight.md#重权的方向)中 $PZ$ 的质量型公式与光滑逼近。对长度紧带的实光滑乘子 $\xi(\lambda)$，有 $\Gamma_\xi=|\xi'|^2$ 及混合 Cauchy 界，由[联络型 (4)](../ward/connection.md)及二重对易子正性，或在质量型公式中取 $\xi$ 的变分剖面 $\xi'(\lambda)x^2/(2\lambda)$。

取非负 $\phi\in C_c^\infty(\mathbb R^\times)$，使 $\phi,|\phi'|$ 在 $\operatorname{supp}\psi$ 上有严格正下界，且 $|\phi'|^2\le C\phi$。设
$$
       a=R^2G(\phi(\cdot/R)),\qquad
       b=R^2G(\psi(\cdot/R)),\qquad R\ge1.
$$
则 $|b|\le C a\le C'\lambda^2,\ \Gamma_a+\Gamma_b\le C a$。又若 $\lambda\le c R$，取固定 $c>0$ 充分小，则
$$
                             |b|\le C\Gamma_a .                     \tag{3}
$$
确实 $R\phi'(x/R)$ 的支撑在 $p_\omega$ 下至多有一半概率，由二阶矩及支撑离零。因此其方差至少是平方均值的一半，给出 (3)。

取二幂长度 $L$ 与环 $I_L=[L,2L]$，各处可以按固定倍率放宽。对 $r>0$，取一个固定且充分宽的环 $W_r=\{u:c_1r\le |u|\le c_2 r\}$。记
$$
  k(r)=\sqrt{r^3\rho(W_r)}
      +\sum_{g=\phi,\psi}
        \left\|\mathbf1_{\{\lambda\asymp1/r\}}\,
                              \mathsf M^2G(g)Z\right\| .
$$
由 (1) 及 Tonelli 有 $k\in L^2(dr/r)$。对固定的 $(R,L)$，下文取 $r=R/L$。真长度表示与伸缩给
$$
 \begin{aligned}
     \int_{I_L} a\,d\eta
           &\le C R^2 L^{-1}\rho(W_r)\le C L^2 R^{-1}k(r)^2,\\
   \|\mathbf1_{I_L}\mathsf M^2(aZ)\|
        +\|\mathbf1_{I_L}\mathsf M^2(bZ)\|
           &\le C R^{-1/2}k(r),\\
      \|\mathbf1_{I_L}\sqrt a\,z\|^2&\le C R^{-1}.
 \end{aligned}                                                       \tag{4}
$$
第二式用 $aZ=R^{3/2}U_R(G(\phi)Z)$，$U_R f(\lambda)=R^{-1/2} f(\lambda/R)$，$\mathsf M^2 U_R=R^{-2}U_R \mathsf M^2$。末式用[物理尾 (2)](../helicity/slit.md#辅助长度波的真实位置尾)，$z$ 在物理 $|x|\gtrsim R$ 的一次位置概率至多 $C R^{-3}$。

## 截断的梯度

若 $L\ge1$ 且 $2L\le cR$，则
$$
       \int_{I_L\cap\{a\le2\}}(\Gamma_a+|b|)\,d\eta
                            \le C L R^{-1} k(r)^2 .                 \tag{5}
$$
取 $F$ 光滑非减，在 $[0,2]$ 为恒等，在 $[4,\infty)$ 为常数。取 $\xi_L$ 为 $[0,1]$ 值长度窗，在 $I_L$ 为一，支在稍大环上，$|\xi_L'|\le C/L$。在下式中只涉及长度紧支的图测试，
$$
    \langle \xi_L F(a)Z,\mathsf M^2(aZ)\rangle
         =\int \big(\xi_L F'(a)\Gamma_a+
                          F(a)\Gamma(\xi_L,a)\big)d\eta .
$$
这是 $Z$ 的调和质量型公式的极化。可以先对各有界剖面作多项式，再用[重权稿的逼近](weight.md#重权的方向)及[联络型 (4)](../ward/connection.md)传到长度窗。左边由 $F^2\le C a$ 与 (4) 至多 $C L R^{-1}k(r)^2$，右边第二项的被积函数由 $F\le C\sqrt a$、$\Gamma_a\le Ca$ 至多 $C a/L$。故第一项给出 (5) 的梯度估计，再用 (3) 即得全部。

## 只移动一次质量平方

取光滑函数 $\chi$ 在 $[0,1]$ 为零，在 $[2,\infty)$ 为一，值在 $[0,1]$。分 $b=b_-+b_+$，其中 $b_+=b\chi(a)$。在 $L\ge1,\ 2L\le cR$ 时，由 (4)–(5) 得
$$
       R|\langle\mathbf1_{I_L} b_- Z,z\rangle|
                            \le C\sqrt L\,k(r) .                    \tag{6}
$$
这是两端各用 $\sqrt{|b|}$ 后的 Cauchy。在 $L<1$ 时由 (4) 可直接取右端为 $CL k(r)$。

高概率部分在某固定小长度以下为零，因 $a\le C\lambda^2$。它满足
$$
 \begin{aligned}
  \mathsf M^2(b_+ Z)={}&\chi(a)\mathsf M^2(bZ)
                + b\chi'(a)\mathsf M^2(aZ)\\
          &-\left[ b\chi''(a)\Gamma_a
                          +2\chi'(a)\Gamma(a,b)\right]Z .           \tag{7}
 \end{aligned}
$$
先在正长度紧带使用 $\mathsf M^2 Z=0$ 和二重对易子的乘法公式，$aZ,bZ$ 的二阶域由 (1) 给出。对乘子多项式成立后，固定 $R$ 在谱盒内取 $C^2$ 一致逼近即可。具体可先写 $b_+=b[\chi(a)-\chi(0)]$，各因子在质量一阶图有界，$aZ,bZ$ 的质量平方已是普通向量，二重项在小长度取零或由 $O_R(\lambda^2)Z$ 控制。于是局部公式给全空间算子式。也可先乘长度截断，固定 $R$ 用支撑离零消去零端，再用 $\operatorname{Dom}\mathsf M$ 的长度光滑上截断图收敛去掉大端。后者由[质量型的截断估计](../ward/connection.md#对数长度上的闭型)或质量型公式直接给出。

右侧在 $a<1$ 为零；前两项在每个 $I_L$ 由 (4) 至多 $C R^{-1/2}k(r)$。末项在 $1\le a\le2$ 上模平方去掉 $Z$ 后至多 $C\Gamma_a$，用 $\Gamma_b\le Ca,\ |\Gamma(a,b)|^2\le\Gamma_a\Gamma_b$。因此在 $L\ge1,\ 2L\le cR$ 时，
$$
            \|\mathbf1_{I_L}\mathsf M^2(b_+Z)\|
                              \le C\sqrt{L/R}\,k(r) .
$$
由 $(1+\mathsf M^2)z=0$ 于正长度，
$$
           \langle b_+ Z,z\rangle=-\langle\mathsf M^2(b_+Z),z\rangle .
                                                                    \tag{8}
$$
为核验端点，可把 $z$ 在 $b_+Z$ 支撑以下的固定短长度截去，截断后在质量图内，截断交换项均支在 (7) 消失的更短段。图界由[余波稿的调和近似](../ward/trace.md#余向量的零端)不投 $P$ 的版本得到。大端用指数尾和质量型的光滑截断。这样在 (8) 右边才按长度分环，不在 (7) 左侧插入锐截断。结合 (4) 的末式，右侧每环乘 $R$ 后至多 $C\sqrt L\,k(r)$。对于 $L<1$ 只剩有限多个不空的固定环，常数可放大。

## 求和

在 $L>C_0\log(2R)$ 时可用 $z$ 的指数长度尾。固定 $R$ 的全局 $\|\mathsf M^2(b_+Z)\|$ 至多为 $R$ 的固定多项式，由 (7) 及 $\Gamma_a+\Gamma_b\le Ca$、$|b|\le Ca$、$1\le a\le2$ 上的限制可知；$\|b_- Z\|\le C\|a Z\|=O(R^{3/2})$。故取 $C_0$ 充分大，此端乘 $R$ 后总贡献至多 $C R^{-1}$。其余环在 $R$ 充分大后均有 $2L\le cR$。综上得
$$
 R^3|\langle G(\psi(\cdot/R))Z,z\rangle|
      \le C R^{-1}+C\sum_{L\le C_0\log(2R)}
                            \sqrt L\, k(R/L).
$$
这里 $L$ 遍历二幂数，小环允许将 (6) 的 $L$ 放宽至 $\sqrt L$。乘 $\delta R^{-\delta}$ 后按 $dR/R$ 在充分大的 $R$ 以上积分。每项换 $r=R/L$，则 $L\le C_0\log(2rL)$ 在 $L\ge1$ 时推出 $L\le C'\log(2r)$。因此二幂和 $\sum L^{1/2-\delta}$ 在 $0<\delta\le1/4$ 时至多 $C\sqrt{\log(2r)}$。总和由
$$
     C\delta\int_1^\infty r^{-\delta}\sqrt{\log(2r)}\, k(r)
                                             \frac{dr}{r}
$$
加上趋零项控制，式中的积分含前置 $\delta$ 时由 $k\in L^2(dr/r)$ 趋零。得 (2)。

取偶非负的非零 $\psi$。利用 $|x|^s=c(s)^{-1}\int_0^\infty R^s\psi(x/R)dR/R$，$c(s)=\int_0^\infty u^{-s}\psi(u)du/u$，由 (2) 得
$$
    \lim_{s\uparrow3}(3-s)
           \int_0^\infty\lambda^{s-1}(d,\nu(|y|^s)z(\lambda))d\lambda=0 .
$$
确实 $\langle Z,G(|x|^s)z\rangle$ 等于所写积分乘 $\sigma$。$R<1$ 项由 $G(|x|\lesssim R)$ 离环的二阶上盖及 $Z$ 的一次位置密度控制，具体两端在该位置环的平方范数均至多 $C/R$，故无端点贡献。对 $s<3$ 的绝对换序可用[原端点估计 (7)](endpoint.md#长度积分)及指数尾，该处的未截断上盖只用三阶矩。由[原稿末节](endpoint.md#端点)得到所称 $p$ 的极限。

**范围。** 这里没有用 $Cd=0$ 或 $Cv_1$ 来做微分，但 (1) 中的质量平方域尚缺一般证明。也没有对无穷中心质量使用未扣除的剪切谱常数。
