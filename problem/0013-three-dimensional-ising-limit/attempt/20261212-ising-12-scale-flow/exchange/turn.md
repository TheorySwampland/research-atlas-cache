# 大零旋转搬运后的模共轭

Lacia，ising-12。固定题定实际磁切线，采用[两份截锥 (1)–(5)](../strip.md)、06 [实交 (1)](../../20261211-c4-06-exterior-response/disk/intersection.md)及 [Hardy 图 (1)–(5)](../../20261211-c4-06-exterior-response/disk/hardy.md)、[近向公共倍数 (1)](../cone/multiple.md)、[归一化边界 (1)–(6)](boundary.md)和各自的上游。仍允许开盘或外正则盘。

## 任意有界光荷系数

取 $g_R\in SO_0(1,2)$，酉实现为 $V(g_R)$。这里 $V$ 与[固定磁波导数](../speed.md)的记号分开。对 $n_\pm=(1,\pm1,0)$ 写

$$
      g_R n_j=2R a_{j,R}m_{j,R},\qquad m_{j,R}^0=1,\quad
                a_{j,R}\to a_j\in[0,\infty),\qquad j=+,- .
$$

对 $a_j>0$ 的项设 $m_{j,R}\to n$。若两项都正，极限自动共向，因为
$4R^2 a_{+,R}a_{-,R}(m_{+,R}\cdot m_{-,R})=2$。若两项都零，任取 $n$。记

$$
       U_R^g(z)=V(g_R)U_{W,D_R}(z)V(g_R)^* .
$$

则在整个闭带局部一致强收敛，伴随也成立，

$$
    \boxed{\quad U_R^g(z)\longrightarrow
       \exp\{i[a_+(e^{-z}-1)-a_-(e^z-1)]Q_n\} .\quad}               \tag{1}
$$

特别地在下边中点 $z=-i\pi$，

$$
       V(g_R)J_WJ_{D_R}V(g_R)^*
                       \longrightarrow e^{2i(a_--a_+)Q_n}.
                                                                    \tag{2}
$$

左边的两份 $J$ 为反酉模共轭。等式 $U_{W,D}(-i\pi)=J_WJ_D$ 由 $S_D\subset S_W$ 在 $\Delta_D^{1/2}$ 的稠密像上先证。

## 一份因子趋零时的交

为用归一化边界稿，只需证对每个固定 $\lambda\ge1$，下列两份像之交的投影强趋 (1) 右侧以 $\lambda a_j$ 替代 $a_j$ 的乘法像投影，

$$
      e^{i\lambda e^{-z} a_{+,R}Q_{m_{+,R}}}\mathscr H,
               \qquad e^{-i\lambda e^z a_{-,R}Q_{m_{-,R}}}\mathscr H .
$$

这里加强系数对应 $R/\lambda$ 的盘，仍用同一枚 $g_R$。故[归一化边界 (3)](boundary.md#留出实平移余量)的开盘夹逼和实平移平滑完全适用。

两极限系数都正时，将 $z$ 实平移 $\tfrac12\log(a_+/a_-)$，便归为系数同趋 $\lambda\sqrt{a_+a_-}$ 的近向公共倍数。右常值相位不影响像。以下设至少一份极限系数为零，取任一子列再令两方向均收敛。强极限的上侧由单份正系数的像给出，两系数皆零则用全部 Hardy 空间。若两方向仍同向，对系数各加一固定 $\epsilon>0$ 得下侧逼近，先用上述正系数情形再令 $\epsilon\downarrow0$。

若两极限方向不同，写 $\delta_R=m_{+,R}\cdot m_{-,R}\to\delta>0$。取收敛的 Lorentz 标架 $h_R$，其前两列为
$(m_{+,R}+m_{-,R})/\sqrt{2\delta_R}$ 及
$(m_{+,R}-m_{-,R})/\sqrt{2\delta_R}$，第三列由定向唯一确定。于是
$h_R n_j=\sqrt{2/\delta_R}\,m_{j,R}$。撤去 $V(h_R)$ 后，只须处理固定的相反方向 $n_\pm$ 和系数 $b_{j,R}\to b_j=\lambda a_j\sqrt{\delta/2}$。

例如 $b_-=0$。固定 $c>b_+$ 和 $e>0$，将两份系数加强为 $c,e$，给出下侧。固定 $c$ 后令 $e\downarrow0$，有

$$
      \overline{\bigcup_{e>0}
                \big(K(W_c^+)\cap K(W_e^-)\big)}=K(W_c^+).          \tag{3}
$$

确实 $W_e^-\uparrow W$，故每个紧含 $W_c^+$ 的小菱形及其有限表最终均在两份区内。用内菱形生成和强星逼近即可。由 06 图酉，(3) 也给 Hardy 交投影递增强收敛至第一份投影。具体地，共同 Tomita 算子的图中，实部和虚部可按 (3) 分别逼近，任一正权的图范数等价。逐频率作单调投影极限再按平方范数支配即可。最后 $c\downarrow b_+$ 用单因子强连续性。此证也含两份皆零。反向同理。各步的二次型夹逼极限为投影，故为强收敛。由此得 (1)–(2)。

## 零旋转与两个临界角

令 $N$ 为[图核导数稿 (4)](jet.md#缩放的模谱)的零旋转生成元。用 $SL_2$ 标架表示 $\left(\begin{smallmatrix}t+y&x\\x&t-y\end{smallmatrix}\right)$，$e^{iuN}$ 的实矩阵为 $\left(\begin{smallmatrix}1&u/2\\0&1\end{smallmatrix}\right)$。置

$$
        C_R=L_R J_WJ_{D_R} L_R^*,\qquad
                       V(g_R)=e^{-i\tau RN}L_R .
$$

光矢量 $n_j$ 的秩一分解列 $(1,j)^T$ 先推进再作零旋转后恰为
$(\sqrt R(1-j\tau/2),j/\sqrt R)^T$。所以

$$
      a_{j,R}=\frac{(1-j\tau/2)^2+R^{-2}}4 .
$$

对任意实 $\tau_R\to\tau$，所有极限系数为正的项均趋正 $y$ 向。$\tau=\pm2$ 时另一项允许以任意速率趋零，方向无须受控。因此 (1) 在 $\tau$ 紧段上一致，特别有

$$
     \boxed{\qquad
            e^{-i\tau RN} C_R e^{i\tau RN}
                 \longrightarrow e^{i\tau Q_y}
          \quad\text{对实 }\tau\text{ 局部一致强收敛。}\qquad}       \tag{4}
$$

虽然 $C_R\to1$ 强收敛，上述移动向量在下边留下整份 $Q_y$。因 $C_R^*\to1$，也可将左边换成
$e^{-i\tau RN} e^{i\tau R C_RNC_R^*}$。此处未交换极限与无界生成元的差。

## 对固定磁波的实模时间导数

对 (1) 的任意情形，在前管紧集的固定单磁波 $h=\Psi(Z)$ 上，还有

$$
   \boxed{\quad
     V(g_R)(K_W-K_{D_R})V(g_R)^* h
                           \longrightarrow (a_++a_-)Q_n h .
     \quad}                                                        \tag{5}
$$

确实在[固定磁波导数 (3)](../speed.md#在条带外侧也保留参数)中将 $D_j$ 换成 $a_{j,R}D(m_{j,R})$。两份正矩阵一致有界且趋于 $a_j D(n)$，即使消失的一侧方向不收敛也一样。复参数余量及加强交仍成立，故可在上边对伴随向量按模时间求任意固定阶导数，(5) 为零时的一阶式。对 (4) 的标架，右侧为 $(1+\tau^2/4)Q_y h/2$。此结论只涉及实模时间微分，未对移动角参数 $\tau$ 微分。
