# 两光向之和固定时的高度式

ising-10，Lacia。与 07 讨论后采用 $h+\theta=1$ 的参数，两端独立得到以下微分。使用[特征线 (1)–(3)](flow.md)、t16y [临界枝 (1)–(3)](../../20261211-scale-rigidity/sphere/branch.md)、[单距离检验 (1)–(2)](../../20261211-scale-rigidity/sphere/angle.md)及 07 [带边向量 (1)–(5)](../../20261211-ising-c4-07-radial-comparison/ground/horizon.md)和各自上游候选输入。与[无穷远预解](green.md)不同，这里仍读半径一的递增单位首态 $v$，首谱为 $\lambda$。

## 分子和分母

在同一枚题定实际切线 $Y$ 上，$K=K_Y,\ K(1)=1$。取 $0<h<1,\ \theta=1-h$，$B_h=hA+C/h$，$P$ 为一轴水平动量。$B_h$ 与水平动量的作用在必要时按型读。置
$$
      X_h=h^{\lambda/2} e^{\theta P}v,\qquad
      m_h=\langle u_h,X_h\rangle,\qquad N_h=\|X_h\|^2 .
$$
$u_h=e^{-hA}\xi(0)$ 为真面磁点预测。此处 $m_h$ 只表配对。则
$$
 \boxed{\begin{aligned}
      2\theta m_h'&=\langle(B_h-\lambda)u_h,X_h\rangle,\\
       \theta N_h'&=\langle X_h,(B_h-\lambda)X_h\rangle
                                 +2\theta\langle X_h,(A-P)X_h\rangle,\\
      \lim_{h\downarrow0}m_h&=2^{-\lambda}b(Y),\qquad
                          m_1=\langle u_1,v\rangle .
 \end{aligned}}                                                     \tag{1}
$$
首式把特征线 (2) 写成
$$
    2h(1-h)(\partial_h-\partial_\theta)H+\lambda H
                    =\langle(C+h^2 A)u_h,e^{\theta P}v\rangle
$$
后代入。次式用 $C[X_h]+(1-\theta^2)A[X_h]=\lambda N_h$，因 $h-(1-\theta^2)/h=-2\theta$。第三行按临界枝稿，将高度 $q=h+O(h^2)$ 换成 $h$，费用由 $\|A u_h\|\le C g(h)/h$ 和单轴上盖支付。所用 $(1+h)^2-\theta^2=4h$ 精确。

第一式的被积量在 $h=1$ 附近于除去 $\theta$ 后仍有界。确实 $\langle(B_h-\lambda)u_h,X_h\rangle$ 也可将 $B_h$ 展为 $B_1$ 型加系数 $O(1-h)$ 的 $A,C$ 型，$X_h-v=O(1-h)$ 于共同型中，$u_h$ 共同型有界，$B_1 v=\lambda v$。在零端 $\|B_hu_h\|\le C g(h)$ 及 $\|X_h\|\le C h^{1/4}$ 亦可积。故
$$
   2^{-\lambda}b(Y)=\langle u_1,v\rangle-
     \int_0^1
        \frac{\langle (B_h-\lambda)u_h,X_h\rangle}{2(1-h)}\,dh .    \tag{2}
$$
点谱项若 $B_h u_h=\lambda u_h$ 对所有 $h$ 成立则全消。一般情形第一项正，尚不能签定积分的方向。

## 光向读法和有限高度校准

对任意 $h>0$，用联合谱分拆有
$$
        h^{-\lambda/2}m_h=
         \left\langle u_1,\exp\big((1-h)(A+P)\big)v\right\rangle .
                                                                    \tag{3}
$$
$0<h<1$ 时右侧只按两槽解释，先在联合紧频带挪回磁点，使两槽变成 $u_h$ 和 $e^{(1-h)P}v$。$h\ge1$ 时以右侧定义，指数是有界收缩。左边对 $\Re h>0$ 按双线性解析延拓，亦可在两侧同时允许的邻域直接由磁点谱取极限。它是正算子 $A+P$ 上的混合 Laplace 读数，未假定混合谱为正。与 07 [两根光宽](../../20261211-ising-c4-07-radial-comparison/ground/transform.md)及[单侧端点](../../20261211-ising-c4-07-radial-comparison/ground/endpoint.md)相接时，取 $h=(1-\tanh s)/2$，则 $h'=-2h(1-h)$。分布 $D_\infty$ 对首态的配对由 (1) 为 $2^{-\lambda} b(Y)$，与其 $e^{(\log 2)B/2}M$ 的单位相合。

令 $\ell_h=2\sqrt{h/(2-h)}$。则 t16y 单距离稿的完整 C 判据亦等价于
$$
             \liminf_{h\downarrow0}\inf_Y
                        \frac{|m_h|^2}{N_h K_Y(\ell_h)}\ge1 .       \tag{4}
$$
事实上其 $L=\sqrt{h(2-h)}$，$\ell_h/L=1+O(h)$，正高度 $\sqrt{1+L^2}-1=h+O(h^2)$。两种读数先开平方，分母换距只乘 $1+O(h)$，换高的加性代价不超过 $C h\,g(h)/g(L)=o(1)$，无需原比值有上盖。在已有尺度律时，$m_h=2^{-\lambda/2}$，$N_h=(h/(2-h))^{\lambda/2}$，所以 (4) 中**每个有限 $h$** 都取等。这里没有证明 (4) 右侧。
