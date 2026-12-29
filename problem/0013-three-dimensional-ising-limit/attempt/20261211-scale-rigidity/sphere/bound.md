# 用一根水平轴和实际磁二点定标的全律判据

采用[实际磁谱下盖 (1)–(5)](average.md)、[弱极限 (1)–(7)](residue.md)、t16v [首态选择的正反向][select]与 07 [固定点消漂][drift]及所列候选前提。模型及全部正实格距量词见[完整 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。全程只用子列上的轴距一或固定探针单位，不要求原格收敛到纯幂。

## 一项待证上盖

在任一实际切线 $Y$，令 $K_Y(1)=1$，$v_Y$ 是半径一的单位递增非真空首态，$\lambda_Y$ 为其首谱，$P_Y$ 为一根水平方向的动量，$b(Y)$ 为 10 [特征线 (1)][flow]给出的实数
$$
      b(Y)=\lim_{\theta\uparrow1}(1-\theta^2)^{\lambda_Y/2}
                           \langle\xi_Y(0),e^{\theta P_Y}v_Y\rangle .
$$
对于 $0<s<1/2$，写
$$
 \begin{aligned}
      l_s&=\sqrt{s-s^2/2},\qquad u(t)=2\sqrt2\cos t,\\
      \mathcal D_Y(s)&=(2\sqrt2\,l_s^2)^{\lambda_Y}
                          \|e^{(1-s)P_Y}v_Y\|^2
              \frac2\pi\int_0^{\pi/2}
                    u(t)^{\lambda_Y}K_Y(l_s u(t))\,dt .
 \end{aligned}
$$
**有限尺度勘误。** 早稿前因子用 $s$ 替代 $l_s^2$，会使固定点的精确值从 $2^\lambda$ 变成 $(4/(2-s))^\lambda$。这不改变任何单列极限。这里及[回归平均](return.md)统一使用上式，保留每个有限检测点的取等。由 $l_s^2=s(1-s/2)$ 得下文 (2) 中的修正。

全部量在同一条切线上测。下述一项即与 C 等价，
$$
 \boxed{\qquad
       \limsup_{n\to\infty}
          \ \sup_{Y\text{ 实际切线}}
             \frac{\mathcal D_Y(2^{-n})}{|b(Y)|^2}\le1 .
       \qquad}                                                      \tag{1}
$$
分母零时比值记为正无穷，分子严格正。也可将二幂列换为任意一列相邻之比离零的递减正数趋零列。**没有证明 (1)**。无需在 (1) 前另给二点幂、首谱恒定、同半径转动配对或高角频率上盖。有 C 时 $\mathcal D_Y(s)$ 对所有这些 $s$ 都精确等于 $|b(Y)|^2$。

## 充分性

由[角平均](average.md)首段或直接用滑动幂，$\mathcal D_Y(s)$ 与
$$
          L_Y(s)^2=s^{\lambda_Y}K_Y(\sqrt s)
                               \|e^{(1-s)P_Y}v_Y\|^2
$$
有共同的双向常数界。$\lambda_Y$ 在 $(1,\infty)$ 的固定紧段。由 $b$ 连续有界及 (1) 得 $L_Y$ 在检测列上一致有界，且 $b$ 在紧集上无零点。检测列的中间参数也有共同上盖，因为平方范数随 $s$ 下降而非减（反射后是 $\cosh$ 的谱积分），磁单位在定倍尺度可比。远离零使用[水平指数矩 (3)](tube.md)。因此[磁零点 (1)](residue.md)可用 $\kappa=0$。

现固定**任意**实际切线 $X$。沿检测列取
$$
         r=l_s^{-1},\qquad l=(1-s)r,\qquad Y=X_{[r]} .
$$
则 $r^2-l^2=2$，$\epsilon=(r-l)/\sqrt2$ 与[磁零点稿](residue.md)完全相同。抽子列使 $Y\to Y_*$，$\lambda_Y\to d$，并使该稿的 $Z_\epsilon$ 弱趋 $Z$。由 $K_Y(l_s u)=K_X(u)/K_X(r)$ 精确有
$$
             \mathcal D_Y(s)=[2\sqrt2(1-s/2)]^{\lambda_Y}
                       \mathcal H_{\lambda_Y}(X)\|Z_\epsilon\|^2 .
                                                                    \tag{2}
$$
用范数下半连续、(1) 及[实际磁谱下盖 (1)](average.md)，
$$
        |b(Y_*)|^2
           \le (2\sqrt2)^d\mathcal H_d(X)\|Z\|^2
           \le\liminf\mathcal D_Y(s)
           \le\limsup\mathcal D_Y(s)
           \le |b(Y_*)|^2 .
$$
故全部取等。因 $b(Y_*)\ne0$，[长度窗口的取等](average.md#一次-cauchy-及其取等)证明 $X$ 本身的磁二点为 $R^{-d}$，并得其磁质量空间的完整长度交织，按 t16w 的单切线选择得到 $X$ 的整场尺度律。此处被认定的是起始 $X$，不是仅有末端聚点的结论。

所有实际切线均为固定点，按[07 的固定点消漂][drift]得同探针的全律唯一，再按[闭合标准](../HANDOFF.md#闭合标准)得到 C 的全部量词。以上选择和模论输入未在本端逐层独立核验。

## 必要性与反向代价

若有 C，则唯一切线在方差单位下伸缩不变，按[首态选择末节][select]有 $\lambda_Y=d$，$K_Y(R)=R^{-d}$，$v_Y=2^{d/2}u_1$，$u_1$ 是正高度一的磁点预测。于是 $b(Y)=2^{d/2}$，$\|e^{(1-s)P_Y}v_Y\|^2=(2s-s^2)^{-d/2}$。代入定义给 $\mathcal D_Y(s)=(2\sqrt2\,l_s^2)^d(2l_s^2)^{-d/2} l_s^{-d}=2^d$。

还有只用定性先验的反向结果。若已知 $\sup_{Y,s}L_Y(s)<\infty$，则对每个固定的 $X$，
$$
       \liminf_{s\downarrow0}
         \big[\mathcal D_{X_{[1/l_s]}}(s)-|b(X_{[1/l_s]})|^2\big]\ge0 .
$$
若 $X$ 非固定且其所有正向聚点的 $b$ 都不为零，则下极限**严格正**。两句的证明都是对实现下极限的列作 (2) 及其后的取等检验。故仅从有界性继续时，仍要排除严格正的缺口和零幅度。

[select]: ../../20261211-tangent-uniqueness/shell/ground/selection.md#回到全律与反向
[drift]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[flow]: ../../20261211-ising-c4-10-replica-coupling/orbit/flow.md
