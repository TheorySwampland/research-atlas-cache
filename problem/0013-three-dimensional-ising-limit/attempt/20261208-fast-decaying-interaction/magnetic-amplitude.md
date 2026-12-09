# 固定背侧窗的原轴磁振幅

固定[式 (29) 的删窗加尾轨迹](one-sided-flow.md)，包括同一组 $a,M$ 和整列尾长 $q_j$。取式 (31) 的误差常数 $\mathcal E<1/2$。观察站 $x$ 固定在 $x_1\geq0$ 的半空间，远端为 $y_r=x+re_1$，$r$ 为正整数。记 $g(r)$ 为未改三维最近邻临界自由态的原轴两点，$F_j$ 为做完前 $j$ 步后两枚原自旋的自由两点，写

$$
b_j(r)=\frac{F_j(x,y_r)}{g(r)}.
$$

每个固定 $j$ 有自己的振幅 $A_j(x)=\lim_{r\to\infty}b_j(r)$。这些振幅趋向同一个 $A_\infty(x)\in[1-\mathcal E,1+\mathcal E]$。当物理距离与已完成层数一起趋于无穷，$b_j(r)$ 沿任意这样的取法都趋于 $A_\infty(x)$。特别地，每个倍尺比所受的相对改动也趋于零。证明将窗的可和误差与原模型带远端磁源的局部极限结合起来。

## 有限处改键的磁振幅

考虑只在有限处加键或撤键的模型。它相对于原模型的自旋权重可写成 $W(\sigma)=\exp(\sum_{uv}c_{uv}\sigma_u\sigma_v)$，求和有限，$c_{uv}$ 为有符号的改变量。因此 $W>0$ 且只依赖有限个自旋。用 $\langle\cdot\rangle$ 表示原最近邻临界自由态期望。有限盒的重新加权恒等式送至无限体积后给出

$$
\frac{F_W(x,y_r)}{g(r)}
=\frac{\langle\sigma_x\sigma_{y_r} W\rangle}{g(r)\langle W\rangle}.
$$

按有限自旋构形展开 $W=\sum_B c_B\sigma_B$，其中 $\sigma_B=\prod_{v\in B}\sigma_v$。全局翻号对称意味着只需偶数大小的 $B$。对每个 $B$ 选一组固定的有限原最近邻边 $P_B$，使其奇度顶点恰为 $B$，例如把成对的点用格上路径连起，再对边集取对称差。

令 $t=\tanh\beta_c$。在一份带源 $\{x,y_r\}$ 的原模型随机电流中，$\omega$ 表示整数电流取奇数的边集。则

$$
\frac{\langle\sigma_x\sigma_{y_r}\sigma_B\rangle}{g(r)}
=\mathbb E_{\beta_c}^{x y_r}\!\left[t^{\,|P_B|-2|P_B\cap\omega|}\right]. \tag{MA1}
$$

确实，在有限自由盒中，将每条边上同奇偶的电流权求和后，奇边图在给定奇度顶点集的条件下以 $t^{|\omega|}$ 加权。映射 $\omega\mapsto\omega\mathbin{\triangle}P_B$ 将奇度顶点集从 $\{x,y_r\}$ 变为 $\{x,y_r\}\mathbin{\triangle}B$，权重之比正是 (MA1) 中的幂。固定 $r$ 先取盒极限即可。被积函数只看 $P_B$ 上的奇偶，绝对值至多 $t^{-|P_B|}$。[Panis，电流表示及固定有限源的无限体积极限，§2.1](https://arxiv.org/html/2406.15243v2#S2.SS1)

Panis 的定理 3.1 对 $d\geq3$ 的最近邻临界模型适用。取该定理中的一份电流和一对源，固定 $x$，将另一源送至无穷，则每个局部电流事件的概率都有极限。用 $\mathbb E_{\beta_c}^{x\infty}$ 记此极限律的期望。由于 (MA1) 中的函数只有有限种取值，

$$
A_W(x)=\lim_{r\to\infty}\frac{F_W(x,y_r)}{g(r)}
=\frac{1}{\langle W\rangle}\sum_B c_B
\,\mathbb E_{\beta_c}^{x\infty}\!\left[t^{\,|P_B|-2|P_B\cap\omega|}\right]. \tag{MA2}
$$

这里使用的是原临界模型的局部极限，没有对调后模型另设临界性假设。该定理在三维给出定性收敛。[Panis，定理 3.1 及定理 2.5 后的三维说明](https://arxiv.org/html/2406.15243v2#S3.SS1)

## 从有限改键到整条轨迹

先固定层数 $J$。前 $J$ 个窗的中心站数有限，每个中心只撤去有限条原键，每侧新增尾的总强度至多为 $a$。在这 $J$ 步中保留所有撤键，但只添加翼面端点满足 $|v|_\infty\leq L$ 的尾键，所得比值记为 $b_{J,L}(r)$。它对应 (MA2) 的有限 $W$。

令 $E_{J,>L}$ 为省略尾键的对称强度矩阵，$e_{J,>L}=E_{J,>L}\mathbf1$，$\mathbf1$ 是全一列向量。用[背侧磁比较](one-sided-flow.md)中的逐元上界 $\mathcal R$ 及 $\omega_0<1$，插值加回这些尾键时，两点的导数至多为 $[\mathcal R E_{J,>L}\mathcal R]_{x y_r}$。每个翼端和窗中心都在背侧，最右因子至多为 $g(r)/(1-\omega_0)$。左因子各元素至多为 $1/(1-\omega_0)$。所以

$$
\sup_r|b_J(r)-b_{J,L}(r)|
\leq\frac{\sum_z e_{J,>L}(z)}{(1-\omega_0)^2}
\underset{L\to\infty}{\longrightarrow}0 . \tag{MA3}
$$

具体地，令 $R_i=\lceil 2^{i/8}\rceil$ 为窗 $Q_i$ 的半宽，取整数 $L\geq\max_{i<J}R_i$。由 $J_i(u,v)\leq aP_{q_i}(v-u)$ 和乘积几何核的一维尾和，

$$
\sum_z e_{J,>L}(z)
\leq 16a\sum_{i<J}|Q_i|\,\frac{q_i^{\,L-R_i+1}}{1+q_i}.
$$

这里计入两翼及每条键的两个端点。(MA3) 对所有原距一致，$L$ 可依赖于已经固定的尾长和层数。

因此固定 $J$ 时，$b_J$ 是有限改键比值关于 $r$ 的一致极限，$A_J(x)$ 存在，且等于相应 $A_{W_{J,L}}(x)$ 在 $L\to\infty$ 的极限。再由式 (31)，

$$
\sup_{m\geq J}\sup_{r\geq1}|b_m(r)-b_J(r)|
    \leq \mathcal E\,2^{-J/8},\qquad 1-\mathcal E\leq b_m(r)\leq1+\mathcal E . \tag{MA4}
$$

记 $b_\infty$ 为这一致极限。它也等于在一张原格图上作全部规定的加删后得到的自由两点除以 $g(r)$。为见此，在有限盒中，充分远的窗及其相邻翼面都已在盒外，全轨迹限制于是有限前缀。在有限盒上同样用 (31) 的无限格上界控制相对于固定前缀 $J$ 的余量，再送盒趋于无穷。这一论证使用未改无限体积的 $g(r)$ 作上界归一。

由 (MA4)，$|A_\infty(x)-A_J(x)|\leq\mathcal E\,2^{-J/8}$，且 $b_\infty(r)\to A_\infty(x)$。还可对层数一致地写成

$$
\lim_{r\to\infty}\ \sup_{m\in\{0,1,\ldots,\infty\}}
  |b_m(r)-A_m(x)|=0 . \tag{MA5}
$$

先选 $J$ 使 (MA4) 的尾小，再对前 $J$ 层的有限组比值取远距极限即可。若 $m=m(r)\to\infty$，(MA4)–(MA5) 便给出联合极限 $A_\infty(x)$。层数截断有 (MA4) 的显式速率，横向截断有 (MA3) 的尾长依赖。三维原电流的远源极限在这里没有给出原距 $r$ 的收敛速率。各层的 $A_m(x)$ 允许不同，也允许最终振幅恰等于一。

## 倍尺比和累计误差的极限

写 $D_m(r)=F_m(x,y_{2r})/F_m(x,y_r)$，$D(r)=g(2r)/g(r)$。因 $1-\mathcal E>0$，(MA5) 使

$$
\lim_{r\to\infty}\ \sup_m\left|\log\frac{D_m(r)}{D(r)}\right|=0 . \tag{MA6}
$$

原倍尺比本身可以随尺度变化。(MA6) 表明窗造成的相对改动逐项趋于零，对在各距离选择哪一层一致。

固定 $r_j=2^j$，令 $u_j(r)=\log b_j(r)$，$\delta_j(r)=u_{j+1}(r)-u_j(r)$。式 (31) 与 (MA4) 保证 $\sum_j 2^{j/8}\sup_r|\delta_j(r)|\leq\mathcal E/(1-\mathcal E)$。按式 (27) 望远镜求和，得到

$$
\lim_{N\to\infty}\sum_{j=0}^{N-1}\log\frac{D_j(2^j)}{D(2^j)}
=\log A_\infty(x)-\sum_{j=0}^{\infty}\delta_j(2^{j+1}). \tag{MA7}
$$

右侧换模项的级数绝对收敛，左侧原尺度的有符号部分和因而具有有限极限。没有由此估计左侧逐项绝对值之和。窗对原场的最终影响落实到一个有限正振幅上。若调后倍尺比有稳定的指数余量，仍需给出与原临界体涨落有关的下界。
