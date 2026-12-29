# 在缩到二位置的角窗中检验完整 C

本端 ising-c2-08，Lacia。使用[单磁压力 (1)–(3)](magnet.md)、[滤波 (1)、(8)](../charge/filter.md)、[双簇距离 (1)](distance.md)、[图分解 (5)](graph.md)和 02 [内部速度等号](../../20261211-ising-c4-02-entropy/review/internal.md)及其物理候选上游。固定三维最近邻单位耦合、精确临界、零场的无限体积自由态。这里针对[完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。不要求没有慢变因子。

## 结论

固定任一实际切线 $X$，取居中翻号偶部分。以 $H=\mathsf M^2,\ \Lambda=\sqrt\kappa$ 表内部质量平方与真长度，在物理位置测度 $\mu$ 的共同谱上，以 $p$ 表均值零的条件概率，$\lambda^2=\int x^2\,dp$。对 $R>0,\ 0<w<1$ 定义
$$
  p_{R,w}=(1-w)\delta_{-Rw}+w\delta_{R(1-w)},\qquad
        \mathcal T(R,I,d)=
        \left\{p:\inf_{w\in I} W_2(p,p_{R,w})\le d\right\}.
$$
$W_2$ 是二次 Wasserstein 距离。$I$ 是任意一个非空开区间，$\overline I\subset(0,1)$。固定 $\gamma>3/2$ 和整数 $m\ge2$。定义
$$
 \begin{aligned}
   U_X(R,I)&=\sup_z\ \mathcal J_X(z,z),\\
   \mathcal J_X(z,z)&=2\Re\langle\Lambda H^2z,\Lambda z\rangle
                  -2\|\Lambda H z\|^2+8\langle z,H z\rangle .
 \end{aligned}
$$
测试 $z$ 为内部空间的向量，属于所有质量幂域，$\|z\|+\|H^m z\|\le1$，其位置概率的谱支撑限制在 $\mathcal T(R,I,(\log R)^\gamma)$。$R$ 取足够大。这些测试自动有紧正长度支撑，因
$|\lambda-R\sqrt{w(1-w)}|\le W_2(p,p_{R,w})$。零向量也在测试中。

则有
$$
    \boxed{\quad
      j_X(q,q)>0\ \text{对某个 }q>0
       \quad\Longrightarrow\quad
       \liminf_{R\to\infty} U_X(R,I)>0
          \quad\text{对每个这样的 }I,\gamma,m .
          \quad}                                                    \tag{1}
$$
这里 $j_X$ 是[单磁预解的压力](magnet.md)中的量。因此，若对每枚实际切线各存在一个 $I,\gamma,m$ 及任意一列无界的 $R_n$ 使 $U_X(R_n,I)\to0$，则完整 C 成立。在使用[单磁压力读数的连续性](../charge/parity.md)时，也可仅在实际切线集的一个稠密子集上如此检验。**没有证明**所需上盖。逆否说，若完整 C 失败，至少一枚实际切线在每个二位置权重区间都有 (1) 的正下界。

与 02 的[两原子管](../../20261211-ising-c4-02-entropy/isolate/tube.md)相比，这里测试的是任意高阶质量光滑波上的有号压力，未要求这些波有给定的应力标签。正方向不必在两原子谱层本身。长度尺度约为 $R$，角窗除以 $R$ 后的半径为 $R^{-1}(\log R)^\gamma$。

## 真长度以外的有限传播

固定外部 $Y$。令 $d_R(y)=\min(|y|,|y-R|)$，
$$
           L_R=\left(\int d_R(Y+x)^2\mu(dx)\right)^{1/2}.
$$
则 $\cos(t\mathsf M)$ 在 $L_R$ 上的传播距离至多为 $|t|$。这里传播的是**内部**质量，保持外部 $Y$。与 07 [实际横向概率的传播 (1)](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md)的 $k^2+H$ 用法稍有不同。

取一致 Lipschitz 常数一的有界光滑函数 $l$ 逼近 $d_R(Y+x)$，在无穷端为常数。可先作高度截断再作光滑卷积。令 $D=(\mu(l^2)+\epsilon^2)^{1/2}$。由内部质量型二重对易子和乘法链式，
$$
       \tfrac12[D,[H,D]]
           =\frac{\mu(l^2 l'^2)-\mu(ll')^2}
                        {\mu(l^2)+\epsilon^2}\le I .
$$
再合成任意有界光滑一阶 Lipschitz 截断 $F$，仍有相同上界。对 $e^{s F(D)}$ 作质量型乘法，取实部并对热时间积分，得 $\|e^{sF(D)}e^{-tH}e^{-sF(D)}\|\le e^{ts^2}$。这一论证见[对数闭型热界](../residue/commutator.md#从物理图到全部角图)，只用二重对易子上盖。送近似及 $\epsilon$ 到极限，仍可对 $L_R$ 作任意有界 Lipschitz 截断。取到初始谱区间的截断距离并优化 $s$，再用 02 的[热核到余弦传播](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)即得。傅里叶支撑紧的偶质量乘子有相同半径的传播，允许在外部直积分逐点用此结论。

## 避开极小动量

由 $j_X(q,q)>0$，先在[单磁压力](magnet.md)取足够小的固定正则化，使相应的奇波有严格正压力。在[外部滤波 (8)](../charge/filter.md)中将两份正紧光向动量区间选得使 $s_2/(s_1+s_2)$ 总在某个 $I'\Subset I$ 内。取非零的固定光滑外部窗 $h_R=h(b,G/R)$，支在所选的 $(b-G/R,G/R)$ 盒内。该稿给出两枚固定的有界右楔奇测试，设
$$
     x_R=X_1\tau_R(X_2)\Omega,\qquad z_R=h_R x_R ,
$$
使在保留外部重数时
$$
      \liminf_R\mathcal J_X(z_R,z_R)>0,\qquad
                  \sup_R\|H^j z_R\|<\infty\quad(j\ge0).             \tag{2}
$$
第二式由 $H=2ab-k^2$ 作平移导数，$h_R$ 与 $H$ 强对易。按[双簇距离稿](distance.md#推进平滑与区间端点)在两簇上固定相应的 Gevrey 窗和解析窗，不影响严格性。取 $3/2<\gamma'<\gamma$，$D_R=(\log R)^{\gamma'}$。则 (2) 中每个 $H^j z_R$ 都满足
$$
       \|\mathbf1_{\{L_R>D_R\}} (1+L_R)^l H^j z_R\|
                               =O_{j,l,N}(R^{-N})                  \tag{3}
$$
对所有固定非负整数 $j,l,N$ 成立。

## 产生精确支撑的质量光滑测试

取[有限传播分解 (5)](graph.md#质量平滑与长度截断)，令其中的 $n\ge m+2$。记 $F_j=f_j(\mathsf M)$，所有 $H^a F_j,\ 0\le a\le m$ 有共同传播半径 $r_0$ 且有界。置
$$
        u_R=\sum_{j=0}^n F_j\mathbf1_{\{L_R\le D_R\}}H^j z_R .
$$
外部带和 $Y/R\in I'$ 保持不变，且 $u_R$ 在 $L_R\le D_R+r_0$ 有精确支撑。$H^a u_R$ 同样如此。由 (3) 和有限传播，
$$
  \|(1+L_R)H^a(z_R-u_R)\|=O_{a,N}(R^{-N})
                                         \qquad(0\le a\le m).       \tag{4}
$$
带权算子界用 $L_R$ 的等宽分带及有限重叠，如图分解稿。由 $\lambda\le R+L_R$，(2)–(4) 保证 $\mathcal J_X(u_R,u_R)$ 仍有严格正下极限。在每个固定 $R$，进一步施以傅里叶支撑在 $[-\epsilon_R,\epsilon_R]$ 的偶质量 Schwartz 近似单位，$0<\epsilon_R<1$。取 $\epsilon_R$ 足够小使质量图至 $m$ 阶的误差小于 $R^{-4}$。两份支撑均在 $L_R\le D_R+r_0+1$，所以压力误差趋零。所得 $\widetilde u_R$ 属于全部质量幂域。

## 从外部位置到内部概率

在最后一份支撑内，把 $x$ 看作按 $p$ 抽得的随机位置。以 $R A$ 表示 $Y+x$ 在 $\{0,R\}$ 中的最近点，平手时取零。置 $w=\mathbb E_p A$。则
$$
    |Y-Rw|\le L_R,\qquad
       \mathbb E_p|x-R(A-w)|^2
          =L_R^2-|Y-Rw|^2\le L_R^2 .                              \tag{5}
$$
由 $Y/R\in I'$ 得 $w\in I$ 对大 $R$ 成立。(5) 中的耦合给 $W_2(p,p_{R,w})\le D_R+r_0+1\le(\log R)^\gamma$。这里允许 $w$ 随谱点变化。若直接指定 $w=Y/R$，一般会有平方根损失。

现在将 $\widetilde u_R$ 按 $(b,Y)$ 分解。压力和 $\|\cdot\|^2+\|H^m\cdot\|^2$ 均可在外部积分，前者有严格正下极限，后者一致有界。按 $U_X(R,I)$ 的定义，前者不超过后者乘 $2U_X(R,I)$。这即为 (1)。整条推导只在偶的输出上使用位置二阶矩识别，无须引入奇扇区的联络或自旋假设。
