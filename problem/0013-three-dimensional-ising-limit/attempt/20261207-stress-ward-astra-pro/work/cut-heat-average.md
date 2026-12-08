# 单位切面响应的热时间平均

保留[无限切面热核](full-cut-heat-response.md)的两枚分离磁窗、原法向缓冲及归一化。记每个面元在整数热时间的反对称矩阵元为 $v_x(i)$，包含 $\gamma$，对它作一次物理 Ward 差分
$$
 j_x(i)=R[v_x(i+1)-v_x(i)].
$$
同一层上的两个自旋乘子对易，所以逐点有 $v_x(0)=0$。真实的单位剪切为 $N_1=\sum_x j_x(0)$。对整数 $k\ge1$ 引入
$$
 A_k(T)=k^{-1}\sum_{i=0}^{k-1}T^i,\qquad
 j_x[A_k]=k^{-1}\sum_{i=0}^{k-1}j_x(i)=R v_x(k)/k.                  \tag{1}
$$
这里的 $A_k$ 作用于两内根之间的同一个偶态。两枚外磁窗无需随 $i$ 另作平均。

## 保留整个切面的最大估计

对任意固定 $b>0$，存在常数 $C_b$ 使
$$
 \sum_x\sup_{0\le m<n\le bR}
 \frac1R\left|\sum_{i=m}^{n-1} j_x(i)\right|\le C_b\delta_R.        \tag{2}
$$
证明只需格上整数时间。在半径 $M_0R$ 的中心盘，切向折叠的一条奇磁腿为 $O_b(u_R/R)$，另一条为 $O_b(u_R)$。两窗与内根的法向缓冲有统一正下界。对 $l=|x|_\infty>M_0R$，两腿分别至多 $C_bRu_R/l^2$ 和 $C_bRu_R/l$。因而 $|v_x(i)|$ 在整个时间区间具有同一个逐点上盖，中心盘上为 $C_bu_R^2/R$，盘外为 $C_b R^2u_R^2/l^3$。对位置求和得 $C_b R u_R^2=C_b\delta_R$。交换求和与上确界无需连续热时间估计，因为括号内逐面元严格等于 $R[v_x(n)-v_x(m)]$。同理，$|x|_\infty>MR$ 的 (2) 左端至多 $C_b\delta_R/M$。磁腿的有限格距估计见[矩形剪切](rectangle-shear-response.md)。

例如对中心盘与远环可各自选择不同的格上起止时间，只须窗口长度至少为 $k$。相应平均的绝对值在全面上之和至多 $C_b R\delta_R/k$。更一般地，令实数 $c_i(x)$ 在 $0\le i<\lfloor bR\rfloor$ 外补零，逐位置分部求和给出
$$
 \sum_x\left|\sum_i c_i(x)j_x(i)\right|
 \le C_b R\delta_R\sup_x\sum_{i\in\mathbb Z}|c_i(x)-c_{i-1}(x)|.       \tag{3}
$$

## 两个固定点源

上述最大估计也直接适用于原题的两个格点磁源。取非零接触记录中的原点对 $y,z$，使 $G(y,z)\asymp a_R$，并在每个热时间使用同一分母 $2G(y,z)$。在 $i$ 格间隙的矩形中，上内层和 $y$ 一起移动 $(i-1)n$，下内层及 $z$ 固定。$1\le i\le bR$ 时，四种内外距离均至少为 $cR$。把逐元反对角差沿切向 $q$ 的中键折叠后，每个上盖项由一条两点函数的一阶差和另一条两点函数的和相乘，两外根在这两腿间可以互换。盘内乘积至多 $C_ba_R^2/R$。在 $l\ge M_0R$ 的切环上则至多 $C_ba_l^2/l$，其中用了两点格差界 $|\nabla_q G|\le C a_l/l$。滑动红外上界给 $a_l\le C(R/l)a_R$。所以除回原分母并对位置求和后，中心盘与外壳分别贡献 $O_b(\delta_R)$ 和 $O_b(\delta_R R/l)$。逐点 $i=0$ 的对角差为零，式 (1)–(3) 原样成立，常数对放在既定两窗内的点对一致。[固定点对和归一化](fixed-magnetic-pair.md)

## 正分支的平均值

固定 $t>0$，取 $k=\lfloor tR\rfloor$。在正 Coulomb 子列，令 $A_f$ 为原切面处的二维 Fourier 磁腿，$\delta_R\to\delta_*>0$。式 (1) 只涉及一个正时刻的原始矩阵元。先用 (2) 的远尾恢复无限面，再用[偶谱热矩](sharp-even-cut.md)的两个交叉配对，就有
$$
 \lim_R\sum_x j_x[A_k]=\frac{2\gamma\delta_*}{t}
 \int(1-e^{-2t|p|})p_q\sin(3p_q/2)|A_f(p)|^2\frac{d^2p}{(2\pi)^2}.
$$
外磁窗有法向缓冲，可在积分内令 $t\downarrow0$。这给出单位面交叉配对的系数；任何原 Ward 余量都须由 $1-A_k$ 的响应连同已知配对与接触的差额解释。

## 弱分支上的原切口余量

若 $\delta_R\to0$，取任意预定格上长度 $R\delta_R\ll k_R\le R$。式 (1)–(2) 在不损失对数的情况下给出
$$
 \sum_x |j_x[A_{k_R}]|=O(R\delta_R/k_R)=o(1),\qquad
 D^+=\mathcal C_R-r\sum_x j_x[1-A_{k_R}]+o(1).
$$
后一式沿用 $D^+=B_4^++B_6^+=\mathcal C_R-rN_1$ 的原符号，$j_x[\cdot]$ 指在单位切口插入所示乘子。可令 $k_R=o(R)$ 且 $k_R/(R\delta_R)$ 以任意慢的速度发散。阈值 $R\delta_R$ 是这个上界的适用边界，其实际最优阶仍未知。

对能量 $E\ge0$，$A_k(e^{-E})=(1-e^{-kE})/[k(1-e^{-E})]$，在零点连续取一，且 $0\le 1-A_k(e^{-E})\le\min(1,(k-1)E/2)$。因此留下的是一个明确的光滑互补乘子。原有号谱的总变差可能随格距增大；控制互补读数到 $\mathcal C_R/r+o(1)$ 仍是闭合条件。式 (2) 只约束热时间的累积响应，单一正时间的估计见[无限切面热核](full-cut-heat-response.md)。
