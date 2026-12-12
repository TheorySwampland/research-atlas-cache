# 完整 C 的一列格点预测检验

ising-c4-02，Lacia。模型固定为三维最近邻、单位耦合、精确临界、零场、无限体积自由态。本页是**候选等价归约**。尺度律的充分方向取[单腿脉冲](pulse.md)及其所有上游输入，排除慢漂移另取 ising-c4-07 的[有限阶共轭](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及[局部轨道长度](../../20261211-ising-c4-07-radial-comparison/drift/length.md#对实际原格轨道的应用)。这些上游未在本页独立复核。仍缺严格增益。

## 仅用原格定义的数

令 $1/2<d_-\le d_+<3/4$ 为[滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)给的区间，$G(x)=E[\sigma_0\sigma_x]$，$g_R=\sqrt{G(R e_0)}$，$e_0$ 取任一坐标方向。$R$ 取正整数。$P_R$ 是给定半宽 $\lfloor R/32\rfloor$ 的原点格立方内全部自旋的条件期望，对本文的外腿也可只给其内边界。

固定整数 $n\ge1$，$M=64n$。置
$$
     \theta_j=2\pi j/M,\quad u_j=1+\tfrac14\cos\theta_j,\quad
                r_j=\lfloor R/\sqrt{u_j}\rfloor\quad(0\le j<M).
$$
用 Chebyshev 多项式 $T_k(\cos\theta)=\cos(k\theta)$ 定义实系数
$$
       c_{n,j}=\frac1M[z^n]\left(1+
                    2\sum_{k=1}^{M/2-1}\cos(k\theta_j)T_k(4z)\right).
$$
两份外端读数为
$$
      A_{n,R,a}(d)=\sum_{j=0}^{M-1} c_{n,j}\, u_j^{a/2-d}
               \frac{\sigma_{r_j e_0}+(-1)^a\sigma_{-r_j e_0}}{2g_R},
                         \qquad a=0,1 .
$$
最后取
$$
            \boxed{\displaystyle
        C_n=\inf_{d\in[d_-,d_+]}\limsup_{R\to\infty}
         \left(\sum_{a=0,1}\|P_R A_{n,R,a}(d)\|_2^2\right)^{1/2}.}     \tag{1}
$$
两个外腿只用轴上 $O(n)$ 个点。若愿意避免抵消前的大系数，可整体乘 $2^{-36n}$，同时把下文所试门槛按同一比例改写。这里仅消去 $d$ 的先验选择，没有将其放进 $R$ 的上极限里。

**结论。** 在所列候选上游下，[Comparator C](../../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md) 成立当且仅当对某个 $\alpha>1/3$，
$$
                        C_n\le e^{-n^\alpha}
                \quad\text{在无穷多个 }n\text{ 上}.                 \tag{2}
$$
若 C 成立，实际上 $\limsup C_n^{1/n}<1$。若 C 失败，则每个 $\alpha>1/3$ 都有 $C_n>e^{-n^\alpha}$ 于所有充分大的 $n$。已有无条件于 (2) 的上盖是 $\limsup C_n^{1/n}\le1$。未给归一化假定纯幂。

## 从格点到统一 Taylor 系数

任意实际切线 $X$ 以轴距一二点为一。用[单阶数稿 (1)](order.md#判据)的向量 $Y_{X,h,a}$，显示它对 $d$ 的依赖时加上标 $d$。记
$$
        B_{n,h}(X,d)=\left(
          \sum_{a=0,1}\left\|\frac{(Y^d_{X,h,a})^{(n)}(1)}{n!}
                                         \right\|_2^2\right)^{1/2}.
$$
有一致夹逼
$$
 \sup_X B_{n,1/32}(X,d)-C2^{-29n}
 \ \le\ \limsup_{R\to\infty}\Big(\sum_a\|P_R A_{n,R,a}(d)\|_2^2\Big)^{1/2}
 \ \le\ \sup_X B_{n,1/16}(X,d)+C2^{-29n}.                         \tag{3}
$$

第一步，固定 $n$ 和 $d$。沿给出 $X$ 的任一原格列，按[格场夹逼 (6)](sample.md#格场夹逼)传递每一份有限和，使用的点距立方均有固定正余量。取所有可能切线得到所述夹逼的采样版本。上极限的序列可取收敛子列，所有实际切线均能以整数尺度实现，因实际尺度改成相对误差趋零的整数对场的稠密连续测试、正单位换算不改极限。

第二步，对 $Y=Y^d_{X,h,a}$，$h\le1/16$，$Y(1+(\zeta+\zeta^{-1})/8)$ 在 $1/4\le|\zeta|\le4$ 有统一界，因为 $|u-1|\le17/32$，半平面预测积分有固定实部余量。于是正负 Laurent 系数至多 $C4^{-|k|}$，且两边相同。等距 $M$ 点离散变换使第 $k$ 份系数误差至多 $C4^{-M+k}$，$0\le k<M/2$。当 $|z|=1/8$ 时，$|T_k(4z)|\le2^k$，可用两根表达式。舍弃 $k\ge M/2$ 的尾与保留项的误差合计至多 $C2^{-M/2}$。在该圆上用 Cauchy 公式取 $z^n$ 系数，误差至多 $C8^n 2^{-M/2}=C2^{-29n}$。这也给 $\sum_j|c_{n,j}|\le C2^{35n}$。结合第一步得 (3)。夹逼中的绝对常数可依赖滑动幂的统一常数。

## 从统一改进到全部切线

设 (2) 成立，略减 $\alpha$ 使 $1/3<\alpha<1$。取每个相应 $n$ 的近最优 $d_n$，再抽列使 $d_n\to d$。由 (3)
$$
                   \sup_X B_{n,1/32}(X,d_n)\le e^{-c n^\alpha}.
                                                                    \tag{4}
$$
这一输入不再使用磁二点加权。说明对[单腿脉冲](pulse.md)的三处调整。

* 该稿的一段矩起步用[单阶数稿 (3)](order.md#从一阶数到一段)。现在只需逐条换单位。对 $s\in[1/2,1]$，$s^n (Y^d_{X,h,a})^{(n)}(s)$ 的范数等于较小盒中 $\sigma_{-\log(s)/2}X$ 在一的同阶导数范数乘 $s^{a/2-d}g_X(s^{-1/2})$，因该式直接由 (1) 换元而来。因子一致有界，故 (4) 对所有 $s$ 的读数给同样上界至常数。两常数定理的导数提取完全照用。随后换到逐渐缩小的 $a_N$ 尺度时同样用 (4)，无须概率或 Borel–Cantelli。
* 在[脉冲稿的割线矩](pulse.md#变量与权)、[两份 Gaussian](pulse.md#用这些矩逼近同一-gaussian)及[指数小误差](flat.md#准则)中，把本阶相位取为 $\omega_n=e^{2\pi i d_n}$，指数权使用同一 $d_n$。在上述固定闭区间上 Cauchy 端点可积性、系数损失与高斯逼近均一致。直到[多点开集的最后一步](flat.md#多点的起始开集)才对相位取极限，那里只需 $\omega_n\to e^{2\pi i d}$，因为两项各自的分布配对已收敛。绝不能在 (4) 阶段先把 $d_n$ 改成极限。
* 因而[两时乘法结论](flat.md#放大时间区间及结束)对每个 $X$ 都成立，所用时间窗口和方片大小可一同固定。每条换元切线仍在实际切线集内。[窄条连接](strip.md)和[扇区传播](sector.md)遂对每枚切线给同一顶点延迟 $T$ 的锥相位式。延迟只依几何参数与统一的赔率、贴壁臂常数。对固定 $X$ 将相同结论用于 $\sigma_{\log a}X$ 再换回，得到延迟 $aT$，任取 $a\downarrow0$。这给原顶点的[相位 (P)](condition.md#图的正交补)，无须 (3) 中的振幅在不同切线间预先相同。

由[单切线谱恢复](condition.md#单切线的谱恢复)及[时间轴图](../axis.md)，每枚实际切线都满足维数 $d$ 的整场伸缩律。这是本端所得的尺度部分。由 ising-c4-07 的[共轭主稿](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)与[局部长度应用](../../20261211-ising-c4-07-radial-comparison/drift/length.md#对实际原格轨道的应用)，在其全部前提下排除原格慢漂移并得到 C 的全部量词。

## 反向和待证处

若 C 成立，轴距定标的实际切线集为单点。因该集对全部实倍率封闭，切线具有某个 $d\in[d_-,d_+]$ 的伸缩律。由 t13t 的[共形提升](../../20261211-conformal-locality/ward/sum.md)与[球面反射](../../20261211-conformal-locality/radial/space.md)，[单阶数稿](order.md#判据)给 $B_{n,1/16}(X,d)$ 的严格指数上界，故 (3) 右侧给同一结论。一般情况下用任意 $|u-1|\le1-\delta$ 的半平面解析估计及 (3) 只得根上极限至多一。

格上尚需证明 (2)，或以另一输入替代它。该稿与[脉冲稿](pulse.md)均未获得这个严格增益。
