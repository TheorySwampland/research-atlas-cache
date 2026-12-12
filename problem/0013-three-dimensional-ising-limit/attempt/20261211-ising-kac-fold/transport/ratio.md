# 正鞅的即时速度与时间平均速度之比

沿用[正鞅](../martingale.md)及[对数鞅系数界](../drift.md)。原稿有限维单层中 $H_i(t)=\int_0^t U_i(s)\,ds$，$U_i=c_i+C_{i\cdot}H$ 是非负鞅。记 $d_i=c_i(0)>0$，下文不含不连通位置。均值、协方差和 $c$ 都在本时刻原观测下计算。只用该鞅版本，和确定性概率流的位移不同。

## 时间方向的精确平方

置
$$
      v_i(t)=\frac{H_i(t)}{t d_i},\qquad
      z_i(t)=\frac{t U_i(t)}{H_i(t)},\qquad
      D_i(t)=E[-\log v_i(t)] .
$$
因 $E v_i=1$，$D_i$ 是原路径律到按 $v_i$ 乘权后路径律的相对熵。则
$$
 \boxed{\quad
  0<E z_i(t)\le1,\qquad
  D_i(T)=\int_0^T E(z_i(t)-1)^2\,\frac{dt}{t}-1+E z_i(T).
 \quad}                                                               \tag{1}
$$
特别是反向熵单调，且与积分只差至多一。证明如下。连续地置 $v_i(0)=z_i(0)=1$。在有限表和有限时间上，$U_i$ 的对数鞅系数有确定上盖。具体地[漂移稿 (3)–(4)](../drift.md)的推导直接给 $|G_{i,j}|\le4q_j U_i$，$q_j$ 是信号第 $j$ 坐标的绝对值。故 $U_i$ 严格正，最大值与最小值的倒数有任意固定阶矩。$H_i/t$ 处在这两个极值之间，允许在正时间紧区间求期望及在端点取极限。由
$$
     d\log v_i=(z_i-1)\frac{dt}{t},\qquad
     dz_i=z_i(1-z_i)\frac{dt}{t}+\frac{t}{H_i}\,dU_i
$$
得 $m_i=E z_i$ 满足 $tm_i'\le m_i(1-m_i)$，故 $m_i\le1$。又 $tm_i'=1-m_i-E(z_i-1)^2$，从正时间积分后送下限到零即得 (1)。

## 与同一层的空间变化共同计价

任取确定性非负向量 $f$，$\sum_i f_i^2=1$。定义
$$
 \begin{aligned}
  B_t(f)&=\tfrac12 t \sum_{ij}C_{ij}(t)
        \left(f_i\sqrt{H_j/H_i}-f_j\sqrt{H_i/H_j}\right)^2,\\
  L_t(f)&=t\sum_i f_i^2 c_i(t)/H_i(t),\qquad
  W_t(f)=\sum_i f_i^2 (z_i(t)-1)^2,\qquad
  Z_t(f)=\sum_i f_i^2 z_i(t).
 \end{aligned}
$$
后三式和第一式一律使用时间 $t$。则对 $0<a<T$，
$$
 \boxed{\quad
 \int_a^T E[W_t(f)+B_t(f)+L_t(f)]\,\frac{dt}{t}
   =\int_a^T [1-t E\,f^{\mathsf T}C_t f]\,\frac{dt}{t}
                      +E[Z_a(f)-Z_T(f)] .
 \quad}                                                               \tag{2}
$$
三个被积项各自非负，最后的端点差绝对值至多一。事实上 $C$ 对称逐项非负，路径上展开第一式即得
$$
             Z_t(f)=t f^{\mathsf T}C_t f+B_t(f)+L_t(f).
$$
代入 (1) 中的微分恒等式即可。右边主积分也非负，因为用给定报告直接估计 $f$ 方向的信号，均方误差至多为 $1/t$。它恰是这个方向的仪器噪声被报告恢复的方差积分，见[强观测噪声稿](../../20261211-tangent-uniqueness/box/noise.md)。式 (2) 把这份预算同时用于时间起伏和位置间的位移比。没有假设各处的 $H_i$ 在同一量级。

## 两份独立路径的熵损失

两层各取同一位置权 $w_i\ge0$，令 $\pi_i^X=w_i d_i^X/h_X$，其中 $h_X=\sum w_i d_i^X$，另一层同样。按[正鞅稿 (5)](../martingale.md)记末值位置与差报告的两份概率为 $P,Q$，共同质量为 $J_T$。任意共同位置概率 $\rho_i$ 支在两份正位置权上，$f_i=\sqrt{\rho_i}$。则
$$
 \begin{aligned}
 -\log(2J_T)
 &\le D(\rho\Vert\pi^X)+D(\rho\Vert\pi^Y)
       +\sum_i\rho_i(D_i^X(T)+D_i^Y(T)).
 \end{aligned}                                                       \tag{3}
$$
事实上取标签按 $\rho$、两层路径均不倾斜。其到两份倾斜路径律的熵之和恰为右边。投影到末值不增加熵，Hellinger 亲和度至少为此和之负一半的指数，见[漂移预算](../drift.md)的换律论证。再用共同质量至少为亲和度平方的一半。

在 (3) 中每一层的反向熵增量可精确换成
$$
 \sum_i\rho_i[D_i(T)-D_i(a)]
       =\int_a^T [1-t E f^{\mathsf T} C_t f
                      - E B_t(f)-E L_t(f)]\,\frac{dt}{t}.           \tag{4}
$$
因此若沿网格能使两层 (4) 的右侧加初期费用均为有界量，且标签代价有界，就可保留正的末端重叠。这里只得到含正余项的精确公式。单靠 (2) 中真噪声的某个固定可恢复比例仍容许对数损失；此外 (3) 未利用只给出差值所能省去的额外熵。
