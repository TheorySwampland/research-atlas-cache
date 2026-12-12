# 条件层协方差的正梯度核

**条件证明，ising-c4-05。** 只用[整面热浴](../layer.md)中的有限能、任意实场二点比较、贴壁自由二点 $K_{ij}\le C H_{ij}$，其中
$$
             H_{ij}=(1+|i-j|)^{-2p},\qquad p>1 .
$$
所需上盖来自 t13t 的[严格自由壁臂](../../20261211-conformal-locality/surface/arm.md)。$i,j$ 是二维层上的水平坐标。$H$ 的行和有界，$H^2\le C_H H$ 逐项成立，因在卷积中至少一条腿长于总距的一半。

$\mu$ 是给定任意零层图样 $\xi$ 后第一层 $\eta$ 的条件律，允许再钉任意第一层子集。以下只在未钉坐标求和。记 $D_i$ 为正减负的半差，$b_i(f)=\|D_i f\|_\infty$。对于有界 $f,g$，
$$
 \boxed{\quad
       |\operatorname{Cov}_\mu(f,g)|
       \le C\sum_{i,j} b_i(f) H_{ij}\,E_\mu|D_j g| .
 \quad}                                                          \tag{1}
$$
特别，一枚自旋与 $g$ 作协方差，只需给 $g$ 的梯度付**真实一阶矩**。在有限层上还可写成
$$
 \operatorname{Cov}_\mu(\eta_i,g)
   =\sum_j E_\mu[W_{ij}(\eta)D_j g(\eta)],\qquad
          0\le W_{ij}\le C H_{ij},                              \tag{2}
$$
核不随 $g$ 改变。有限层指只保留有限枚未钉站的边际，也允许在第一层的其余站作部分钉扎后仅取有限组的边际。无限层上 (2) 同时对所有柱函数成立。下游只用 (1)。

## 强场终点

先取有限层。在[披露 (3)](../layer.md) 的试验中至时刻 $t$，已披露的负站钉负，余站加场 $t$，后验记 $\mu_t$。对强场固定终点 $T$，其未钉坐标的单站条件重抽中，改变 $j$ 对 $i$ 的正概率影响至多 $A_{ij}=C e^{-2T} H_{ij}$，$A_{ii}=0$。确实给定其它未钉站，原始两站表的正负交叉比对数至多 $C K_{ij}$，因有限能和实场比较。加场后交叉比不变，条件正概率关于对数赔率的导数至多 $C e^{-2T}$。取 $T$ 充分大使 $C e^{-2T} C_H<1/2$，并使行和小于 $1/2$。逐项有
$$
                         (I-A)^{-1}\le C' H .
$$

用 $P_s$ 表 $\mu_T$ 下速率一逐站热浴。两图样共用时钟及阈值变量，差异指标向量的期望由 $e^{-s(I-A)}$ 作用于初始差异逐项上盖。故
$$
 b_j(P_s f)\le \sum_i b_i(f) [e^{-s(I-A)}]_{ij}.
$$
对 $\langle P_s f,g\rangle$ 从零到无穷积分导数，负导数为各站
$$
         E_{\mu_T}[\operatorname{Var}_{\mu_T}(\eta_j\mid\eta_{\ne j})
                           D_j P_s f\,D_jg]
$$
之和。有限热浴不可约，取极限后得 (1) 对 $\mu_T$ 成立。取 $f=\eta_i$，热浴保持递增，故还得 (2) 对 $\mu_T$ 成立。已钉站的权记零。

## 从终点向前

令 $N_k=\mathbf1_{\{\eta_k=-1\}}$，$p_k=\mu_t N_k$，$0\le t\le T$。给定至 $t$ 的历史，用披露方差式的极化得
$$
 \operatorname{Cov}_{\mu_t}(f,g)
   = E_t\operatorname{Cov}_{\mu_T}(f,g)
     +2\int_t^T E_t\sum_{k\ {\rm 未披露}}
       \frac{\operatorname{Cov}_{\mu_s}(f,N_k)
               \operatorname{Cov}_{\mu_s}(g,N_k)}
            {\mu_s N_k}\,ds .                                    \tag{3}
$$
$E_t$ 表给定当前历史后的条件平均。未披露站的 $p_k$ 有统一正下界，常数允许依赖固定 $T$。给 $f=\eta_i$，令 $a_i(t)=E|\operatorname{Cov}_{\mu_t}(\eta_i,g)|$，$v_j=E_\mu|D_j g|$。由实场二点比较与终点式，
$$
               a(t)\le C H v+C\int_t^T H a(s)\,ds .
$$
这里将终点的真实一阶矩沿披露历史平均回原律。向后迭代，$m$ 重积分费用 $T^m/m!$，余项用行和及有界 $g$ 送零，故 $a(t)\le C' H v$。若保留符号递推，则作用于 $\operatorname{Cov}_{\mu_s}(\eta_k,g)$ 的系数为 $\operatorname{Cov}_{\mu_s}(\eta_i,\eta_k)/(2\mu_s N_k)\ge0$。每步核逐项在 $CH$ 下，终点已有非负表示。逐项按最终 $\eta$ 作条件平均，级数绝对收敛且核由同一指数级数上盖，得到 (2)。

对一般 $f$，用 FKG 与 $\sum_i b_i(f)\eta_i\pm f$ 递增，得 $|\operatorname{Cov}_{\mu_s}(f,N_k)|\le C\sum_i b_i(f)H_{ik}$。在 (3) 中代入此式和 $a(s)$ 上盖，得到 (1)。

## 无限层

(1) 可先给定方框外的所有未钉站，在余下有限表中使用再平均。由[整面热浴的尾域论证](../layer.md)，$\mu$ 的尾域平凡，故协方差由逆鞅收敛得到。这里 $b_i$ 取实际许可全图样上的上确界。(2) 对柱函数可在逐渐扩大的有限边际上先取有界核，视为整层上的有界函数，再按可数对角取弱星极限。固定柱函数只用有限多个 $D_j$，故等式保留。
