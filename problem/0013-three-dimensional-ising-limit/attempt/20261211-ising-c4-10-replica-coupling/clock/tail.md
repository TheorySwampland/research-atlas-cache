# 小盒内的条件响应下尾

**范围**　第一节是有限图不等式。应用到三维最近邻临界自由态时，使用 t13s 的[任意边界内点下界 (8)](../../20261211-tangent-uniqueness/box/cross.md)、[接线臂与二点幂](../../20261211-tangent-uniqueness/REFERENCE.md)。下尾结论保留这些输入的候选状态。本页的概率均指报告按真实先验生成，不用白噪声参考律。

## 有限图上的停止估计

给定有限铁磁 Ising，允许任意固定实场，取两个非负线性读数 $A,B$，以及逐站坐标 $X_i=\alpha_i\sigma_{j(i)}$，$\alpha_i>0$，允许重复。零场指在同一图上撤去所有实场。记
$$
  M=\operatorname{Cov}_0(A,B),\quad
  K=\|\operatorname{Cov}_0(X,X)\|_{\rm op},\quad
  L=\sum_i\operatorname{Cov}_0(A,X_i)\operatorname{Cov}_0(B,X_i).
$$
设实际初始协方差 $C(0)\ge\gamma M>0$，$0<\gamma\le1$。以独立布朗噪声观测 $dR_i=X_i\,dt+dW_i$。写 $C(t)=\operatorname{Cov}(A,B\mid R_{[0,t]})$。若 $TL\le\gamma M/4$，则
$$
  \boxed{\quad
  \Pr\big(\inf_{0\le t\le T}C(t)\le\gamma M/2\big)
      \le \exp[-c_\gamma/(KT)] .
  \quad}                                                           \tag{1}
$$
$K=0$ 时右侧取零。

证明。固定任一后验，在指数中沿单位向量 $v$ 加 $z\,v\cdot X$，以 $C_z,Z_z$ 表其协方差与配分。沿用[实场协方差半凸性 (3)](../../20261211-tangent-uniqueness/box/positive.md)。两份独立样本的分歧域在给定域及一致域符号后为零场铁磁，$(A-A')(B-B')$ 的条件期望非负。因此 $C_z Z_z^2$ 是正测度的 Laplace 变换。$v$ 可有号，实场下协方差由零场逐项上盖，故 $\operatorname{Var}(v\cdot X)\le |v|^\mathsf T\operatorname{Cov}_0(X,X)|v|\le K$，这里 $|v|$ 逐项取绝对值。于是
$$
    (\log C_z)''\ge-2K,\qquad C_z\le M,\qquad
    \|\nabla\log C\|_2^2\le4K\log(M/C).
$$
末式按所有 $v$ 优化二次下界。梯度对外加报告坐标求导，等于后验三阶累积量除以 $C$。故 $\|\nabla C\|_2^2\le C_0 K M^2$，$C_0$ 数值常数。

由[后验公式 (7)](../../20261211-tangent-uniqueness/fk/reveal.md)或直接对 $E_t AB-E_t A E_t B$ 求微分，
$$
 dC=\nabla C\cdot dI-\sum_i\operatorname{Cov}_t(A,X_i)
                                 \operatorname{Cov}_t(B,X_i)\,dt
$$
其中 $I$ 为观测创新布朗运动。逐项零场控制使负漂移的绝对值至多 $L$。若碰到门槛，连续鞅在括号 $C_0 K M^2 T$ 以前至少下降 $\gamma M/4$。指数鞅最大值界给 (1)。

## 三维原格的一点对体积响应

对整数 $N$，取 $D=[0,1)^3$、$\Lambda_N=\{0,\ldots,N-1\}^3$，物理密度 $X(i)=u_N\sigma_i$，其中 $u_N\asymp1/g_N$。取
$$
 M_N=N^{-3}\sum_{i\in\Lambda_N}X(i),\qquad
 dR_i=N^{-3/2}X(i)\,dt+dW_i,\qquad
 A_i(t)=\operatorname{Cov}(X(i),M_N\mid R_{[0,t]}) .
$$
令 $\lambda_r=u_N^2\chi_r/N^3$，$\chi_r=r^3g_r^2$。固定 $1\le r\le N$，若 $T\lambda_r\le c_0$，则对每个 $i\in\Lambda_N$，
$$
   \boxed{\qquad
    \Pr\big(\inf_{0\le t\le T} A_i(t)< c\lambda_r\big)
                    \le C\exp[-c/(T\lambda_r)] .
    \qquad}                                                        \tag{2}
$$
所有常数一致到盒边。若同一个自旋用多枚正坐标报告，只须这些坐标系数的平方和等于 $u_N^2/N^3$，正交变换后其余方向都是独立纯噪声。

固定 $i$，先额外给出 $Q_{Kr}(i)$ 外所有真实自旋，$K$ 现在是充分大的固定几何常数。允许盒越过 $D$，只在与 $\Lambda_N$ 相交的部分观测。取 (1) 中 $A=\sigma_i,B=\sum_{j\in Q_r(i)\cap\Lambda_N}\sigma_j$。初始值与该有限盒的零场 $M$ 均在 $[c\chi_r,C\chi_r]$。上界用零场行和和实场支配。下界用[任意外部图样内点下界](../../20261211-tangent-uniqueness/box/cross.md)，因为目标集合至少有 $c r^3$ 点，中心与被加总站都离外壁固定倍数的 $r$。也可按该稿证明用[同号场的极端交叉比 (4)](../../20261211-tangent-uniqueness/entropy/mass.md)，全正边界的未截断二点不小于全格二点，扣除的磁化积至多 $C g_{Kr/2}^2$。全正边界支配未截断二点可由把边界站全部接成一点的 GKS 比较得到。小尺度由有限能量调常数。

此时 (1) 的算子范数至多 $C\lambda_r$，因为 $\chi_{Kr}\lesssim_K\chi_r$。同一行和给 $L\le C\lambda_r\chi_r$。因此 $c_0$ 充分小可用 (1)。固定外部后，额外观察外部的噪声不改变内部后验。令 $E_i$ 为给出额外外部时，该局部协方差在整个时段都不小于 $c\chi_r$ 的事件。对真实联合试验有
$$
                       \Pr(E_i^c)\le e^{-c/(T\lambda_r)} .
$$

撤去外部资料时，在给定 $R_{[0,t]}$ 的后验中作全协方差分解。两份条件均值都随外部自旋递增，后验仍有 FKG。舍去 $B$ 未计入的站也只减小响应。于是
$$
              A_i(t)\ge c\lambda_r\Pr(E_i\mid R_{[0,t]}) .
$$
这里 $E_i$ 可以使用晚于 $t$ 的资料，因为只对时刻 $t$ 的额外条件协方差作逐样本下盖。对坏事件的条件概率用非负鞅最大值不等式得 (2)，先在有理时刻同时成立，再用 $A_i$ 的连续性。

## 传到任何配平协议

取[中间尺度稿](window.md)的 $R,S,F$ 和报告，位置 $i$ 属于第一层粗胞 $j(i)$。设 $\mathcal Z_t$ 为配平记录，$v=S^{-3}$。则
$$
  \frac{a_i(t)}{\sqrt v}\ge E[A_{j(i)}(t)\mid\mathcal Z_t],
  \qquad
  \frac{b_i(t)}{\sqrt v}\ge E[A'_i(t)\mid\mathcal Z_t] .          \tag{3}
$$
$A,A'$ 各自在正交补全得到的全报告下计算。事实上给定 $\mathcal Z_t$ 后，原表关联非负，完整报告给定表与 $\mathcal Z_t$ 的分布是[补全稿 (7)](completion.md)。其均值逐项递增，附加高斯只在同一对内相关，协方差非负，可以用独立标准高斯的非负线性组合实现。故给定 $\mathcal Z_t$ 时全报告仍正关联。再给出全报告，后验即两层各自只加实场的产品。全协方差公式中两个条件均值对全报告递增，余项非负，得到 (3)。同一结论对任意可预测的非负 $p_i,q_i$ 且 $p_i^2+q_i^2=1$ 成立，此时将左边的 $a_i,b_i$ 换成实际条件协方差。

将 (2) 里的时段坏事件在 $\mathcal Z_t$ 下再次投影，仍用最大值界，得到
$$
 \Pr\left(\inf_{t\le T} a_i(t)/\sqrt v < c\lambda_r\right)
                         \le C e^{-c/(T\lambda_r)} ,               \tag{4}
$$
其中 $N=R$，对 $b_i$ 则取 $N=S$。不需要条件于两种观测后仍任意交换过滤顺序，只用 (3) 在固定时刻的条件分解。

## 推论与余量

相邻二幂的 $\lambda_r$ 可比，$\lambda_N\asymp1$。故在 $1\le T\le c_1 N^3/u_N^2$ 时，对 $C_1 T u_N^2/N^3\le\epsilon\le c_2$，
$$
      \Pr\left(\inf_{t\le T} a_i(t)/\sqrt v<\epsilon/T\right)
                                  \le C e^{-c/\epsilon}            \tag{5}
$$
于第一层成立。具体选择 $\lambda_r$ 在 $C_2\epsilon/T$ 与 $C_3\epsilon/T$ 之间，使 (4) 的门槛至少为 $\epsilon/T$。常数 $c_1,c_2$ 可调小。若再小于首个格尺度，可用有限能量控制单点。给出其余全部真实自旋时，最后一枚自旋的条件方差为 $\operatorname{sech}^2(H+u_N R_i(t)/N^{3/2})$，$|H|\le6\beta_c$。布朗最大值界及 $T u_N^2/N^3\le c_1$ 保证其倒数在 $[0,T]$ 的最大值有每个固定阶的一致矩。全协方差分解、条件 Jensen 和鞅最大值界把这个矩界传给 $a_i(t)/(\sqrt v\lambda_1)$。与 (5) 在 $\epsilon=C_1 T u_N^2/N^3$ 的指数尾结合，Cauchy 消去格尺度的负幂。因此对任意固定 $p<\infty$，$p>0$，
$$
             E\left[\sup_{t\le T}
                   \left(\frac{\sqrt v}{T a_i(t)}\right)^p\right]
                        \le C_p .                                 \tag{6}
$$
第二层同样成立。对任意预先固定的常数上盖 $C_*\ge c_1$，(6) 也可延至 $T\le C_* N^3/u_N^2$。额外区间中直接用单点界，常数依赖 $C_*$。

取 $1\le T\lesssim\min(R^3/u_R^2,S^3/u_S^2)$，由 (6) 在两层同时删去小概率即可得
$$
                           J_{R,k}(T)\ge c/T .                      \tag{7}
$$
这个次数仍不足以和[历史上界 (1)](window.md)矛盾。新信息是 (4)–(6) 的逐站全时段下尾，控制配平比值中的随机分母。即便每层都具有这些下尾，按各自响应加权后的大值区域仍可错开。
