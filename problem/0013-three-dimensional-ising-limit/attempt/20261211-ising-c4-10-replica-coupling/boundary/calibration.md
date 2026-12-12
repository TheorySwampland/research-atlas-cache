# 用一枚正窗和它的两团复制检出振幅差

本页只用同一实际切线 $X$ 的两份独立样本，采用主端[远端磁荷与单面决定律](../plane/charge.md)、t13s [内外密度](../../20261211-tangent-uniqueness/fk/mixing.md)及[磁首项](../../20261211-tangent-uniqueness/higher/signed.md)。读数位置在任一坐标面。只用两个预先指定的实倍率，不对伸缩求导。这是[薄层稿](slab.md)的识别步骤。

## 归一化

$X$ 在固定严格正的高斯体窗 $f_*$ 上方差一。记
$$
   n_X(u)=\|X(e^u\cdot)(f_*)\|_2,\qquad
   T_u X=X(e^u\cdot)/n_X(u).
$$
$T_u$ 是全体实际归一切线上的连续群作用。二点严格径向递减和 $f_*$ 严格正保证对每个 $s>0$，
$$
               c=n_X(s)^{-1}>d=n_X(-s)^{-1}>0 .                  \tag{1}
$$
这里 $d$ 是确定性倍数，不是前一组稿件的梯度系数。记 $A=T_s X,\ B=T_{-s}Y$，$Y$ 是 $X$ 的独立副本。对于奇柱函数 $V$，置
$$
    P(V)=\mathcal L_X E_Y V(X-Y),\qquad
    Q_s(V)=c\mathcal L_A E_B V(A-B)
                              -d\mathcal L_B E_A V(B-A).           \tag{2}
$$
$\mathcal L_A$ 采用 $A$ 自己的单位，因而第一层原始磁荷作用于 $V(A-B)$ 时要乘 $c$，另一层乘 $d$。对线性窗 $\phi$ 有 $P=\int\phi,\ Q_s=(c-d)\int\phi$。

## 两团检验

取任意非负非零光滑紧支面窗 $g$、$\theta>0$ 和正整数 $L$，$g_{[L]}$ 是沿一条固定面坐标轴平移 $L$ 的窗。记
$$
  V_1(Z)=\sin(\theta Z(g)),\qquad
  V_2(Z)=\sin\big(\theta Z(g+g_{[L]})\big),\qquad
  W=\frac{P(V_2)V_1-P(V_1)V_2}{1+|P(V_1)|+|P(V_2)|}.
$$
则 $P(W)=0$ 且 $|W|\le1$ 逐表成立。对任一固定 $s>0$，有
$$
 \boxed{\qquad
   Q_s(W)=0\ \text{对全部 }X,g,\theta,L
          \quad\Longleftrightarrow\quad
                    T_s X\overset{\rm law}=X\ \text{对全部 }X .
                       \qquad}                                      \tag{3}
$$
左端对全部实际切线的量词不可无故删掉。识别中不必同时重建 $A$ 和 $B$ 的零点表。

**证明。** 若右端成立，$A,B$ 都与 $X$ 同律，$Q_s=(c-d)P$，故左端成立。反向先固定 $X,g$。$\theta$ 足够小时，$P(V_1)$ 的一次项为 $\theta\int g$，$Q_s(V_1)$ 的一次项为 $(c-d)\theta\int g$，因此都非零。令 $m_Z(\theta)=E\cos(\theta Z(g))$。两团拉开有
$$
 \begin{aligned}
       P(V_2)&\longrightarrow 2m_X(\theta)^2 P(V_1),\\
       Q_s(V_2)&\longrightarrow 2m_A(\theta)m_B(\theta) Q_s(V_1).
 \end{aligned}                                                       \tag{4}
$$
核对时先对复指数作乘积。两团分别条件到半径 $L/10$ 左右的互离三维开壳，对各项在普通均值和相应层的远端磁荷下都可替换。由相对密度比较，两份局部指数的预测偏离各自均值至多 $O(g_X^{\rm mag}(L))$，这里 $g_X^{\rm mag}(r)$ 是轴距 $r$ 磁二点的平方根，有限固定倍率的其它场同阶。整个半径 $O(L)$ 的支撑上，磁荷一次范数上盖为 $C/g_X^{\rm mag}(L)$。故两个偏差的乘积经磁荷后为 $o(1)$，保留一个偏差并在另一处取均值就给 (4)。这是 10 端[远隔复制](../energy/replicate.md)的有界复指数版本，分隔和有号首项足以证明。

将配平条件传入 (4)，消去两项非零因子，得到
$$
                     m_A(\theta)m_B(\theta)=m_X(\theta)^2 .
$$
三份特征函数在原点有解析对数。令 $k_j(X;g)$ 是 $X(g)$ 的第 $j$ 阶累积量，则对全部 $j$ 有
$$
          k_j(T_sX;g)+k_j(T_{-s}X;g)=2k_j(X;g).                    \tag{5}
$$
现在对 $T_{ks}X$，$k\in\mathbb Z$，逐点应用同一论证。因所有这些场都在同一归一紧集中，固定窗的固定阶累积量一致有界。二阶差分为零的有界双向序列必为常数，故各阶同窗累积量在 $T_s$ 下不变。以非负窗的正线性组合极化，再把有号窗写成两枚非负窗之差，知整个面迹的联合律不变。由 t13s [单面重建](../../20261211-tangent-uniqueness/fk/single.md)，体场同律，证 (3)。这里只用逐阶原点对数，既无须在零点以后选取对数分支，也无须一个对所有 $X$ 都有效的 $\theta$ 邻域。

因此预先取 $e^{2s}=2,3$ 两种倍率比。两者均满足 (3) 的左端时，整数线性组合给稠密的对数倍率子群，再用连续性可知每条切线都有其自身的尺度律。反向亦成立。若需可数类，$g$ 只取非负紧支窗的可数稠密子族，$\theta$ 取趋零的一列正有理数即可。

## 原格上的系数

$R>0$ 时以 $c_R$ 表固定高斯体窗的原格标准差，$1/c_R$ 为磁单位。取任一坐标面 $\Pi$，对站中心 $z$ 写
$$
    A_{R,z}(\sigma;g)=
       \frac1{R^2c_R}\sum_{x\in\Pi\cap\mathbb Z^3}g(x/R)\sigma_{z+x}.
$$
以下中心为零时省去 $z$。给定整数 $h$，令 $D_h=A_h(\sigma;\cdot)-A_h(\tau;\cdot)$。对上面的 $V_1,V_2$ 用一个有限远端相对读数
$$
   P_h(V_i)=
       \frac{ E[\sigma_{o_h} V_i(D_h)]}
             { E[\sigma_{o_h} A_h(\sigma;\phi)]},
              \qquad o_h=h^2 n_\Pi .
                                                                    \tag{6}
$$
$n_\Pi$ 是该面的一枚正单位坐标法向，$\phi$ 为固定非负光滑面概率窗。只取足够大 $h$，分母严格正。把 $P$ 替换成 $P_h$ 形成 $W_h$，仍逐表 $|W_h|\le1$。

沿得到 $X$ 的任何整数半径列 $h\to\infty$，$P_h(V_i)\to P(V_i)$。确实按[有号远端首项 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)，距离 $h^2$ 时分子、分母可在 $G(o_h)/c_h$ 单位用各自的磁荷替换，误差为严格负幂。分母主项趋一。剩余磁荷沿归一面迹传递，用[主端远端近似](../plane/charge.md)即可。非整数微观倍率 $h e^{\pm s}$ 取格站权的真实值，不要求它为整数。对在两层各自这样的倍率读取的 $W_h$，第一层磁荷乘 $c_h$ 后趋于 $c\mathcal L_A E_B W(A-B)$，第二层磁荷取负再乘 $c_h$ 后趋于 $d\mathcal L_B E_A W(B-A)$。因为 $c_{h e^{\pm s}}/c_h\to n_X(\pm s)$，且所有相关支撑仍是 $O(h)$ 的有限倍。
