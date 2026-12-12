# 严格降频的磁窗至少去掉一个位置

采用[零面点型 (1)–(5)](../shellflux/point.md)、[负光向转移 (1)、(5)](negative.md)、[零长度排除 (1)](../midpoint/exclude.md)及所列的单枚实际切线候选输入。以下用 t16x [短长度降频 (3)–(4)](../../20261211-ising-kac-fold/mirror/slit.md#两窄窗)的两端窄窗上盖，但保留任意数量的相异位置。本页不要求伸缩测度或自旋联络。

## 结论

记 $p$ 为已经加回外横坐标 $Y$ 的位置概率，$H_g=b p(g)$。$\#p$ 是闭支撑点数，无穷时为 $+\infty$。令 $D=(1+2ab)^{1/2}=(1+M^2+k^2)^{1/2}$。在正紧 $b$ 带上 $D$ 图与普通能量半阶图等价。取 $\widehat l_+$ 支在严格负段的[磁窗](negative.md#结论) $T_l$。若 $n\ge1$ 为整数，$\psi$ 支在正紧 $b$ 带，$\psi\in\operatorname{Dom}D$，则
$$
 \boxed{\quad
     \mathbf1_{\{\#p\le n\}}\psi=\psi
           \quad\Longrightarrow\quad
     \mathbf1_{\{b>0,\ \#p\ge n\}}T_l\psi=0 .
 \quad}                                                             \tag{1}
$$
$T_l\psi$ 为普通向量。特别 $n=2$ 时一切正纵频输出为零，因为 $\#p\le1$ 等价于 $\Lambda=0$。允许真空输出。没有要求点数事件的锐投影保持 $D$ 图，也不声称恰好删去单个完整原子的谱算子等式。

## 一枚固定磁点

取输入 $\psi$ 和输出测试 $\xi$ 都在 $D$ 图内，分别支在 $b\in[b_2,b_3]$ 和 $b\in[b_0,b_1]$，
$$
                        0<b_0\le b_1<b_2\le b_3 .
$$
设 $g_1,\ldots,g_n$ 是取值在 $[0,1]$ 的光滑紧支窗，支撑两两不交。令 $P=\prod_{j=1}^n H_{g_j}$。对点 $\phi_y(v)=\phi(0,v,y)$ 及满足 (1) 前件的 $\psi$，将证明
$$
                         \langle P\xi,\phi_y(v)\psi\rangle=0
                                       \qquad(y,v\in\mathbb R).      \tag{2}
$$
点型均按能量半阶图的连续配对。每个 $H_{g_j}$ 在 $b$ 紧带上保持该图。

取 $0<r<1$，$\chi_r(x)=\chi((x-y)/r)$，其中 $0\le\chi\le1$ 光滑，在 $[-1,1]$ 恒一，支在 $(-2,2)$ 内。另取 $\widetilde\chi_r$ 是相同中心、半径 $3r$ 的平顶窗，在 $\chi_r$ 的支撑上恒一。写
$$
       L_r=b-H_{\chi_r},\qquad
       P_r=\prod_{j=1}^n H_{g_j(1-\widetilde\chi_r)} .
$$
因 $1-\chi_r$ 和每个 $g_j(1-\widetilde\chi_r)$ 在 $y$ 取零，点型共轭给这些荷的酉群与 $\phi_y(v)$ 交换。即在所用两份 $b$ 带上可以把它们的光滑截断跨槽移过磁点。具体先用实参数共轭，酉群的 $D$ 图代价至多关于参数线性增长，按实线 Fourier 积分即可；若使用荷本身，先在两带上取数值恒等的光滑紧支函数。两个谱带不变。

取实 $S\in C_c^\infty(\mathbb R)$ 在 $[0,b_1]$ 为一，在 $[(b_1+b_2)/2,\infty)$ 为零。$S(L_r)$ 在输出带上恒一，于是
$$
  \begin{aligned}
    \langle P\xi,\phi_y(v)\psi\rangle
             &=\langle P\xi,\phi_y(v)S(L_r)\psi\rangle ,\\
    \langle P_r\xi,\phi_y(v)S(L_r)\psi\rangle
             &=\langle \xi,\phi_y(v) P_r S(L_r)\psi\rangle=0 .
  \end{aligned}                                                       \tag{3}
$$
最后一步只用普通交换谱。$S(L_r)\psi$ 的支撑有 $p(\chi_r)\ge (b_2-b_1)/(2b_3)>0$。若 $P_r$ 也不为零，则在 $\chi_r$ 支撑之外另有 $n$ 个不同位置，因为每份 $g_j(1-\widetilde\chi_r)$ 非负、读数为正且支撑两两不交。这与 $\#p\le n$ 矛盾。式 (3) 对每个 $r$ 都是精确消失。

## 两槽的窄窗价格

令 $u_r=S(L_r)\psi,\ w_r=(P-P_r)\xi$。有一致上盖
$$
  \boxed{\quad
      \|u_r\|+r\|D u_r\|\le C\sqrt r\,\|D\psi\|,\qquad
      \|w_r\|+r\|D w_r\|\le C\sqrt r\,\|D\xi\|.
  \quad}                                                             \tag{4}
$$
先对任一 $\omega$ 在相同正紧 $b$ 带上，$q_r$ 支在 $y$ 的 $O(r)$ 邻域，$|q_r|\le C, |q_r'|\le C/r$。有
$$
       \|p(|q_r|)^{1/2}\omega\|
             +r\|p(|q_r'|^2)^{1/2}\omega\|
                              \le C'\sqrt r\,\|D\omega\| .
$$
在 $Y$ 上逐内部谱点使用一维 Sobolev 控制平方上确界，再用 $\int p(g)dY=\int g$ 和 $D^2\ge1+k^2$。对 $S(L_r)$ 的普通范数使用上一段的正读数下界。$D$ 图用[剖面型](../../20261211-ising-c4-02-entropy/review/internal.md#有界剖面)加回 $-\partial_Y^2$ 后的
$$
       \|D e^{itH_g}\omega\|\le
           \|D\omega\|+|t|\,\|b\,p(|g'|^2)^{1/2}\omega\| .
$$
对 $S$ 作 Fourier 积分即得输入估计。

对 $P-P_r$，直接展开乘积差。每项至少有一个 $H_{g_j\widetilde\chi_r}$，故普通范数满足同一上盖。每个因子的导数都是一致有界函数加支在 $y$ 的 $O(r)$ 邻域、上界为 $C/r$ 的函数。对这些因子的乘积在其共同有界值域上作一次光滑截断，用联合 Fourier 积分和上一条酉群估计，$D$ 图至多支付 $C r^{-1/2}\|D\xi\|$。注意这份联合估计只在原 $\xi$ 上计算梯度，也可用有界乘子对公共梯度平方的链式。证得 (4)。

从 (3) 只剩 $\langle w_r,\phi_y(v)u_r\rangle$。令 $D\le r^{-1}$ 为第一段，随后按 $D\asymp 2^j/r$ 分段。每槽普通范数由 (4) 有 $C\sqrt r\,2^{-j}$ 代价，第一段取 $j=0$。共同 $b$ 带的[点型 (3)](../shellflux/point.md)在两段间至多付 $C r^{-\beta}2^{\beta\max(j,j')}$，故
$$
          |\langle P\xi,\phi_y(v)\psi\rangle|
                 \le C r^{1-\beta}\|D\xi\|\|D\psi\| .
$$
这里用 $\beta<1$，送 $r\downarrow0$ 得 (2)。两槽窄化缺一不可。只在输入端强制出现原子不能直接令配对消失。

## 从点型到普通输出

对 $T_l$，先把两个 $b$ 带按比严格降量更小的固定宽度分成有限个小段。按纵向转移支撑，所有可能保留的段对都有上述严格间距；对每个正输出内紧带单独使用即可。输入带分割与 $D$ 和 $\#p$ 的投影交换。积分 (2) 并对各段求和，利用[普通输出 (1)](negative.md#结论)，得在 $b>0$ 上
$$
                       P T_l\psi=0 .
$$
输出测试的一阶图在正紧带内稠密，$P$ 在此带是有界乘子。取可数份支撑两两分离的非负窗组，足以检测任意 $n$ 个不同支撑点。穷尽 $b>0$ 后即得 (1)。
