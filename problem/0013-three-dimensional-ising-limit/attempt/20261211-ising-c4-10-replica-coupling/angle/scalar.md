# 选层末值压缩成一个标量

ising-10（t17r）内部 angle，Lacia。用[遮罩稿](mask.md)、[单末值稿](marginal.md)、[固定时刻空间界 (4)–(6)](../limit/space.md)。报告取两个真实场在原时钟下的正交补全，$P,Q,J$ 始终是第一段在各位置已给的精度及竖键。保持 $S=kR$、$v=S^{-3}$、$f_i=\sqrt v$、$F=f\cdot(X+Y)$、$A_0=E F^2$，$a,b$ 为对格胞正交坐标的两份响应，$j(t)$ 为[遮罩稿](mask.md)的归一共同量。

## 一枚线性读数

取任意依赖 $\mathcal Z_T$ 的位置集合 $E$，在 $E$ 内把 $X$ 判作较大响应，在外把 $Y$ 判作较大响应，记误判代价
$$
     \widehat j=A_0^{-1} E\sum_i f_i
                  [\mathbf1_E b_i(T)+\mathbf1_{E^c} a_i(T)] .
$$
可用任意 $s\le T$ 时刻的逐点判别，届时 $\widehat j=j(s)$，因为 $a,b$ 是正鞅。令 $L\ge1$，只给第一段整份记录和以下**单个实数**，
$$
    U=\sum_i \frac{f_i}{J_i}
       \left[
       \mathbf1_{E,\ P_i\le L J_i}(R_i^Y(T)-B_{Y,i})+
       \mathbf1_{E^c,\ Q_i\le L J_i}(R_i^X(T)-B_{X,i})
       \right].
$$
$B_X,B_Y$ 是已知的平移。实际配平在任一固定 $T>0$ 均有 $J_i>0$。对 $\widehat F=U-E[U\mid\mathcal Z_T]$，
$$
 \boxed{\qquad
 E|F-\widehat F|^2
     \le A_0\left[\frac1L+(1+L)^2\widehat j\right]
                         +L E\sum_i v/J_i .
 \qquad}                                                           \tag{1}
$$
对积分无界的有限表也可先将噪声过大的索引移除；在本文所用原格和时段中右侧均有限。$U$ 的权重读到第一段结束，未要求它对原补全的两个布朗运动可预测。

给出第一段和原信号，$E$ 内保留位置的被加量除以 $f_i$ 是
$$
            X_i+(P_i/J_i)Y_i+(\sqrt{P_i}/J_i)N_i .
$$
另一区对称，所有 $N_i$ 条件独立且为标准高斯。由截断，噪声方差的总和被 (1) 最后一项控制。令 $K$ 为给定第一段后的信号协方差，逐项非负，$K(f,f)=(a,b)$，此处 $(f,f)$ 是列向量。于是对任意两层位置权 $(h_X,h_Y)$，
$$
   \operatorname{Var}(X(fh_X)+Y(fh_Y)\mid\mathcal Z_T)
            \le \sum_i f_i[a_i(T)h_{X,i}^2+b_i(T)h_{Y,i}^2] .        \tag{2}
$$
这里 $X(g)=g\cdot X$。只用 $2xy\le x^2+y^2$。在保留位置，信号误差只在判小的一层且权重绝对值不超过 $1+L$。在未保留位置，判小层仍有同一上盖，另有判大层的权一。

用 $a_i(T)/a_i(0)$ 作为记录密度，则 $b_i(t)/a_i(t)$ 是非负真鞅，初值 $b_i(0)/a_i(0)$。沿每条路径
$$
         P_i/J_i\le\sup_{t\le T}p_i(t)/q_i(t)
                          =\sup_{t\le T}b_i(t)/a_i(t) .
$$
由最大值不等式，$E[a_i(T)\mathbf1_{P_i>LJ_i}]\le b_i(0)/L$。另一层交换，两项合并给 $A_0/L$。原协议 $E[F\mid\mathcal Z_T]=0$，故只计条件方差，证得 (1)。

## 原格上的精度

对 $2\le T\le C_*\min(R^3/u_R^2,S^3/u_S^2)$，任取 $0<\gamma<1$，
$$
          E\sum_i v/J_i\le C_\gamma(\log T)^{-\gamma}.              \tag{3}
$$
取 $\gamma<\gamma'<1$，在记录与位置的乘积概率上，$J^{-\gamma'}$ 的一次矩按[单末值 (5)](marginal.md)上盖。$J^{-1}$ 的每个固定高矩一致有界，因为 $J_i\ge J_i(1)$，后者的倒数由 $[0,1]$ 上的 $a/b+b/a$ 的上确界控制。[固定时段空间稿 (4)](../limit/space.md)及其中的单层括号估计、[下尾 (6)](../clock/tail.md)给两个比值的一切固定高矩。这里只需逐位置，不需空间连续模。用够高的矩与 $\gamma'$ 次矩作 Hölder 即得 (3)。

故取 $L$ 与 $\min(\widehat j^{-1/3},(\log T)^{\gamma/2})$ 同阶且至少一，有
$$
 \boxed{\quad
    E|F-\widehat F|^2
       \le C_\gamma\big[\widehat j^{1/3}
                               +(\log T)^{-\gamma/2}\big].
 \quad}                                                            \tag{4}
$$
常数一致于任意整数倍率。共同量趋零时，对任意固定有界空间窗的总场读数也有相应结论，只需把 $U$ 和 $F$ 的各位置权乘同一个有界窗，再把 $F$ 本身先按第一段中心化。两份场各自的读数可取 $U$ 的两个区域分别估计，未估计区域的误差仍由 $\widehat j$ 支付。

## 高斯噪声与时间取样

若使用[独立报告版本 (1)](mask.md)，选中 $Y$ 时把 $P_i$ 换成 $P_i+u_i$，类似地交换另一侧。在两层均取 $u_i=J_i$，则信号误差系数在保留位置恰为 $-P_i/J_i$ 或 $-Q_i/J_i$，(1) 的噪声项换为 $(1+L)E\sum v/J_i$ 即够。报告在 $E$ 内的两项物理系数（单位噪声再除以 $\sqrt T$）均至多 $\sqrt{(1+L)J_i/T}$，在另一区也一样。因此若只保留这些位置，报告未另乘权时对 $F$ 的总一次响应有 $C\sqrt{(1+L)\bar j(T)}$ 上盖，由[遮罩稿 (5)](mask.md)和 Cauchy。这里按 $A_0$ 归一。

**限制。** 原普通末值以 $T$ 为分母时，$U$ 的读取权为 $T/J_i$。即使只取一维，该权也可能很大。独立报告变体在选中 $Y$ 处乘的是 $\sqrt{T(P_i+J_i)}/J_i$，它在 $J_i/T$ 很小时也可变大。不可由 (4) 宣称以固定有界物理权也能恢复。
