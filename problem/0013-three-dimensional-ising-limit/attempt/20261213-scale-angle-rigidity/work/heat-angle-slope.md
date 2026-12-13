# Heat Semigroup Functional Equation and Marginal Slope Rigidity

* **状态**　条件证明（候选推导，依赖所引上游手稿，未作 Lean 形式化）。
* **核心结论**　在 `02`、`03`、`t16w` 的翻号偶秩一应力首项框架下，利用热半群恒等式 $\langle v_{t_1},v_{t_2}\rangle=\|v_{(t_1+t_2)/2}\|^2$ 导出对数范数 $L_X(t)=\log B_{(4t)^{-1/2}}(X)$ 的全局五项消常不等式，严格解出极限泛函方程 $\mathcal D(\ell)=0$ 的全部连续解为 $\ell(t)=c_1\log t+B(1-t^{-1})$，由短尺度包络指数 $\delta<1/2$ 无条件消去 $B$，从而证明 [RECOVERY.md](../../20261211-ising-c4-03-even-channel/RECOVERY.md) 第 17 行留下的纯对数斜率刚性猜想；接入 [phase.md](../../20261211-conformal-locality/ray/phase.md) 式 (2)、[fiber.md](../../20261211-ising-c4-02-entropy/infinite/fiber.md) 式 (2) 与 [slope.md](../../20261211-conformal-locality/ray/slope.md) 式 (2) 后，消去全部 $h\ne 3$ 初级标量贡献，将唯一残留斜率精确识别为固定点 $X_*$ 上维数 $h=3$ 翻号偶初级标量的三点耦合 $-c_1 a_*=2\Re\langle v_{1,X_*},\nu_{X_*}(1)Z_{*,3}\rangle_{X_*}$，并构造显式一维 Bessel 算子模型证明抽象 $(H,Q,U,\zeta)$ 公理不能单独迫使 $c_1=0$。

## Setup and Upstream Premise

固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。记 $\mathcal K$ 为单位轴距二点归一的实际磁切线紧集，$\sigma_\tau$ 为将长度单位换成 $e^\tau$ 的对数伸缩流，$b(X)=\langle\Theta_X(0)\Theta_X(e_1)\rangle\ge 0$，$F=\{X\in\mathcal K:b(X)=0\}$ 为尺度固定切线集。

沿用下列上游候选结论与记号：

* [dual.md](../../20261211-ising-c4-02-entropy/beam/dual.md) 式 (3) 与 [both.md](../../20261211-ising-c4-03-even-channel/ray/both.md) 式 (1)–(3)：在每条 $X\in\mathcal K$ 的去真空翻号偶内部空间 $\mathcal K_X$ 上，$H=M^2$，$Q=\Lambda^2$，$U=J_c 1=(J_t+\tfrac12 J_\ell)1\in\mathcal V^*$（$\mathcal V=\operatorname{Dom}M$），全偶首项对偶泛函 $c_X(v)=\langle\zeta_X,v\rangle$。对 $s>0$ 与 $t=(4s^2)^{-1}$，定义
$$
v_t=e^{-tH}U,\quad W_s=s^{-1/2}e^{s^2 Q/2}v_t,\quad V_s=s^{1/2}e^{-s^2 Q/2}\zeta,\quad A_s=\|W_s\|^2,\quad B_s=\|V_s\|^2.
$$
有跨切线与跨尺度的一致上下界 $0<c_*\le A_s,B_s\le C_*<\infty$，$\langle V_s,W_s\rangle=1$，单位换算 $(A_s(X),B_s(X))=(A_1(\sigma_{-\log s}X),B_1(\sigma_{-\log s}X))$，以及正交分解 $W_s=B_s^{-1}V_s+P_s^\circ$（$P_s^\circ\perp V_s$），其中夹角正切平方 $E_s:=A_s B_s-1=B_s\|P_s^\circ\|^2\ge 0$。
* [angle.md](../../20261211-ising-c4-03-even-channel/ray/angle.md) 式 (1)–(3) 与 [relative.md](../../20261211-ising-c4-03-even-channel/ray/relative.md) 式 (1)：固定 $0<\delta<\min(\eta,1/2)$，记双侧包络 $P(X)=\sum_{n\in\mathbb Z}e^{-\delta|n|}\sqrt{b(\sigma_n X)}$ 及短尺度包络 $W_{\rm env}(X)=\sup_{s\ge 0}e^{-\delta s}\sqrt{b(\sigma_{-s}X)}$（[record.md](../../20261211-conformal-locality/ray/record.md)）。由单侧递减界 $b(\sigma_u Y)\le e^{6u}b(Y)$（$0\le u\le 1$）直接给出 $W_{\rm env}(X)\le e^{3+\delta}P(X)$。

## Global Two-Time Logarithmic Inequality

记 $\tilde B_X(t):=B_{(4t)^{-1/2}}(X)$，$L_X(t):=\log\tilde B_X(t)$（$t>0$）。定义五项线性差分算子
$$
\mathcal D(L)(t_1,t_2):=L\!\left(\frac{t_1 t_2}{t_1+t_2}\right)-L(t_1)-L(t_2)-L\!\left(\frac{t_1+t_2}{4}\right)+2L\!\left(\frac{t_1+t_2}{2}\right). \tag{1}
$$
注意 (1) 的各项系数之和为 $1-1-1-1+2=0$，对任意常值函数精确为零。

**命题 1（全局两时对数差分界）**　存在与切线及参数无关的常数 $C>0$，使每条 $X\in\mathcal K$ 与一切 $t_1,t_2>0$（记 $\bar t=\frac{t_1+t_2}{2}$）均满足
$$
\left|\mathcal D(L_X)(t_1,t_2)\right|\le C\left(\frac{t_1}{t_2}+\frac{t_2}{t_1}\right)^{1/4}\!\left(\sqrt{E_{(4t_1)^{-1/2}}(X)}+\sqrt{E_{(4t_2)^{-1/2}}(X)}+\sqrt{E_{(4\bar t)^{-1/2}}(X)}\right). \tag{2}
$$

**证明**　取 $\epsilon=\tfrac12\min(t_1,t_2)>0$。由 $\rho_c([0,L])\le C L$ 知 $v_\epsilon\in\mathcal K_X$，自伴半群律在 $\mathcal K_X$ 内给出精确等式
$$
\langle v_{t_1},v_{t_2}\rangle=\langle e^{-(t_1-\epsilon)H}v_\epsilon,e^{-(t_2-\epsilon)H}v_\epsilon\rangle=\|e^{-(\bar t-\epsilon)H}v_\epsilon\|^2=\|v_{\bar t}\|^2. \tag{3}
$$
由 [dual.md](../../20261211-ising-c4-02-entropy/beam/dual.md) 式 (3) 后的余弦时间高斯分片估计，$v_t\in\operatorname{Dom}(e^{Q/(8t)})$，故在 $\mathcal K_X$ 内将 $W_s=B_s^{-1}V_s+P_s^\circ$ 左乘 $s^{1/2}e^{-s^2 Q/2}$ 得
$$
v_t=v_t^{\rm main}+r_t,\qquad v_t^{\rm main}:=\frac{1}{2\sqrt t\,\tilde B_X(t)}e^{-\frac{Q}{4t}}\zeta,\qquad r_t:=(4t)^{-1/4}e^{-\frac{Q}{8t}}P_{(4t)^{-1/2}}^\circ. \tag{4}
$$
记调和平均 $t_{\rm harm}:=\frac{t_1 t_2}{t_1+t_2}$ 并取 $r=(4t_{\rm harm})^{-1/2}$，则 $\frac{1}{4t_1}+\frac{1}{4t_2}=\frac{1}{4t_{\rm harm}}=r^2$，从而
$$
\langle e^{-\frac{Q}{4t_1}}\zeta,e^{-\frac{Q}{4t_2}}\zeta\rangle=\|e^{-\frac{r^2}{2}Q}\zeta\|^2=\frac{B_r}{r}=2\sqrt{t_{\rm harm}}\,\tilde B_X(t_{\rm harm}).
$$
代入 $v_{t_1}^{\rm main},v_{t_2}^{\rm main}$ 及 $(t_1,t_2)=(\bar t,\bar t)$（此时 $t_{\rm harm}=\bar t/2$），同乘 $2\sqrt{t_1+t_2}$ 得
$$
2\sqrt{t_1+t_2}\,\langle v_{t_1}^{\rm main},v_{t_2}^{\rm main}\rangle=\frac{\tilde B_X(t_{\rm harm})}{\tilde B_X(t_1)\tilde B_X(t_2)},\qquad 2\sqrt{t_1+t_2}\,\|v_{\bar t}^{\rm main}\|^2=\frac{\tilde B_X(\bar t/2)}{\tilde B_X(\bar t)^2}. \tag{5}
$$
因 $\|e^{-Q/(8t)}\|_{\rm op}\le 1$ 且 $c_*\le\tilde B_X\le C_*$，$E_s\le C_*^2-1$，有 $\|v_t^{\rm main}\|\le C' t^{-1/4}$ 与 $\|r_t\|\le C' t^{-1/4}\sqrt{E_{(4t)^{-1/2}}(X)}$。由 (3)–(5) 及 $2\sqrt{t_1+t_2}(t_1 t_2)^{-1/4}=2(t_1/t_2+t_2/t_1+2)^{1/4}$、$2\sqrt{t_1+t_2}\,\bar t^{-1/2}=2\sqrt 2$，得 (5) 两端之差受 (2) 右端控制。又 (5) 两端恒落在紧正区间 $[c_*/C_*^2,C_*/c_*^2]$ 内，在该区间应用 $|\log x-\log y|\le(C_*^2/c_*)|x-y|$ 即得 (2)。$\square$

## Closed-Form Solution of the Functional Equation

**引理 2（自动光滑性与二参数通解）**　设连续函数 $\ell:(0,\infty)\to\mathbb R$ 满足 $\mathcal D(\ell)(t_1,t_2)=0$（$\forall t_1,t_2>0$）与 $\ell(1)=0$。则 $\ell\in C^\infty((0,\infty))$，且存在唯一实数 $c_1,B\in\mathbb R$ 使
$$
\ell(t)=c_1\log t+B\left(1-\frac1t\right)\qquad (\forall t>0). \tag{6}
$$

**证明**　任取 $t_0>0$，固定 $\varphi\in C_c^\infty((2t_0,3t_0))$ 满足 $\int\varphi(u)\,du=1$。当 $|t_1-t_0|<t_0/4$ 且 $u\in(2t_0,3t_0)$ 时，$0<t_1<u$，由 $\mathcal D(\ell)(t_1,u-t_1)=0$ 对 $\varphi(u)\,du$ 积分得
$$
\ell(t_1)=\int_{2t_0}^{3t_0}\!\left[-\ell(u-t_1)+\ell\!\left(\frac{t_1(u-t_1)}{u}\right)-\ell\!\left(\frac{u}{4}\right)+2\ell\!\left(\frac{u}{2}\right)\right]\varphi(u)\,du.
$$
第一项令 $w=u-t_1$，第二项令 $y=\frac{t_1(u-t_1)}{u}=t_1-\frac{t_1^2}{u}$（在 $u\in(2t_0,3t_0)$ 上 $\partial_u y=t_1^2/u^2\ge(3/4)^2/9=1/16>0$，为关于 $(t_1,u)$ 光滑的微分同胚），立即把 $\ell(t_1)$ 表为连续函数对光滑核的积分，故 $\ell\in C^\infty((0,\infty))$。

对 $\mathcal D(\ell)(t_1,t_2)=0$ 作用 $(\partial_{t_1}-\partial_{t_2})$，仅依赖 $t_1+t_2$ 的后两项消失，得
$$
\frac{t_2-t_1}{t_1+t_2}\,\ell'\!\left(\frac{t_1 t_2}{t_1+t_2}\right)=\ell'(t_1)-\ell'(t_2).
$$
对任意 $s_0,z\in\mathbb R$，令 $\tau=\frac12 e^{s_0}$，$t_1=(1+e^{2z})\tau=e^{s_0+z+\log\cosh z}$，$t_2=(1+e^{-2z})\tau=e^{s_0-z+\log\cosh z}$，则 $\frac{t_1 t_2}{t_1+t_2}=\tau$，$\frac{t_2-t_1}{t_1+t_2}=-\tanh z$。设 $\phi(s):=e^s\ell'(e^s)$，同乘 $2\tau\cosh z=e^{s_0}\cosh z$ 得
$$
e^{-z}\phi(s_0+z+\log\cosh z)-e^z\phi(s_0-z+\log\cosh z)=-2\sinh(z)\,\phi(s_0-\log 2).
$$
用 $\log\cosh z=\frac12 z^2+O(z^4)$ 在 $z=0$ 处展开到三阶：

* 一阶项系数给出 $\phi(s_0)-\phi'(s_0)=\phi(s_0-\log 2)$；
* 三阶项中，$e^{-z}\phi(s_0+z+\frac12 z^2)$ 内 $\phi''(s_0)$ 的系数为 $\frac36-\frac12=0$，$\phi'(s_0)$ 的系数为 $-\frac12+\frac12=0$，故左端 $z^3$ 系数恰为 $\frac13(\phi'''(s_0)-\phi(s_0))$，与右端 $-\frac13\phi(s_0-\log 2)=-\frac13(\phi(s_0)-\phi'(s_0))$ 比较即得 $\phi'''(s_0)=\phi'(s_0)$（$\forall s_0\in\mathbb R$）。

于是 $\phi(s)=c_1+A e^s+B e^{-s}$；代回 $\phi(s)-\phi'(s)=\phi(s-\log 2)$ 得 $c_1+2Be^{-s}=c_1+\frac12 Ae^s+2Be^{-s}$，迫使 $A=0$。积分 $t\ell'(t)=c_1+B t^{-1}$ 并用 $\ell(1)=0$ 得 (6)。直接核验知 $\mathcal D(1)=\mathcal D(\log t)=\mathcal D(t^{-1})=0$。$\square$

## Logarithmic Slope Rigidity and Identification of the Marginal Coupling

设 $X_i\in\mathcal K$ 满足 $r_i:=\sqrt{b(X_i)}>0$、$P(X_i)\le K r_i$（$K<\infty$ 固定）且
$$
\int_{-\infty}^\infty e^{-2\delta|\tau|}E_{e^\tau}(X_i)\,d\tau=o(r_i^2)\qquad (i\to\infty). \tag{7}
$$
由 [dual.md](../../20261211-ising-c4-02-entropy/beam/dual.md) 式 (3)、[gaussian.md](../../20261211-ising-c4-03-even-channel/ray/gaussian.md) 式 (1) 与 [single.md](../../20261211-conformal-locality/ray/single.md) 式 (1) 的上界 $\Delta_Y^+(1)\le C P(Y)^2$，对一切 $s>0$ 逐点有
$$
|\dot B_s(X_i)|=2|(\mathfrak h_s-\tfrac12)[V_s]_{X_i}|\le C\sqrt{d_V(s)_{X_i}}\le C' P(\sigma_{-\log s}X_i)\le C'' K e^{\delta|\log s|}r_i. \tag{8}
$$

**定理 3（远离固定点集的排除与固定点邻域的边际约化）**　在上述候选前提与序列假设 (7) 下：

1. **远离固定点集不可能出现**：必有 $r_i=\sqrt{b(X_i)}\to 0$。
2. **纯对数斜率刚性**：令 $\ell_i(t):=r_i^{-1}(L_{X_i}(t)-L_{X_i}(1))$，则 $\{\ell_i\}$ 的任一局部一致聚点必具纯对数形式 $\ell(t)=c_1\log t$（奇异项 $B=0$）。
3. **接入薄面相位与单纤维长度和式**：沿抽出的收敛子列 $X_i\to X_*\in F$ 及 $\ell_i\to c_1\log t$，[phase.md](../../20261211-conformal-locality/ray/phase.md) 式 (2) 将混合读数 $F_{X_i}(t)=c_{X_i}(Q_i e^{-tH_i}U_i)$ 的标量迹部分 $J_{\ell,i}$ 压至 $o(r_i)$；再结合 [fiber.md](../../20261211-ising-c4-02-entropy/infinite/fiber.md) 式 (2) 与 [near.md](../../20261211-conformal-locality/ray/near.md)、[slope.md](../../20261211-conformal-locality/ray/slope.md) 式 (2) 的固定点初级标量分解 $O=\sum_{3-\delta\le h\le 3+\delta}O_h$，一切 $h\ne 3$ 分量对 $c_1$ 的贡献恒为零，且
$$
-c_1 a_*=2\Re\langle v_{1,X_*},\nu_{X_*}(1)Z_{*,3}\rangle_{X_*},\qquad a_*:=\frac{\sqrt\pi}{2 B_1(X_*)}>0. \tag{9}
$$
特别地，若每个 $X_*\in F$ 上均无使 $\Re\langle v_{1,X_*},\nu_{X_*}(1)Z_{*,3}\rangle_{X_*}\ne 0$ 的维数三翻号偶初级标量，则上述序列 $(X_i)$ 不存在；进而对**任意**满足 $0<\int b\,dm<\infty$ 的 $\sigma_\tau$ 不变正测度 $m$，均有不依赖 $m$ 的双侧等价
$$
\int_{\mathcal K}b(X)\,dm(X)\asymp\int_{\mathcal K}E_1(X)\,dm(X). \tag{10}
$$

**证明**　由 (7) 抽子列后存在全测集 $\mathcal G\subset(0,\infty)$ 使每个 $t\in\mathcal G$ 均有 $E_{(4t)^{-1/2}}(X_i)/r_i^2\to 0$。

先证第 1 项。反设沿某子列 $r_i\to r_*>0$。由 $|L_{X_i}(t)|\le M_*$ 及 (8)，Arzelà–Ascoli 抽出 $L_{X_i}\to L_\infty$ 局部一致于 $(0,\infty)$。在稠密全测集 $\{(t_1,t_2)\in(0,\infty)^2:t_1,t_2,\bar t\in\mathcal G\}$ 上由 (2) 得 $\mathcal D(L_\infty)=0$，连续性延拓至 $(0,\infty)^2$。对 $L_\infty-L_\infty(1)$ 用引理 2 得 $L_\infty(t)=c_0+c_1\log t-B/t$。因 $|L_\infty(t)|\le M_*$ 在 $t\to\infty$ 与 $t\to 0^+$ 两端一致有界，必有 $c_1=B=0$，从而 $B_s(X_i)-B_1(X_i)\to 0$ 局部一致。代入 [angle.md](../../20261211-ising-c4-03-even-channel/ray/angle.md) 热时积分式
$$
\sup_{1\le p\le 2}\left\|C_{p,i}-\frac{\sqrt\pi}{2B_1(X_i)}e^{-p\Lambda_i}\zeta_i\right\|\le C\int_0^\infty s^{-5/2}e^{-1/(4s^2)}\!\left(\sqrt{E_s(X_i)}+|B_s(X_i)-B_1(X_i)|\right)ds, \tag{11}
$$
由有界控制收敛知右端趋零，与 [angle.md](../../20261211-ising-c4-03-even-channel/ray/angle.md) 式 (3) 的下界 $\ge c_K r_i\to c_K r_*>0$ 矛盾。故 $r_i\to 0$。

次证第 2 项。因 $\mathcal D$ 消去常数 $L_{X_i}(1)$，将 (2) 两边同除以 $r_i$ 得 $|\mathcal D(\ell_i)(t_1,t_2)|\to 0$（$t_1,t_2,\bar t\in\mathcal G$）。由 (8) 知 $\ell_i(1)=0$ 且 $|t\ell_i'(t)|\le C_1 K\max(t^{\delta/2},t^{-\delta/2})$。任取局部一致极限 $\ell_i\to\ell$，引理 2 给出 $\ell(t)=c_1\log t+B(1-t^{-1})$。当 $t\in(0,1/2)$ 时积分导数界得 $|\ell(2t)-\ell(t)|\le C_2 K t^{-\delta/2}$；而 $\ell(2t)-\ell(t)=c_1\log 2+\frac{B}{2t}$ 且 $\delta/2<1/4<1$，令 $t\to 0^+$ 即得 $B=0$，故 $\ell(t)=c_1\log t$。

再证第 3 项。抽子列使 $X_i\to X_*\in F$（由 $b(X_*)=\lim r_i^2=0$）且 $\ell_i(t)\to c_1\log t$。由 [angle.md](../../20261211-ising-c4-03-even-channel/ray/angle.md) 式 (2) $|4s^2 F_X((4s^2)^{-1})-2+2\dot B_s/B_s|\le C\sqrt{E_s}$ 及 $\partial_{\log s}=-2t\partial_t$，对每个 $t>0$ 有 $r_i^{-1}(F_{X_i}(t)-2t)\to 4c_1 t$。任取 $0<t_0<t_1<\infty$，差窗 $\chi_{t_0,t_1}(M):=\int_{t_0}^{t_1}e^{-uM^2}\,du$ 为偶 Schwartz 函数，且 $W_{\rm env}(X_i)\le e^{3+\delta}K r_i\to 0$，故 [phase.md](../../20261211-conformal-locality/ray/phase.md) 式 (2) 直接给出
$$
c_{X_i}\!\left(Q_i J_{\ell,i}\big[e^{-t_0 M_i^2}-e^{-t_1 M_i^2}\big]\right)=c_{X_i}\!\left(Q_i J_{\ell,i}[M_i^2\chi_{t_0,t_1}(M_i)]\right)=o(W_{\rm env}(X_i))=o(r_i),
$$
即 $F_{X_i}(t_1)-F_{X_i}(t_0)$ 中的标量迹部分消失至 $o(r_i)$，纯剪切部分满足 $r_i^{-1}(c_{X_i}(Q_i J_{t,i}[e^{-t_1 M_i^2}-e^{-t_0 M_i^2}])-2(t_1-t_0))\to 4c_1(t_1-t_0)$。

利用 Cauchy–Schlömilch 积分 $\frac{2}{\sqrt\pi}\int_0^\infty e^{-w^2-u^2\lambda^2/w^2}\,dw=e^{-2u\lambda}$ 对 $d\|E_{\Lambda_i}(\lambda)\zeta_i\|^2$ 积分，得精确恒等式
$$
2u\|e^{-u\Lambda_i}\zeta_i\|^2=\frac{4}{\sqrt\pi}\int_0^\infty w e^{-w^2}B_{u/w}(X_i)\,dw\qquad (\forall u>0). \tag{12}
$$
由 (8) 给出的指数增长控制 $\max((u/w)^\delta,(w/u)^\delta)$（$\delta<1/2$）在 $w e^{-w^2}dw$ 下可积，将 $B_{u/w}(X_i)=B_1(X_i)(1-2c_1 r_i\log(u/w)+o(r_i))$ 代入 (12)，并用 [single.md](../../20261211-conformal-locality/ray/single.md) 式 (1) 的 $2u\|e^{-u\Lambda_i}\zeta_i\|^2=a_{c,X_i}(u)^{-1}+O_K(r_i^2)$ 以及 [relative.md](../../20261211-ising-c4-03-even-channel/ray/relative.md) 式 (3) 的迹预解界 $a_{\ell,X_i}(u)=\int\frac{u}{M^2+u^2}d\rho_{\ell,X_i}(M)=O_K(r_i^2)$，立即得到自旋二剪切预解积分 $a_X(u)=\int_0^\infty\frac{u}{M^2+u^2}d\rho_{2,X}(M)=2a(\sigma_{-\log u}X)$ 的一阶对数漂移：
$$
\lim_{i\to\infty}\frac{a_{X_i}(u)-a_{X_i}(1)}{r_i}=2c_1 a_*\log u\quad (\forall u>0),\qquad \lim_{i\to\infty}\frac{\dot a(\sigma_\tau X_i)}{r_i}=-c_1 a_*\quad (\forall\tau\in\mathbb R). \tag{13}
$$
最后，对每个 $\tau\in\mathbb R$ 在 $\sigma_\tau X_i$ 上应用 [fiber.md](../../20261211-ising-c4-02-entropy/infinite/fiber.md) 式 (2)（其中 [vector.md](../../20261211-ising-c4-02-entropy/balance/vector.md) 式 (1) 已证 $u_X=0$）与 [relative.md](../../20261211-ising-c4-03-even-channel/ray/relative.md) 式 (1) 的 $B_{\sigma_\tau X_i}(1)=O_K(r_i^2)$：
$$
\frac{\dot a(\sigma_\tau X_i)}{r_i}=2\Re\left\langle v_{1,\sigma_\tau X_i},\frac{N_{1,\sigma_\tau X_i}}{r_i}\right\rangle+O_K(r_i).
$$
按 [near.md](../../20261211-conformal-locality/ray/near.md) 与 [slope.md](../../20261211-conformal-locality/ray/slope.md) 式 (2)，归一化迹在 $X_*$ 上的极限分解为有限个初级标量 $O=\sum_{3-\delta\le h\le 3+\delta}O_h$，故 $N_{1,\sigma_\tau X_i}/r_i$ 在共同带强极限下趋于 $\sum_h e^{(3-h)\tau}\nu_{X_*}(1)Z_{*,h}$，而 $v_{1,\sigma_\tau X_i}\to v_{1,X_*}$ 与 $\tau$ 无关。与 (13) 比较得对一切 $\tau\in\mathbb R$ 成立
$$
-c_1 a_*=2\sum_{3-\delta\le h\le 3+\delta}e^{(3-h)\tau}\,\Re\langle v_{1,X_*},\nu_{X_*}(1)Z_{*,h}\rangle_{X_*}.
$$
指数函数族 $\{e^{(3-h)\tau}\}_h$ 线性无关，故所有 $h\ne 3$ 项皆为零，且成立 (9)。当 (9) 右端在 $F$ 上恒为零时，$c_1=0$，同第一段代入 (11)（此时 $|B_s(X_i)-B_1(X_i)|/r_i\le C_K e^{\delta|\log s|}$ 且逐点趋零，因 $\delta<1/2<3/2$ 满足控制收敛）即与 [angle.md](../../20261211-ising-c4-03-even-channel/ray/angle.md) 式 (3) 矛盾。再对任意违反 (10) 下盖的不变测度列 $m_i$（归一为 $\int b\,dm_i=1$，$\int E_1\,dm_i\to 0$）在概率测度 $b\,dm_i$ 下用 Chebyshev 选取 $P(X_i)\le 2D_\delta r_i$ 且满足 (7) 的代表点 $X_i$，即证 (10)。$\square$

## Explicit Bessel Operator Sharpness Model

说明为什么不额外排除 (9) 中的维数三耦合 $\Re\langle v_{1,X_*},\nu_{X_*}(1)Z_{*,3}\rangle_{X_*}$ 时，抽象内部振子公理无法单独推出 $c_1=0$。

**命题 4（一维 Bessel 算子反例）**　在 $\mathcal H=L^2((0,\infty),d\lambda)$ 上取长度平方算子 $(Q\psi)(\lambda)=\lambda^2\psi(\lambda)$。对充分小的参数 $\delta_\nu>0$，令 $\nu=-\frac12+\delta_\nu$，取径向 Bessel 自伴算子
$$
H_\nu=-\partial_\lambda^2+\frac{\nu^2-1/4}{\lambda^2}=-\partial_\lambda^2+\frac{\delta_\nu(\delta_\nu-1)}{\lambda^2},\qquad \zeta_\nu(\lambda)=\lambda^{\delta_\nu}.
$$
则该模型同时满足：

* **精确二重对易与局部调和**：$[Q,[H_\nu,Q]]=8Q$，$H_\nu\zeta_\nu=0$（$\lambda>0$），且对一切在无穷快降的光滑实函数 $f$（含 $f(\lambda)=e^{-p\lambda}$，$p>0$），分部积分边界项在 $\lambda\downarrow 0$ 处以 $\lambda^{2\delta_\nu}\to 0$ 消失，故 $\|H_\nu^{1/2}(f\zeta_\nu)\|^2=\|f'\zeta_\nu\|^2$；
* **两波精确平行（零夹角）**：由 Bessel 热核的 Weber 公式，$(e^{-tH_\nu}U_\nu)(\lambda)=c_\nu t^{-1/2-\delta_\nu}e^{-\lambda^2/(4t)}\zeta_\nu(\lambda)$（其中 $c_\nu=[2^{2\delta_\nu}\Gamma(\frac12+\delta_\nu)]^{-1}$ 使 $\langle\zeta_\nu,e^{-tH_\nu}U_\nu\rangle=1$），故对全部 $s>0$ 有 $W_s=B_s^{-1}V_s$，即 **$E_s=A_s B_s-1\equiv 0$**；
* **非零对数斜率与正二阶余弦差**：$B_s=\frac12\Gamma(\frac12+\delta_\nu)s^{-2\delta_\nu}$，即 $\tilde B(t)=\tilde B(1)t^{\delta_\nu}$（对数斜率 $c_1=\delta_\nu/r_i>0$）；同时 $a_c(p)=\langle U_\nu,p(H_\nu+p^2)^{-1}U_\nu\rangle=\frac{\Gamma(\frac12-\delta_\nu)}{2^{2\delta_\nu}\Gamma(\frac12+\delta_\nu)}p^{2\delta_\nu}$，由 Legendre 倍角公式展开得余弦变分差的一阶项精确对消，二阶严格为正：
$$
\Delta_\nu^+(p)=2p\|e^{-p\lambda}\zeta_\nu\|^2-\frac{1}{a_c(p)}=p^{-2\delta_\nu}\!\left[\frac{\Gamma(1+2\delta_\nu)}{2^{2\delta_\nu}}-\frac{2^{2\delta_\nu}\Gamma(\frac12+\delta_\nu)}{\Gamma(\frac12-\delta_\nu)}\right]=\frac{\pi^2}{3}\delta_\nu^2+O(\delta_\nu^3)>0.
$$

物理上，[phase.md](../../20261211-conformal-locality/ray/phase.md) 式 (2) 中的 $Q$ 属于共形代数生成元 $b_{\rm null}(Y^2+Q)\in\mathfrak{so}(3,2)$，由初级表示正交性抹去标量迹与无迹应力的二点交织；而 (9) 中的 $\nu_{X_*}(1)=1-\mu_{X_*}(e^{ix})$ 插入超出 $\mathfrak{so}(3,2)$ 的光面应力通量高阶矩，允许读取三维 CFT 中的 Osborn–Petkou 自旋二—自旋二—标量三点结构 $\langle T\,T\,O_3\rangle_{X_*}$。
