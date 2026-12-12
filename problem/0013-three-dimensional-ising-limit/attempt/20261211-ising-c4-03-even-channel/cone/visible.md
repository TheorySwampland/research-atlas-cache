# 单方向表示的正规区域及可见部分

ising-max-03，Lacia。使用[单端正谱 (1)–(5)](forward.md)、[两端测量 (1)–(4)](channel.md)、[三角选择 (3)–(5)](number.md)与 07 [两盘外部及不可约性][outside]和[物理非真空无零壳][mass]的逐条候选前件。记 $\pi_1$ 为 $\pi$ 在 $\mathcal K_1$ 上的限制，$S[K]$ 表弧 $I$ 内恰有一方向、该方向在闭子弧 $K$ 中，其余方向任意。所有 $\mathcal M(O)$ 由内部紧菱形生成。

## 正规区域

设 $K$ 非退化，包含于 $I$，记
$$
   \mathcal K(K)=\overline{\pi(\mathfrak A)V S[K]\mathcal H},\qquad
   Z_K=\text{这份子表示在 }\pi_1(\mathfrak A)''
                         \text{ 中的中心支撑}.
$$
取 $O(K)=\{x:\ell_x>0\text{ 于 }K\}$。则
$$
   \boxed{\quad
    Z_K\pi_1\text{ 限于 }x+O(K)\text{ 内的准局域代数时，
      相对真空正规，任意固定 }x .
       \quad}                                                       \tag{1}
$$
这比单枚有界菱形正规多出无穷区的控制。$K$ 越小，$O(K)$ 越大，但这里的 $Z_K$ 也随之缩小。

先证 $\mathcal T_K$ 在 $\mathfrak A(O(K))$ 的正规延拓。记 $P_K$ 为角能量全在 $K$ 的投影。按[角区 (1)](sky.md)，$P_K=[\mathcal M(O(K))'\Omega]$，这是 $\mathcal M(O(K))$ 的真空支撑。且
$$
             \mathcal B(K)|_{P_K}
                     = P_K\mathcal M(O(K))P_K|_{P_K}.                \tag{2}
$$
确实 $\mathcal R(K)|_E\subset N'$ 以 $P_K\mathcal H$ 为真空循环子空间。它由保持态的条件期望得到，故此循环空间的模共轭为 $J_+$ 的限制。也可直接证图等式，把 $N'$ 图核心的两槽投到 $P_K$ 后正好是该期望给出的核心，$P_K$ 约化原模数据。由 $\mathcal R(K)=\mathcal M(O(K))'$，在 $P_K$ 上取对易得 (2)。左侧限制为忠实正规同构，因 $\Omega$ 对 $N$ 分离。

任意来自 $O(K)$ 有界紧片的 $A$，$\mathcal T_K(A)$ 在 $\mathcal B(K)$ 中。后一从属由[窄角 (3)](lower.md)及与外部角平移对易给出。且在 $P_K$ 上它等于 $P_K A P_K$。由 (2) 的逆同构即得整份正规延拓。这里没有把整份 $\mathcal K_1$ 的表示当成真空放大。

对 $v=S[K]v$ 考虑 $\pi(B)Vv$，$B$ 为任意紧局域元。将 $B$ 和整个 $x+O(K)$ 同移入 $O(K)$，只需一枚固定未来平移。$\widetilde U$ 按 (1) 移动此波并保留 $S[K]$ 条件。对移动后任意 $A\in\mathfrak A(O(K))$，计算
$$
         \langle v,\mathcal T_I(B^* A B)v\rangle
                     =\langle v,\mathcal T_K(B^* A B)v\rangle .
$$
这是[窄角压缩 (2)](lower.md)。右边正规，有限和及稠密性给 $\mathcal K(K)$ 上正规。对中心支撑，可将 $\mathcal K(K)$ 用全局表示的交换子中部分等距移到各等价副本，再取直和。具体对投到 $\mathcal K(K)$ 的投影 $P\in\pi_1(\mathfrak A)'$，可取极大族具有两两正交末投影、初投影在 $P$ 内的交换子部分等距。其末投影之和恰为 $Z_K$，否则正交剩余与 $P$ 间有非零交换子角，取极分解即可增大。这样得到 (1)。投影 $Z_K$ 和 $\mathcal K(K)$ 也由 $U_1$ 保持。

## 真空重数与隐藏动量

记 $Z_0$ 是真空表示的最大重数部分（容许零），$Z_{\rm s}=1-Z_0$。二者均在表示中心且与 $U_1$ 对易。若 $Z_0=1$，则
$$
 \boxed{\qquad
     S\mathcal T_I(A)S=\omega(A) S\qquad(A\in\mathfrak A).
      \qquad}                                                       \tag{3}
$$
反之 (3) 直接给 $Z_0=1$。若存在一枚圆盘使整个外部在此表示中正规，则由 07 两盘外部也得 (3)。

确实真空放大上 $U_1(x)$ 等于真实平移张一份交换子平移。后者在真空张重数上已有闭前向谱，由[单端正谱 (2)](forward.md)。因此两份相加得到非零零质量时，物理动量只能为零，因物理非真空无零质量。所有 $Z_0 VS$ 向量都在真空张重数内。反向由 (3)，
$$
             \pi_1(A)Vv\longmapsto A\Omega\otimes v,
                          \qquad v=Sv
$$
在 $\mathcal K_1$ 上定义到完整张量积 $\mathcal H\otimes S\mathcal H$ 的酉，$U_1$ 的第二份因子就是 $e^{ix\cdot p_I}$。第一份没有非真空零质量谱。特别如果天球上恰两方向的投影为零，则按三角选择 (4) 直接有 (3)，但这里仍不能排除表示中的非真空交换子动量。

## 局域测量能见时至少两条角区重叠

若 $Z_{\rm s}\ne0$，则存在两枚有正角距的小闭弧 $K,L$，任意给定的正长度上限都能满足，使
$$
           \boxed{\qquad Z_{\rm s}Z_K Z_L\ne0 .\qquad}               \tag{4}
$$
而且可在同两弧取 $v=S[K]v,w=S[L]w$ 和紧局域 $A$，使
$$
       \langle v,\mathcal T_I(A)w\rangle\ne0,\qquad
          Q_{KL} A\Omega\ne0,                                      \tag{5}
$$
其中 $Q_{KL}$ 要求天球能量恰有两个方向，$K,L$ 各一。因此该端在任意固定局域测量下能见的非平凡响应，必有两个互隔角区的真空对产生。

为证，若所有异格矩阵元都零，按[单端正谱 (5)](forward.md)取 $s=0$、第一枚算子为一，得到 (3)。故有两隔开闭弧使 (5) 第一式成立。具体在任意充分细的固定表选两个不同格，向内缩去分界点附近，波误差任意小。由[三角选择末节](number.md#两个不同角区)得第二式，先把 $A$ 移入 $M$，再用协变性移回。两弧对 $\mathcal K(K),\mathcal K(L)$ 的真空重数部分的交叉矩阵元为零。因为该部分上的 $Z_0 Vv,Z_0 Vw$ 均在真空张重数内，且按 $U_1$ 的真实动量方向正交。故第一式来自 $Z_{\rm s}$，这已迫使 (4)。

**边界。** 同一非真空中心部分在两枚 $O(K),O(L)$ 及各自任意平移上均正规。没有将其升级为整个外部正规。即使 $\mathcal R(K)$ 和 $\mathcal R(L)$ 已分裂，两份延拓在 $\mathcal M(O(K))\cap\mathcal M(O(L))$ 上是否相容仍须证明。仅有它们在 $\mathcal M(O(K\cup L))$ 上相容不够。

[outside]: ../../20261211-ising-c4-07-radial-comparison/massless/exterior.md
[mass]: ../../20261211-ising-c4-07-radial-comparison/massless/energy.md
