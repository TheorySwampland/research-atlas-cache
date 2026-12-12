# 每个横动量下至多一个慢态，且单磁矩阵元有下界

沿用[升温柱](cylinder.md)与[局部振荡](oscillation.md)的记号。有限周期截面有 $b=Na$，$M=N^2$。$P$ 的本征值写作 $e^{-E}$，同时取横向平移特征标 $p\in (2\pi/b)\mathbb Z^2$，模 $2\pi$。本页将 t16v 的[低动量稿 (4)–(8)](../20261211-tangent-uniqueness/harnack/particle.md)用于升温模型。只需[报告引理](report.md)的逐站正下界版本。

**结论。** 有固定 $\delta,c>0$，任一动量 $p$ 下能量区间
$$
                         [m_b,m_b+\delta/a]
 \tag{1}
$$
的谱投影秩至多一，重数按复数计。若有一枚向量 $W$，按 $\|W\|_v^2=\mathbb E_\pi|W|^2/M=1$ 归一，则
$$
       |\langle \sigma_0,W\rangle_\pi|\ge c g .
 \tag{2}
$$
它翻号奇。没有要求 $p$ 小，也没有断言大 $p$ 时存在这样的向量。

## 主本征函数

先取[柱稿 (3)](cylinder.md#周期尾与零动量)的递增第二本征函数，平均横向平移，不会得到零，因为与总磁化的配对严格正。中心化，按 $\|\varphi\|_v=1$ 归一。此时没有使用第二根的单重性。由[振荡 (1)](oscillation.md)，对每条有序边 $e$，
$$
                   0\le\Delta_e\varphi\le C R_e.
$$
因此 $CP^a M_0-\varphi$ 递增，$M_0=(a^2 g)^{-1}\sum_{i\in\Lambda}\sigma_i$。用 FKG，
$$
       M=\langle\varphi,\varphi\rangle
          \le C\langle\varphi,P^a M_0\rangle
          = \frac{C b^2 e^{-a m_b}}{a^2 g}
                                      \langle\varphi,\sigma_0\rangle .
$$
特别地，$\langle\varphi,\sigma_0\rangle\ge c g$，再用 $a m_b\le C$ 即得[报告 (1)](report.md)。故 $\Delta_e P^{(K+2)a}\varphi\ge c R_e$，也即
$$
                             c R_e\le\Delta_e\varphi\le C R_e .
 \tag{3}
$$

## 由正性排除抵消

对某一固定动量，取至多两个相互正交、$\|\cdot\|_v$ 单位的非常数本征函数，能量介于 $m_b$ 与 $m_b+u/a$，其中 $u$ 固定充分小，先使上端不超过 $5m_b/4$。$W$ 为其单位复线性组合。[振荡 (1)](oscillation.md)和 (3) 给
$$
       H=\max_e \frac{|\Delta_e W|}{\Delta_e\varphi}\le C .
$$
$H\ge c$，因为任意一块的变化可沿两条通向逐点上确界的有序路径比较，$A(W)\le 2H A(\varphi)$，且 $\|W\|_v\le C A(W)$。取相位使取到最大值的边 $e_*$ 上 $\Delta_{e_*}W=H\Delta_{e_*}\varphi$。于是
$$
                 F=H\varphi-\operatorname{Re}W
$$
递增，$A(F)+B(F)\le C$，$\Delta_{e_*}F=0$。

对每一枚组成 $W$ 的本征函数 $W_j$，$|\langle\sigma_i,W_j\rangle|\le Cg$。确实，按相应动量平均层自旋，方差至多 $C a^2 q/b^2$，用[柱零动量 (3)](cylinder.md)在时间零和 Cauchy 即得。对 $a\le s\le2a$，
$$
     \left|\langle\sigma_i,P^s W\rangle
                 - e^{-s m_b}\langle\sigma_i,W\rangle\right|
                                       \le C u g.
$$
若 $|\langle\sigma_0,W\rangle|\le\epsilon g$，由同动量该模值处处相同。固定 $\epsilon$ 足够小，再取 $u$ 小，$F$ 满足[报告 (1)](report.md)，常数只需主方向下界的一半，且与 $u$ 无关。于是 $l=(K+2)a$ 时
$$
           c R_{e_*}\le\Delta_{e_*} P^l F
                     \le C (l/a)u R_{e_*} .
$$
最后一步先减去 $e^{-m_b l}\Delta_{e_*}F=0$，再对每枚本征函数用 $|\Delta_e W_j|\le C R_e$。$R_{e_*}>0$，选定 $K$ 后再取 $u$ 小即矛盾。故 (2) 对这种单位组合都成立。若有两个相互正交的慢态，可选组合使自旋配对为零，这证明了 (1) 的秩界。翻号与所有算子对易，(2) 排除偶号。

## 可传递的归一化

柱上有
$$
 L_{R,b}(n;p)=\frac{u_R^2}{R^2}\sum_{z\in\Lambda}
                        e^{-ip\cdot z}\mathcal G(n,z).
$$
这是正谱矩。若 (1) 内非空，慢态对零时质量的贡献为
$$
           \frac{u_R^2 b^2}{R^2 M}
                         |\langle\sigma_0,W\rangle|^2\ge c'>0.
 \tag{4}
$$
因此若别的可观测量在 (1) 内留有权重，同一动量的单磁谱也必须留有定量权重。这一步允许把所有动量统一处理，无需在柱上先证明色散关系。
