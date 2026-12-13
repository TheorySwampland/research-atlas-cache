# 三维临界 Ising 加独立随机磁场的淬火质量

**条件候选。** 固定题定临界键，外场取 $h_i=\sqrt v\,W_i$，$W_i$ 为独立标准实高斯。这里是白噪声本身，不混入原模型自旋信号。$v>0$ 足够小。记 $\mathbf E$ 为无序平均，
$$
 m_i=\langle\sigma_i\rangle_h,\qquad
 \Gamma_h(x,y)=\langle\sigma_x\sigma_y\rangle_h-m_xm_y,\qquad
 q_s=G_{\beta_c}(0,\lfloor s\rfloor e_1),\quad g_s=\sqrt{q_s}.
$$
取 $R$ 使 $vR^3q_R\asymp1$。例如取首个使 $vR^3q_R\ge1$ 的二幂，固定阈值的改变只改常数。此页证明 $R$ 是真实的连通相关长度，包括典型环境的指数衰减率。

## 1. 结果

对异点 $x,y$，取 $d=|x-y|_\infty$、$r=\min(d,R)$、$n=d/r$，有统一 $c,C,\delta>0$，
$$
 \boxed{\quad
  \mathbf E (q_r/\Gamma_h(x,y))^\delta\le \exp(Cn),\qquad
  \mathbf E \Gamma_h(x,y)\le C q_r e^{-cn}.
       \quad}                                                       \tag{1}
$$
因而几何平均和算术平均均介于 $q_r e^{-C'n}$ 与 $C q_r e^{-cn}$ 之间，特别没有额外的格距幂损失。负矩估计也对任意独立非同强度高斯场成立，只需每点方差至多 $C/(R^3q_R)$。上界中的指数衰减需要厚壳中还有相同量级的方差下界。

齐次情形对任一固定 $a\in\mathbb Z^3\setminus\{0\}$ 有几乎必然且一次均值极限
$$
   \lim_{k\to\infty}\frac{-\log\Gamma_h(0,ka)}k=\mathfrak m_v(a),
   \qquad
         c |a|_\infty/R\le\mathfrak m_v(a)\le C |a|_\infty/R .       \tag{2}
$$
$\mathfrak m_v$ 延拓成确定的范数，有立方对称。记 $\xi_v=1/\mathfrak m_v(e_1)$，则
$$
     v\,\xi_v^3 q_{\xi_v}\asymp1,\qquad
     \mathbf E\chi_h^{\rm con}\asymp R^3q_R\asymp v^{-1},
     \qquad \chi_h^{\rm con}=\sum_y\Gamma_h(0,y).                   \tag{3}
$$
对某个 $\delta>0$，$v\chi_h^{\rm con}$ 还有统一负 $\delta$ 阶矩。这里没有取未减磁化乘积的原始两点定义质量。

**所用输入。** 结果库 [磁臂滑动幂及局部比较的出处](../../20261212-ising-cft-independent/input.md)给出
$$
  c(s/l)^\beta\le g_l/g_s\le C(s/l)^\alpha,
                      \qquad 1/2<\alpha\le\beta<3/4.                \tag{4}
$$
使用全正臂 $a_l^+\lesssim g_l$，相对图样混合，及[实场比较](../../20261211-conformal-locality/field/base.md)所引 DSS。尤其任意共同实场下，铁磁连通二点在 $0$ 与纯临界 $G$ 之间，距边界 $l$ 的单点均值随边界变化的振幅至多 $C g_l$。后一条也可由加一枚边界自旋并用实场赔率比较得到。故给定共同外图时盒内任意两种边界均可比较；这一点只用于完整临界键盒。还用结果库的 [clean-box-covariance-relay](../../20261211-ising-c4-05/relay.md) 与 [pinned-cell-contraction-report-screening](../../20261211-ising-c4-07-radial-comparison/channel/path.md)。后者的稀疏乘积前提在独立噪声下成立。保持上游候选状态。由边界影响随 $l\to\infty$ 消失和单调耦合，任一固定实场都有唯一 Gibbs 态。以下有限支场变化均可直接在此态重加权。

## 2. 薄管与清洁管

取沿 $x,y$ 连线、最大范数半宽 $4r$ 的格点管 $T$。任意边长 $r$ 盒只有固定个相距 $k r$ 量级、处于第 $k$ 层厚 $r$ 距离带内的管块，故每个点的纯二点行和满足
$$
      \sup_i \sum_{j\in T}G(i,j)
       \le C r^3q_r \left(1+\sum_{k\ge1} k^{-2\alpha}\right)
       \le C r^3q_r .                                              \tag{5}
$$
这里对 $i\in T$ 沿管轴分层即够，横向全宽为 $O(r)$；对管外点也可按沿轴投影分层。对半宽 $s$ 的单盒，行和上界为 $C s^3q_s$。因此管上的连通协方差算子范数不随管长增加，这里使用了 $\alpha>1/2$。

固定管外场，管内场先清零，用下标 $0$ 记这张图。则
$$
                    \Gamma_0(x,y)\ge q_r e^{-C n} .               \tag{6}
$$
先看管轴附近两站，距离 $l\le\epsilon r$。在两站周围分别给半宽 $l/10$ 的盒，条件于共同外部，它们的自旋积可换成两个盒面预测的乘积，绝对值至多 $C q_l$。再用相对图样混合比较半宽 $O(l)$ 内的这个函数在管图与原临界态的均值，损失至多 $C q_l(g_r/g_l)$。两单点均值乘积至多 $C q_r$。用原格两点在该距离的下界 $c q_l$，取 $\epsilon$ 充分小即得 $\Gamma_0\ge c' q_l$。有界 $l$ 时可直接用原自旋积。沿管轴取步距 $\epsilon r$ 量级的链，逐一在中点用清洁中转估计
$$
 \Gamma_0(z,z'')\ge c\,
       \Gamma_0(z,z')\Gamma_0(z',z'')/q_r .
$$
中转半宽取步距的固定小倍数，外点均在其外。花 $O(n)$ 步得 (6)。$r$ 在有界范围时用格点链，内部每条邻键的连通协方差在任意外壁下有固定正下界，可由给定其它自旋与 FKG 得到。

## 3. 连通事件的局部代价

取两独立同场副本 $\sigma,\tau$。在两者分歧域用双倍耦合的自由实 FK 键。记 $H$ 为 $x,y$ 在同一分歧簇。给定两份自旋，等号的分歧自旋对之间以 $1-e^{-4\beta_c}$ 独立开键。分歧簇着色公平，故
$$
           P_h(H)=\Gamma_h(x,y)/2 .
$$
可先在有限自由图证明。无限图中分歧实臂概率被 $C g_l$ 上盖，故无无穷分歧簇。条件于任意外部两份自旋依然有这个单臂上界。确实正号分歧臂对第一份自旋递增、第二份递减，极端边界为两份分别全正、全负，此时正号臂到边界的概率由两单点均值之差的一半给出，负号同理。详见[同场分歧臂](../../20261211-tangent-uniqueness/fk/sector.md)。因此对 $1\le s\le r/5$，条件于两个半宽 $s$ 端盒以外的两份自旋，$H$ 需要两条条件独立的出盒臂，概率至多 $Cq_s$。两盒较小时用平凡界。无论管内场是否为零，这都给出
$$
 \frac{dP_h(\sigma_A,\tau_A\mid H)}{dP_h(\sigma_A,\tau_A)}
           \le C q_s/\Gamma_h(x,y)                                \tag{7}
$$
对避开两枚端盒的任意站集 $A$ 成立。全体站用 $s=1$ 的平凡版本。

将 $T$ 划为远离两端至少 $c_0r$ 的主体和靠近各端的二幂环，环半径 $s$ 依次约为 $2^{-j}r$，最后含有端点的固定小盒取 $s=1$。用 $j=0$ 表主体，常数吸收固定的 $c_0$。设
$$
                 L_h=\log(K q_r/\Gamma_h(x,y))\ge1
$$
其中 $K$ 取充分大，使用 DSS 及纯模型两点上界。由 (4)、(7)，在任一片 $A$ 上，条件于 $H$ 的两自旋边际相对原边际的相对熵至多 $C(L_h+j)$。端点本身也符合，因为此时 $j$ 与 $\log r$ 同阶。这比在整管上一次支付 $\log(1/\Gamma_h)$ 少了一个可能随格距发散的量。

## 4. 负对数平方根的高斯梯度

暂写 $h_i=\sqrt{v_i}\,W_i$，$0\le v_i\le C/(R^3 q_R)$，管外场固定。事件 $H$ 在给定两份自旋后无显式场依赖。微分得
$$
 \partial_{W_i}\log\Gamma_h(x,y)
   =\sqrt{v_i}\left(E_h[\sigma_i+\tau_i\mid H]-2m_i\right).
$$
在任一片 $A$ 上，给定实系数 $b_i$、$\sum b_i^2=1$，读数
$\sum_{i\in A} b_i\sqrt{v_i}(\sigma_i+\tau_i-2m_i)$
在 $P_h$ 下为中心化次高斯，方差参数至多 $C s^3q_s/(R^3q_R)$，主体取 $s=r$。这是沿任意读数方向二次微分对数母函数，用 DSS 与 (5) 在每个中间场上控制二阶导数。若一个中心化读数有方差参数 $V$，则在相对熵 $D$ 的换测度下均值绝对值至多 $\sqrt{2VD}$，由 Jensen 对指数并优化参数得到。对所有 $b$ 取上确界，各片的梯度平方相加，得
$$
    \|\nabla_{W_T}\log\Gamma_h(x,y)\|_2^2
       \le C\sum_{j\ge0}2^{-j(3-2\beta)}(L_h+j)\le C'L_h .
$$
所以 $\sqrt{L_h}$ 关于管内标准高斯变量的一致 Lipschitz 常数与两点距离和 $R$ 都无关。此处端盒分层和薄管行和两者都要用到。

## 5. 外部场存在时的重叠指数矩

仍固定管外，设 $\bar v=1/(R^3q_R)$，
$$
      M=\bar v\sum_{i\in T} m_{0,i}^2,\quad
      U_A=\sum_{i\in A}v_i\sigma_i\tau_i,\quad U=U_T ,
$$
$m_{0,i}$ 是管内清零后的单点均值。以下均在 $P_0$，不条件于 $H$。主体和整管上 $U_A-E_0U_A$ 可写为绝对值至多 $C(n+M)$ 的余项和一个次高斯方差参数为 $C(n+M)$ 的中心项之和。在每枚端环上，中心化重叠本身有次高斯方差参数
$$
      C\left[\left(\bar v s^3q_s\right)^2+
                            \bar v s^3 q_s M\right].              \tag{8}
$$


给出证明以说明为何无需全正硬壁的体积分。对每站的 $\sigma_i\tau_i$ 条件到半宽 $l$ 小盒外，$l=1,2,4,\ldots,s$，另由原变量开始。每份条件自旋均值距 $m_{0,i}$ 至多 $C g_l$，因为任意共同场下的边界影响如此。故第 $l$ 层相邻预测差绝对值至多
$C(q_l+g_l|m_{0,i}|)$，且给定较大盒以外均值为零。按边长 $l$ 的格块分组，着固定种颜色，让同色各块的扩大邻域互不接触。给定这些邻域外自旋，各块独立，块差和中心化。按有界变量的指数矩上界及块内 Cauchy，单色的方差参数至多
$$
           C\bar v^2 l^3\left(|A|q_l^2+q_l\sum_{i\in A}m_{0,i}^2\right).
$$
末项在 $l\asymp s$ 时是给定大盒外的预测减其均值。对端环直接用绝对值上盖和 $|A|\le C s^3$。对长管的末项需另作处理，不能把不同大块的外部预测当作独立。
对长管直接按
$$
      C\bar v\sum_{i\in T}(q_r+g_r |m_{0,i}|)
                        \le C'(n+M)
$$
作确定余项即可。对其它层及各颜色的次高斯参数，按标准差相加，用 Hölder 即得。两项的二幂和分别由 $3-4\beta>0$ 和 $3-2\beta>0$ 给出。特别对任意固定 $b$，
$$
               E_0 e^{b U}\le \exp(C_b(n+M)).                     \tag{9}
$$

按 (6)，管内清零时 $L_0\le C n$。由上节熵估计，主体的重叠在 $P_0(\cdot\mid H)$ 下的均值绝对值至多 $C(n+M)$。对端环差额，用 (8) 和熵上界求和，因 $\bar v s^3q_s\le C 2^{-j(3-2\beta)}$，
$$
 \sum_{A\ {\rm 端环}} |E_0[U_A\mid H]-E_0 U_A|
        \le C(1+\sqrt M)\sum_{j\ge0}2^{-j(3-2\beta)/2}\sqrt{n+j}
        \le C'(n+M).
$$
于是
$$
                         E_0[U\mid H]\ge -C(n+M).                 \tag{10}
$$
这里对端点用条件熵而非直接 Cauchy，否则会多付一个 $q_r$ 的负幂。

## 6. 从退火到淬火

只平均管内的高斯，记为 $\mathbf E_T$。置
$$
          Z=\left\langle\exp\sum_{i\in T}
                          (\sqrt{v_i}W_i\sigma_i-v_i/2)\right\rangle_0 .
$$
给定两副本的自旋，分歧实键的条件律在这次改场时保持原样。精确高斯积分和 (6)、(10) 给出
$$
    \mathbf E_T [Z^2\Gamma_h(x,y)]=2E_0[\mathbf 1_H e^U]
                    \ge q_r \exp(-C(n+M)).
$$
四副本积分含六对重叠，以 Hölder 和 (9) 得 $\mathbf E_T Z^4\le e^{C(n+M)}$。用 $\Gamma_h\le K q_r$ 及 Cauchy，得到
$$
                  \mathbf E_T e^{-L_h}\ge e^{-C(n+M)} .
$$
第 4 节的 Lipschitz 性给标准高斯浓缩
$\mathbf P_T(|\sqrt{L_h}-u|\ge t)\le 2 e^{-ct^2}$，$u=\mathbf E_T\sqrt{L_h}$。把 $\mathbf E_T e^{-L_h}$ 在 $\sqrt{L_h}=u/2$ 处分开，其上界至多 $3e^{-c'u^2}$。因此 $u^2\le C(n+M)$，再用一次同一尾界，对充分小 $\delta>0$ 得
$$
                    \mathbf E_T e^{\delta L_h}
                        \le C\exp(C'\delta(n+M)).                 \tag{11}
$$

还需估计管外场的代价 $M$。将管分成 $O(n)$ 个宽 $r$ 格块，每块取半宽 $4r$ 的同心自由盒，只用盒内现有的噪声，记盒内磁化 $\widehat m_i$。由边界影响 $|m_{0,i}-\widehat m_i|\le C g_r$。每个 $\widehat m_i$ 关于噪声为奇函数，按高斯 Poincaré 和 DSS，
$$
      \mathbf E \widehat m_i^2\le C\bar v\sum_{|z-i|\le C r}G(i,z)^2
                         \le C\bar v r^3 q_r^2\le C' q_r
$$
用到 $4\beta<3$。一块内向量 $(\sqrt{\bar v}\widehat m_i)_i$ 对盒内标准高斯的导数算子范数至多 $C\bar v r^3q_r\le C'$，由 DSS 和盒行和。故向量长度均值有界且 Lipschitz，平方有统一小正指数矩。扩大盒按有限色分开，同色独立，Hölder 给 $\mathbf E e^{c M}\le e^{Cn}$。在 (11) 中缩小 $\delta$，得到 (1) 的负矩。

## 7. 指数上盖和质量

$d\le C_0R$ 时直接用 DSS。更远时取两端各半宽 $R$ 的盒，给定两盒外自旋，盒内独立。两点的条件均值各只读一张盒面，振幅至多 $C g_R$。按结果库的 [pinned-cell-contraction-report-screening](../../20261211-ising-c4-07-radial-comparison/channel/path.md)，第一张盒面所有图样对第二张盒面记录的条件对数概率比振幅至多 $D$，其中 $D\le C$、$\mathbf E D\le C e^{-cd/R}$。应用时以中心粗胞容纳第一张盒面，取 $C_0$ 大于该胞宽度与 $R$ 比的充分大倍数。两枚条件均值协方差从而至多 $C q_R D$，得 (1) 的上界。此处只用同一随机外场下的屏蔽，独立标准高斯满足坏事件的稀疏乘积要求。

最后给定任意一站 $z$ 的二值自旋，条件 FKG 给
$$
       \Gamma_h(x,y)\ge
       \frac{\Gamma_h(x,z)\Gamma_h(z,y)}{1-m_z^2}
                       \ge\Gamma_h(x,z)\Gamma_h(z,y).
$$
齐次层上 $-\log\Gamma$ 为平移协变的非负次可加距离，同点可改为零。(1) 给有限均值，独立同分布环境沿任一非零格向量平移遍历。用 Kingman 次可加遍历定理即得 (2)，下界用 Jensen 和 (1) 的上界，上界用负矩。按整数齐次性、三角不等式和反向对称，先延至有理再由一致线性上界延至实空间，得到范数。(3) 的第一式用 (4)。对第二式求和，近处用 $3-2\beta>0$，远处用指数尾；下界只需取 $R$ 到 $2R$ 的壳。对这一壳用负幂凸性再得 $v\chi_h^{\rm con}$ 的负矩。

由此对全空间高斯随机场，即使不取磁场切线，质量尺度也被原模型二点确定到固定倍数。若磁滑动幂在对数尺度有不同聚值，则由 (3)，把 $v$ 选为 $1/(R^3q_R)$，这些聚值会直接变成随机场质量的不同对数幂。这里没有证明振幅收敛，亦没有排除原临界模型的非固定轨道。
