# 一格体温度改动控制粗格上两条磁腿的行列式

为研究升温侧的长距尾，本页只在有限图工作。另引一项较强的候选输入，明确写在下面。无须假设热维数存在或能量协方差局部可积。

## 用到的外键比较

$R$ 为充分大的偶数。有限零场铁磁图在 $Q_{\lfloor0.9 R\rfloor}(o)$ 内保持完整临界格，外图任意，内点没有外接边。$x,y$ 是两枚外点，记 $\Delta E$ 为在外部添加一条耦合 $\ell\sigma_x\sigma_y$ 后于 $\ell=0$ 求导，$E$ 为未添该键的期望。故 $\Delta E F=\operatorname{Cov}(F,\sigma_x\sigma_y)$。采用 t16w [有序热差 (1)](../20261211-conformal-locality/thermal-seam/thermal.md)（ff5cdb1a）的单外键一阶版。设 $B$ 为该稿 $b_{\lfloor0.9 R\rfloor}$，则
$$
 |\Delta E F|\le C B E_0|F|,\qquad
      cB p_R\le\Delta E\varepsilon_e\le C B p_R .
 \tag{1}
$$
第一式对 $Q_{\lfloor0.7R\rfloor}$ 内任意读数，第二式只需中心半径 $R/20$ 的键，$E_0$ 是原临界无限格。上游明确允许固定的任意严格内区比例。重要的是该倍数 $B$ 可以任意小，两个界用**同一个**倍数。本页不在改温后的图直接调用 (1)。

## 单个中心

在 $o$ 的半径 $R/20$ 盒内选取所有两端都在盒内的最近邻键，记为 $D_o$，$\mathcal T_R=R^3p_R$。把它们的耦合统一改为 $\beta_c-\theta/\mathcal T_R$。改后写 $G_\theta$。取 $a,b$ 为以 $o$ 为中心、边长 $R$ 的格立方体的两个相邻顶点。则有与外图无关的 $\theta_0,c>0$，对 $0\le\theta\le\theta_0$，
$$
 \boxed{\quad
   -\partial_\theta G_\theta(x,y)\ \ge\
       \frac c{q_R}
       \left|G_\theta(x,a)G_\theta(y,b)
               -G_\theta(x,b)G_\theta(y,a)\right| .
       \quad}
 \tag{2}
$$
这里仅对本格中心求导，外图所有键保持固定。

### 从临界内盒延拓一小段

令
$$
   S=\mathcal T_R^{-1}\sum_{e\in D_o}\varepsilon_e,\qquad
   W(z)=\exp[-zS-z^2 E_0 S^2/2] .
$$
中心化取原临界全格，外键 $\ell$ 与 $z$ 都不改变这个约定。在距中心 $R/5$ 的格盒外给定任意自旋，$|z|\le1$ 时
$$
             |E[W(z)\mid{\rm out}]|\le C.
 \tag{3}
$$
证法是[三维配对 (3)–(5)](pair.md)的条件版本。具体地，所有收缩仍用 $E_0$，标签都在 $R/20$ 以内。把第三近距离的上限由 $R$ 换为 $R/4$，所有用于条件化的小盒仍严格位于 $R/5$ 内，额外成本仅为 $C^N$。给出上述小盒的共同外部时，各条件律与原临界 DLR 规格相同，原证明逐项一致。再平均到指定的 $R/5$ 外部即得 (3)，因为 (2) 的整级数界可求和且 $1/p_R$ 与 $\lambda_R$ 可比。没有使用 $E|W(z)|$ 的统一上界。

令 $F=\sigma_a\sigma_b$。在 $a,b$ 处各取半径 $R/25$ 的格盒，和中心条件盒不交且互不邻接。分别给出三面后，磁点各自的条件均值绝对值至多 $C g_R$，由[局部条件估计 (1)](input.md)。三项条件独立。条件投影函数只依赖三面，且与 $\ell$ 无关，故 (1)、(3) 给
$$
 \begin{aligned}
    |EW(z)|&\le C, & |\Delta E W(z)|&\le C B,\\
    |E[FW(z)]|&\le C q_R, &|\Delta E[FW(z)]|&\le C B q_R .
 \end{aligned}
 \tag{4}
$$
取统一小圆盘使 $|E W|\ge1/2$。设 $A(z)=\Delta E W(z)/E W(z)$。则 $A(0)=0$，$-A'(0)=\Delta E S\ge cB$，因为 $D_o$ 有可比于 $R^3$ 的键数。(4) 与 Cauchy 估计给 $|A'(\theta)-A'(0)|\le C\theta B$，从而对小固定 $\theta_0$，
$$
  -\partial_\theta G_\theta(x,y)=-A'(\theta)\ge c'B,
  \qquad
  |\operatorname{Cov}_\theta(F,\sigma_x\sigma_y)|\le C B q_R .
 \tag{5}
$$
第一式用 $A(\theta)=G_\theta(x,y)-G_0(x,y)$，第二式是对 $E[FW]/E[W]$ 求外键导数。$B=0$ 也有效。

### 行列式的来源

对任何一张零场铁磁图，两份独立自旋 $\sigma,\tau$，写 $U=(\sigma-\tau)/2$、$V=(\sigma+\tau)/2$。置 $H_1=E[U_x V_y U_a V_b]$，$H_2=E[U_x V_y V_a U_b]$。均非负，可用[双副本展开](positive.md#切成两块只花有限的二阶项)。利用交换 $U,V$ 的对称性，
$$
  \operatorname{Cov}(\sigma_x\sigma_y,\sigma_a\sigma_b)=4(H_1+H_2),\qquad
   G(x,a)G(y,b)-G(x,b)G(y,a)=4(H_1-H_2).
$$
第二式直接展开 $E[(\sigma_x\tau_y-\tau_x\sigma_y)(\sigma_a\tau_b-\tau_a\sigma_b)]/2$。用 (5) 即得 (2)。
