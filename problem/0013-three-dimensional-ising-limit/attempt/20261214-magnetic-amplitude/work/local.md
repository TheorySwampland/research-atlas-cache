# 固定一个罕见整数时整块自旋的条件律

用[复压强 (1)–(4)](bulk.md)与[全频率上盖 (1)–(3)](box-wave.md)的符号及候选输入。$r\to\infty,\ L/r\to\infty,\ hT_r\to s\in(0,\infty)$。仍取临界无限自由态，只在 $\Lambda_L$ 内施加 $h$，记为 $\mathbb P_h$。$S_L$ 是盒内总磁化，$\mu=E_h S_L,\ V=\operatorname{Var}_h S_L$。

## 结论

令 $\mathcal A_L$ 为有界数目个直径 $o(L)$ 的格点集上的全部自旋资料。各集合可随 $L$ 移动、相交或在盒外，直径可远大于 $r$。令 $\varphi$ 为标准正态密度，$\Delta_2$ 为步长二的向前差。对任一固定非负整数 $k$，
$$
    \boxed{\displaystyle
      \sup_{F,j}\left|
        (\sqrt V/2)^{k+1}\Delta_2^k E_h[F\mathbf1_{S_L=j}]
        -(E_h F)\varphi^{(k)}((j-\mu)/\sqrt V)
                      \right|\longrightarrow0.}                    \tag{1}
$$
这里 $|F|\le1$ 只读 $\mathcal A_L$，取所有 $j\equiv L^3\bmod 2$。差分时用同一份 $F$。因此只要 $|j-\mu|\le C\sqrt V$，有
$$
    \boxed{\quad
    \left\|\mathcal L_0(\mathcal A_L\mid S_L=j)
                -\mathcal L_h(\mathcal A_L)\right\|_{\rm TV}\to0 .
           \quad}                                                   \tag{2}
$$
这是整个格点表的比较，无需先取固定个平均。它允许记录稀有事件，但不保证对每一项小概率都有相对精度。

## 真实小倾斜

对任一固定实 $z$，令 $h'=h+z/\sqrt V$，正且 $h'/h\to1$。有
$$
             \left\|\mathcal L_{h'}(\mathcal A_L)
                   -\mathcal L_h(\mathcal A_L)\right\|_{\rm TV}
                                                          \to0 .   \tag{3}
$$
取 $D$ 满足所有直径加一均为 $o(D)$ 且 $D=o(L)$，令 $U$ 为各格点集的 $D$ 邻域之并与 $\Lambda_L$ 的交。先只改 $U$。全程的背景场 $v$ 在盒中介于 $h/2$ 和 $2h$。对每一站用 GHS 于 $m_i(t v)$ 的凹性、非负截断二点及[小盒磁化界](bulk.md#拼接)，得
$$
      \tfrac h2\sum_{j\in\Lambda_L}
                          \operatorname{Cov}_v(\sigma_i,\sigma_j)
          \le \sum_j v_j\operatorname{Cov}_v(\sigma_i,\sigma_j)
          \le m_i(v)\le C g_r .
$$
因此改变 $U$ 内场的相对熵至多
$$
      \frac{C_z}{V}\,|U|\,g_r/h\le C'_z |U|/L^3=o(1)
$$
由对数配分的二阶积分和 $V\asymp K T_r^2$。这一步甚至给两份全格律的总变差趋零。

剩下的差仅在远处。由[实场赔率 (3)][odds]，每一枚小集合与那些远站的联合表相对乘积边际的对数密度为 $o(1)$，包括其余小集合的记录已固定的情形。固定站先删去，保留额外实场，零场接线上盖可恢复原图。条件于远站全部记录后对小集合按次序取条件概率，倍率在联合表上仍是 $1+o(1)$，交叠处略去已读站即可。故远处换任意场只使小集合联合律改变 $o(1)$，得到 (3)。

## 复中心窗与外频带

由倾斜恒等式和 (3)，对所有实 $z$ 有
$$
      E_h[(F-E_hF)\exp\{z(S_L-\mu)/\sqrt V\}]\longrightarrow0
$$
对所述 $F$ 一致。对任意一列 $F$，左边是整函数，[复压强 (4)](bulk.md)在实紧段的上盖保证复紧集上的正规性，故同一结论在每个复紧集上一致。再取失败列就知对 $F$ 仍一致。取 $z=it$，得 (1) 的 Fourier 中心段。

大盒中始终能留出边长 $cL$ 的完整立方与记录支撑不交，$c$ 只须按集合数的上界选。以 $t=\theta\sqrt V$ 用[全频率上盖 (3)](box-wave.md)，$|t|\le\pi\sqrt V/2$。因 $\sqrt V/T_r\asymp\sqrt K$，可用同一可积上盖
$$
       |E_h[F e^{it(S_L-\mu)/\sqrt V}]|
                         \le C\exp(-c\min(t^2,|t|^\zeta)).
$$
高频一段使用 $K^{1-\zeta/2}\ge1$，故允许 $K$ 极慢趋于无穷。乘任何固定幂 $|t|^k$ 后仍可积。用[逐个整数 (4)](box-wave.md)的反演，得到 (1)。对 $k=0$ 同时取 $F$ 与一，再在有界中心区除以正常下界，固定总磁化时倾斜因子为常数，故得 (2)。

## 由局部正场读出条件磁场

对一枚离盒外距离远大于 $r$ 的内区，若记录直径为 $o(L)$ 且它到盒外距离与该直径加一之比趋于无穷，则 (2) 的右边可换作无限格齐次 $h$ 场。证明只需再用一次实场赔率。若取固定数目个 $O(r)$ 小盒且彼此及至大盒外的距离除 $r$ 都趋于无穷，同一比较还给出它们的**乘积律**。按 $r$ 缩放及 $1/g_r$ 的磁单位，采用[正场极限 (2)][field]即可得独立的各份 $Q$ 的常磁源 $s$ 形变。这里先指分布收敛。对有限组磁窗多项式也能送极限，因为 (3) 中不需的一个加强可在 (1) 的反演中直接得到。对 $F\ge0$，用全频率上盖末句保留因子 $E_h F$，则
$$
     E_h[F\mathbf1_{S_L=j}]\le C V^{-1/2} E_h F .
$$
因此中心区内固定 $j$ 的边际密度相对于正场小盒边际有统一上盖，配合小盒次高斯矩即可。

[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[field]: ../../20261212-ising-cft-independent/magnetic.md
