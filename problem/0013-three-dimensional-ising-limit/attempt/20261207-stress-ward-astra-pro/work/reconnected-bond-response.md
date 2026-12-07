# 单键独立重接与完整平移之差

沿用原来错开 $1.5q$ 的两枚正磁窗和切口，记 $O=F_fF_g$，$q=e_1,n=e_3$，切口下、上两层自旋分别为 $\sigma_x,\tau_x$，$\beta=\beta_c$。在整个切面上把所有上端沿 $+Lq$ 或 $-Lq$ 重接 $L$ 格。也可在未扰动的原格分别只重接一根键，并对各根的**已重新归一化**的 Gibbs 响应求和。对这两种操作取相同的中心差及 Ward 因子 $R/(2L)$，用 $K_{R,L}$ 表示前者减后者。在一整段介观 $L$ 上，有
$$
 K_{R,L}=\left(1-\frac{2\gamma L_c}{z_\infty}\right)\mathcal C_R+o(1),
 \qquad 1-\frac{2\gamma L_c}{z_\infty}>\frac1{140}.                 \tag{1}
$$
对原来的一格重接，若指定通量匹配接触，则相反有 $K_{R,1}\le-\mathcal C_R/99+o(1)$。两式使用的是同一批原磁源。这里的多键读数将各单键缺陷自身的配分函数变化全部计入，区别于[原态 Boltzmann 因子的子集展开](cut-orientation-bias.md)。

## 逐个重接集合取 Gibbs 均值

先取沿 $q$ 周期的有限切面 $\Gamma$，取自由时间端，再按[原切面耗尽](flat-flux-exhaustion.md)传递原格读数。给定 $A\subseteq\Gamma$，令 $\langle O\rangle_{A,\pm}$ 为只将 $x\in A$ 的穿面键由 $\sigma_x\tau_x$ 改成 $\sigma_x\tau_{x\pm Lq}$ 后的 Gibbs 均值。每个 $A$ 使用自己的配分函数。所有边始终是铁磁边。令 $C_{R,L}$ 表示 $A=\Gamma$ 的有向均值差乘 $R/(2L)$，并设置
$$
 K_{R,L}= C_{R,L}-\frac{R}{2L}\sum_{x\in\Gamma}
       \big(\langle O\rangle_{\{x\},+}-\langle O\rangle_{\{x\},-}\big).
$$
在有限图，对 $A\mapsto\langle O\rangle_{A,\pm}$ 取子集 Möbius 差，再对大小至少二的集合求和，恰为 $K_{R,L}$ 的两种取向之差（含同一 Ward 因子）。全图重接可整齐平移上半部，故 $C_{R,L}$ 是原二点磁读数在上窗的 $L$ 格中心差；特别 $C_{R,1}=\mathcal C_R$。将差移到光滑磁窗，固定 $L/R\le d_0$ 时一致有
$$
            C_{R,L}=\mathcal C_R+O((L/R)^2).
$$
对同一个上窗作连续延拓，两个中心差相对一阶导数的点态误差由三阶导数乘 $(L/R)^2+R^{-2}$ 控制。相应固定紧支包络与下窗在原归一化下有有界磁二点读数。

记 $s=\sinh\beta,\ c=\cosh\beta,\ t=\tanh\beta,\ g_1=G(n)$。任一单键扰动的原 Boltzmann 比为
$$
 H_x^\pm=\exp\{\beta\sigma_x(\tau_{x\pm Lq}-\tau_x)\}.
$$
在无限格其归一化 $z_L=\langle H_x^\pm\rangle$ 与位置、取向无关。展开两个指数得到
$$
 z_L=c^2-scg_1+scG(n+Lq)-s^2G(Lq),\qquad
 z_\infty=\lim_{L\to\infty}z_L=c^2-scg_1=(1+r_1)/2 ,
$$
其中 $r_1=\cosh(2\beta)-\sinh(2\beta)g_1$ 是单键翻号比。由 GKS 沿 $n$ 键有 $G(n+Lq)\ge g_1G(Lq)\ge tG(Lq)$，故 $z_L\ge z_\infty$。另一方面 $\sum_x(H_x^+-H_x^-)=sc\sum_x(\sigma_x\tau_{x+Lq}-\sigma_{x+Lq}\tau_x)$：展开中的同层两自旋项沿 $q$ 重排抵消。对 $O$ 取协方差，单键有向响应的和因此是 $N_R(1,L)/z_L$，其中 $N_R(1,L)$ 保留[真实长矩形归一化](rectangle-shear-response.md)。故
$$
                   K_{R,L}=C_{R,L}-N_R(1,L)/z_L .                  \tag{2}
$$
若采用两侧切向均周期的有限盒，上述重排及单键归一化在每个截面逐项成立。也可按 $q$ 周期、另一切向自由的矩形次序作证：给每条 $q$ 行用该行的 $z_L$，它沿该行恒定，且 $e^{-2\beta}\le z_L\le e^{2\beta}$。逐行重排后的面元为实际矩形对角差，固定 $R,L$ 按原耗尽的反射磁腿列尾估计即可传到无限面。具体地，先令 $q$ 周期趋于无穷，再令自由横宽趋于无穷，边缘行的一致有界乘子不改变该二维可和上盖。等价地可先在无限格按行定义单键和，两个同层项以相同真空扣除后，沿行两端的 $O_{R,L}(|x|^{-2})$ 二点腿积边界项消失。式 (2) 定义完整多键总量的极限。

## 对介观重接确定带符号幅度

在[单格宽矩形定理](rectangle-shear-response.md)给出的 $b_RR\le L\le\sqrt{b_R}R$ 中，$N_R(1,L)=2\gamma L_c\mathcal C_R+o(1)$ 一致成立。这里 $b_RR\to\infty,\ b_R\to0$，所以 $z_L\to z_\infty$ 也一致。由[零切向动量单键预算](fixed-shift-spectrum.md)，
$$
       2\gamma L_c\le r_1\le 513462102/520908721 ,
 \quad 1-\frac{2\gamma L_c}{z_\infty}\ge\frac{1-r_1}{1+r_1}>\frac1{140}.
$$
这就给出 (1)。特别是在非零接触尺度上，即使每一处长键都独立地做完整重接，再逐处加和，仍有严格正的阶一响应来自这些键同时重接。

## 一格重接的归一化

令 $g_2=G(n+q)$。在法向过键镜内折叠，$J$ 是上下镜像自旋异号的站集。对相邻两站 $x,v=x+q$ 有 $g_1-g_2=2\mathbb E[G_J(x,v)]$。当两站都在 $J$ 时，条件铁磁模型保留耦合 $2\beta$ 的本键，条件两点函数至少为 $\tanh(2\beta)$。又 $\mathbb P(x,v\in J)\ge((1-g_1)/2)^2$ 由域的正关联，也直接来自两条竖键的 GKS。因此
$$
        g_1-g_2\ge \tfrac12\tanh(2\beta)(1-g_1)^2 .
$$
[单位面元的两条异号腿](cut-connected-response.md) 在 (2) 的单键归一化中代回此差，以 $y=1-g_1$ 得
$$
 z_1=1+s^2(1-g_1)-sc(g_1-g_2)
       \le 1+s^2\{y-y^2/(1+t^2)\}\le1+s^2(1+t^2)/4 .
$$
[原三键比的有限子图估计](cut-orientation-bias.md)给 $r<a_0=2\beta/\sinh(2\beta)$，以及 $1/25\le u=t^2\le1/6$。使用 $\operatorname{artanh}(t)/t\le1+u/[3(1-u)]$ 得
$$
 r z_1\ <\ (1-3u/4+u^2/4)\frac{\operatorname{artanh}t}{t}
 \ \le\ 1-\frac{u(5-9u+2u^2)}{12(1-u)}<\frac{99}{100}.
$$
把 $L=1$ 的 (2) 代入原余项 $\mathcal D_R=\mathcal C_R-rN_R(1,1)$，得精确式
$$
 \mathcal D_R=(1-rz_1)\mathcal C_R+rz_1 K_{R,1}.
$$
于是 Ward 要求前述严格负的 $K_{R,1}$。无需假设匹配，原余项与两种真实多键读数还满足
$$
 \mathcal D_R+rz_1(K_{R,L}-K_{R,1})
   =\left(1-\frac{2\gamma L_c\,rz_1}{z_\infty}\right)\mathcal C_R+o(1)
   \ge \mathcal C_R/60+o(1) .                                       \tag{3}
$$
这里沿正接触尺度用 $2\gamma L_c/z_\infty<139/140,\ rz_1<99/100$。因此若原余项消失，同一原磁律中的合作用在由一格拉到上述介观长度时必须从负值跨到正值。式 (1) 已经给出长格距一端的系数，未确定的一端是 $K_{R,1}$ 的实际值。

## 原来两条不同键的交互项

还可在同一份有限体积 Möbius 差中逐条标出两类真正的边。把每个 $x$ 的操作拆成删除旧的竖键 $o_x$ 和加入新的斜键 $e_x^\pm$。从原图出发，任意选择一批旧边删除及一批新边加入，所得图仍为铁磁图。令 $I_{R,L}$ 表示只收每一对 $\{o_x,e_x^\pm\}$ 的二阶差，按原取向和 $R/(2L)$ 求和。对每一处，这个二阶差是同时改两键的均值减各自单改的两个均值，再加原均值。此前的 $K_{R,L}$ 恰收集至少涉及两个不同 $x$ 的差，这从对原边子集的展开按其涉及哪些 $x$ 归组即得。

只删旧边的均值在两种取向完全相同。只加斜键时，有限扰动的 Gibbs 密度比为 $(1+t\sigma_x\tau_{x\pm Lq})/(1+tG(n+Lq))$。故只加一键的有向和是 $b_LN_R(1,L)$，其中 $b_L=(1-t^2)/(1+tG(n+Lq))$。用 (2) 中单点整组重接的读数减去这一份，得到
$$
 I_{R,L}=\frac{\eta_L}{z_L}N_R(1,L),\qquad
 \eta_L=1-b_Lz_L
     =\frac{t g_1+t^2G(Lq)}{1+tG(n+Lq)}>0 .                      \tag{4}
$$
这是原竖键删去与相邻新键加入之间的带符号交互。每个二阶差都只需三站上的两条边；各部分均在各自完整 Gibbs 测度中测量。

在单位步上 $G(Lq)=g_1,\ G(n+q)\le1,\ g_1\ge t$，所以 $\eta_1\ge t g_1\ge1/25$。(2) 和 (4) 给无条件等式及单边界
$$
         K_{R,1}+\eta_1^{-1} I_{R,1}=\mathcal C_R,\qquad
         \max\{K_{R,1}, I_{R,1}\}\ge\mathcal C_R/26
             \quad (\mathcal C_R\ge0).                              \tag{5}
$$
若原 Ward 余项消失，则同一单位切面须同时满足
$$
 I_{R,1}=\frac{\eta_1}{rz_1}\mathcal C_R+o(1)
           \ge \mathcal C_R/25+o(1),\qquad
 K_{R,1}=(1-1/(rz_1))\mathcal C_R+o(1)\le-\mathcal C_R/99+o(1).
$$
另一方面，在 (1) 的整段实际 $L$ 上，无需原 Ward 匹配就有
$I_{R,L}=(2\gamma L_c\,t g_1/z_\infty)\mathcal C_R+o(1)$。在 $L_c=0$ 分支，每一处旧键与对应新键的交互有向总和已是绝对 $o(1)$，而涉及不同位置的多键交互合计为 $\mathcal C_R+o(1)$。
