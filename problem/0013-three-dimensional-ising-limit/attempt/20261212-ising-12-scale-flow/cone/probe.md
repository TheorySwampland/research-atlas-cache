# 贴边时的单侧检验

ising-12，Lacia。与[模共轭稿](recovery.md)使用相同的实际切线目标。以下几条算子引理本身不使用 Ising 的三维壳分隔，也不要求测量区与条件区正距。用于 [07 的相切双曲盘检验](../../20261211-ising-c4-07-radial-comparison/cone/ball.md) 仍缺模滞留与足够低的有效测量复杂度。C 仍待证。

## 对称性

设 $X,B,Y$ 两两对易，$\Omega$ 对 $B,B\vee X,B\vee Y$ 循环分离。记 $M=B'$，$\sigma_M^t=\operatorname{Ad}\Delta_M^{it}$。以下两件事等价，

$$
 \begin{aligned}
    \sigma_M^t(X)&\subset (B\vee Y)'       &&(|t|<\tau),\\
    \sigma_M^t(Y)&\subset (B\vee X)'       &&(|t|<\tau).
 \end{aligned}                                                       \tag{1}
$$

事实上两端都在 $M$ 内，而 $[\sigma_M^t(X),Y]=0$ 等价于 $[X,\sigma_M^{-t}(Y)]=0$。故可只测一侧的有限因子，把另一侧连同它与 $B$ 的全部接缝一起保留。例如 $Q\subset Y$ 为 $k$ 阶含单位矩阵因子，另侧取完整 $X$ 时，(1) 蕴含

$$
 \boxed{\quad
    0\le I(Q:B\vee X)-I(Q:B)
     \le C_\epsilon(1+\log k)^2 e^{-(2\pi-\epsilon)\tau},
                              \qquad 0<\epsilon<2\pi .\quad}          \tag{2}
$$

无需 $X$ 或 $Y$ 的分裂性。若 $X$ 也换成矩阵因子，则可取两阶中较小者。有限因子与其对易代数总有正规空间张量积表示。更精细的价钱见下文 (5)，特别是两份互信息之间的**态误差**代价只有一次 $\log k$。

## 对完整测量的有界全纯函数

取 $F=(B\vee X)'$，由 (1) 第二行有 $\sigma_M^t(Q)\subset F$。写 $E(y)=J_M J_F y J_F J_M$，$y\in F'$，并设

$$
       \rho(a\otimes y)=\omega(ay),\qquad
       \sigma(a\otimes y)=\omega(aE(y))\qquad(a\in Q).
$$

对 $Q\bar\otimes F'$ 的任意自伴收缩 $Z=\sum_{i,j=1}^k e_{ij}\otimes y_{ij}$，取

$$
       f_Z(z)=\sum_{ij}
          \langle\Delta_M^{i\bar z}e_{ij}^*\Omega,
                         \Delta_F^{iz}y_{ij}\Omega\rangle,
                       \qquad 0\le\Im z\le1/2 .
$$

这里 $e_{ij}$ 是标准矩阵单位。由谱 Hölder 不等式，两组向量的范数平方和在整个带中各至多 $k$。首组两边分别使用 $\sum e_{ij}e_{ij}^*=\sum e_{ij}^*e_{ij}=k$，另一组以 $Z^*Z,ZZ^*\le1$ 取矩阵偏迹。故 $|f_Z|\le k$。

由[条带公式 (4)](recovery.md#模条带的两条边)，在 $|t|<\tau$，

$$
 \begin{aligned}
    f_Z(t)&=\sum_{ij}\omega(\sigma_M^t(e_{ij})\sigma_F^t(y_{ij})),\\
    f_Z(t+i/2)&=\sum_{ij}
               \omega(\sigma_M^t(e_{ij})E(\sigma_F^t(y_{ij}))).
 \end{aligned}                                                       \tag{3}
$$

在第二式可先写成自伴简单张量的实线性组合，亦可用 $y_{ji}=y_{ij}^*$ 后交换指标。两式分别是对易表示上的态，实数且绝对值至多一。第二式即使在 $|t|\ge\tau$ 也成立。于是 $f_Z$ 在矩形中真正的大值只可能来自两条竖边。这个事实对整份 $Z$ 同时成立。

## 从矩形到环域

设 $\tau>2$。矩形 $|\Re z|<T<\tau,\ 0<\Im z<1/2$ 内，两条竖边的总调和测度为

$$
    u_T(s+iv)=\sum_{\substack{j\ge 1\\ j\ \mathrm{odd}}}
              \frac4{\pi j}
                   \frac{\cosh(2\pi j s)}{\cosh(2\pi j T)}
                    \sin(2\pi j v).
$$

这是边界值一的正弦级数，角点不影响有界调和解。在 $T-|s|\ge1$ 时 $u_T\le C e^{-2\pi(T-|s|)}$。对 $\log|f_Z|$ 使用次调和上盖并送 $T\uparrow\tau$，得到

$$
         |f_Z(s+iv)|\le
            \exp\big(C e^{-2\pi(\tau-|s|)}\log k\big)
                           \qquad (\tau-|s|\ge1).                   \tag{4}
$$

令 $b=1+(2\pi)^{-1}\log(1+\log k)$。若 $\tau-b\ge1$，则在 $|\Re z|<\tau-b$ 中 (4) 给绝对常数。由 (3) 的两边实值反射，在这一带周期延拓，再由[环域估计 (5)](recovery.md#模条带的两条边) 得

$$
     |\rho(Z)-\sigma(Z)|\le C e^{-2\pi(\tau-b)} .
$$

若 $\tau-b<1$，以增大绝对常数后的平凡上界代替即可。两边取自伴收缩上确界，得到

$$
       \boxed{\quad h:=\|\rho-\sigma\|
           \le \min\{2,C(1+\log k)e^{-2\pi\tau}\}.\quad}             \tag{5}
$$

每个 $Z$ 的 Laurent 系数也可逐项估计。$k$ 只在边界调和测度中以对数出现。与先逐个矩阵单位估计再求和相比，这一步允许 $k$ 本身以 $\tau$ 的双指数增长，只要相应对数代价仍可支付。

## 熵差

$Q$ 的归一迹记作 $\operatorname{tr}_k$。任意联合态都有 $\rho\le k^2\operatorname{tr}_k\otimes\rho_{F'}$。确实将首侧按 $k^2$ 个 Weyl 酉共轭后平均给右侧的乘积态，其中有一项是原态。于是 $I_\rho(Q:F')\le 2\log k$。恢复态与原态边际相同，且 $I_\sigma(Q:F')\le I_\omega(Q:M')$。当 $0<h\le 1/2$，[恢复稿 (8)](recovery.md#从态范数到真空中的熵差) 给

$$
       I_\rho(Q:F')-I_\sigma(Q:F')
           \le h\,(2\log k+3\log(1/h)+1).
$$

亦可用有限维条件熵连续性。将 (5) 代入，$h=0$ 时无损，$h>1/2$ 时用 $2\log k$，得 (2)。特别可将 (2) 右侧改为 $C(1+\log k)(1+\log k+\tau)e^{-2\pi\tau}$。

## 实空间的免维数读数

回到一般的 $F\subset M$，若 $U\subset F$ 满足 $\sigma_M^t(U)\subset F$ 对 $|t|<\tau$ 成立，记 $\mathsf K(L)=\overline{L_{\rm sa}\Omega}$，$P_L$ 为其在实 Hilbert 空间的正交投影。则

$$
  \begin{aligned}
   \|P_U(1-J_M J_F)P_{F'}\|&\le C e^{-2\pi\tau},\\
   \|(P_{F'}-P_{M'})P_U\|&\le C e^{-\pi\tau}.
  \end{aligned}                                                       \tag{6}
$$

事实上恢复稿的条带证明只需要 $a=a^*,y=y^*$ 的向量范数 $\|a\Omega\|,\|y\Omega\|$ 至多一，按实闭包即得第一式。限制 $V=J_M J_F$ 到 $\mathsf K(F')$ 给到 $\mathsf K(M')$ 的实等距嵌入。对 $x\in\mathsf K(U)$ 取第一式的实伴随，得 $\|P_{F'}x-P_{F'}V^*P_{M'}x\|\le C e^{-2\pi\tau}\|x\|$。所以 $\|P_{F'}x\|\le \|P_{M'}x\|+C e^{-2\pi\tau}\|x\|$。因 $\mathsf K(M')\subset\mathsf K(F')$，平方给第二式。此处也允许把 $\mathsf K(U)$ 换成任一实闭空间 $L$，只要 $\Delta_M^{it}L\subset\mathsf K(F)$ 在相同时间成立。

(6) 不付出 $k$ 或缓冲，但控制的是实空间间的双线性配对。若取 $X,B$ 生成的全代数，$\mathsf K(B\vee X)$ 还含两边的乘积向量，不宜由 $\mathsf K(B)+\mathsf K(X)$ 直接替代。


## 近似滞留只需一段实轴

保留 $Q\subset F\subset M$ 及标准性，$Q$ 为 $k$ 阶矩阵因子，撤去 (1)。$Z$ 遍历 $Q\bar\otimes F'$ 的自伴收缩，$f_Z$ 仍为前述有限和。上边仍为态的实值，下边可能不实。对 $\tau>0$ 记

$$
 \begin{aligned}
 A&=\sup_{Z,\ |t|<\tau}|f_Z(t)|,\quad 1\le A\le k,\\
 H&=\sup_Z\int_{|t|<\tau}
               \frac{|\Im f_Z(t)|}{|\sinh(2\pi t)|}\,dt .
 \end{aligned}
$$

则

$$
       \boxed{\quad
       \|\rho-\sigma\|\le C A (1+\log k)e^{-2\pi\tau}+2H .\quad}   \tag{7}
$$

对 $\tau$ 较小时照旧使用平凡界。证明时在矩形中以 $\log A$ 作为水平边上盖，竖边仍取 $\log k$。由 (4)，取 $T=\tau-1-\log(1+\log k)/(2\pi)$，在 $T\ge1$ 时 $|f_Z(\pm T+iv)|\le CA$。使用[恢复稿 (10) 的正则围道](recovery.md#近似滞留)，这次只在 $|\Re z|\le T$ 内积分。两个竖边的正则核一致为 $O(e^{-2\pi T})$，上下边取虚部后只留下下边的虚部。先在 $H<\infty$ 时作支配收敛，得 (7)，无穷情形平凡。若有抵消，$H$ 也可用截断到 $[-T,T]$ 的正则有号积分取绝对值、再取上极限及测试上确界的版本。

例如若对每个 $|t|<\tau$ 存在保单位 $*$ 同态 $\pi_t:Q\to F$，满足 $\|\sigma_M^t|_Q-\pi_t\|\le u(t)$，$u$ 为给定可测上盖，则

$$
           A\le 1+k^2\sup_{|t|<\tau} u(t),\qquad
           H\le k^2\int_{|t|<\tau}\frac{u(t)}{|\sinh(2\pi t)|}\,dt .
$$

确实以 $\pi_t$ 代替首侧后下边是态，逐个矩阵单位的误差不超过 $u(t)$。此例只作充分条件。用整份测量的真空配对直接控制 $A,H$ 可以避免逐个矩阵单位付费。对近似的网格几何，本稿没有从小的区域位移导出 $u(t)$。特别是靠近零模时间处还须有足够的衰减。
