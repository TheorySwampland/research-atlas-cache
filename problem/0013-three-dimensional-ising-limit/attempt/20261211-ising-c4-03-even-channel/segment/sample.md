# 从任意多次采样到随机概率的二次输运

本端 ising-03，Lacia。下述引理只用普通概率测度，不涉及算子。其有限光面用法见[有限正光面](face.md)。

## 引理

用 $W_2$ 表 $\mathbb R^d$ 上的二次 Wasserstein 距离，用 $\mathbb W_2$ 表以 $W_2$ 为底距离的 $\mathcal P_2(\mathcal P_2(\mathbb R^d))$ 上的同一距离。设 $s$ 在开实区间内，$P_s$ 为这一空间内的曲线，即
$$
       \int\!\int |x|^2\,d\rho(x)\,dP_s(\rho)<\infty
$$
在每个 $s$ 成立。记第 $n$ 份条件独立采样的联合分布为
$$
                   \pi_s^n=\int\rho^{\otimes n}\,dP_s(\rho).
$$
设 $a(s)\ge0$ 局部可积，且对每个正整数 $n$ 及每个实 $F\in C_c^\infty((\mathbb R^d)^n)$，$s\mapsto\pi_s^n(F)$ 局部绝对连续，几乎处处有
$$
         \left|\frac d{ds}\pi_s^n(F)\right|
             \le \sqrt{n\,a(s)}
                       \left(\pi_s^n(|\nabla F|^2)\right)^{1/2}.
                                                                    \tag{1}
$$
梯度平方是所有 $n$ 个坐标的梯度平方和。例外集可依赖测试。则对 $s<r$，
$$
       \boxed{\quad
               \mathbb W_2(P_s,P_r)
                     \le\int_s^r \sqrt{a(t)}\,dt .
              \quad}                                                \tag{2}
$$
若 $s,r>0$ 且 $a(t)=2k'(t)/(b_*t^2)$，$b_*>0$，$k$ 单调不减且局部绝对连续，则特别有
$$
        b_*\,\mathbb W_2(P_s,P_r)^2
                \le 2(1/s-1/r)\big(k(r)-k(s)\big).                 \tag{3}
$$
这一步为 Cauchy。对不减 $k$，只要 (1) 和局部绝对连续的采样期望仍成立，允许 $k$ 本身有奇异增量，因为 $\int_s^r k'\le k(r)-k(s)$。在 (1) 中只检查实光滑紧支张量乘积的**有限和**也足够。由大盒内 Fourier 截断再乘紧窗，可在一阶范数中逼近各 $F$，先对时间积分 (1) 再取极限即可。

## 采样空间的二次代价

固定 $n$，缩写 $\pi_s=\pi_s^n$。曲线对紧支连续测试连续，因各时刻是概率，故也弱连续。先证
$$
                W_2(\pi_s,\pi_r)^2
                     \le n(r-s)\int_s^r a(t)\,dt .                 \tag{4}
$$
对光滑、空间共同紧支的时变实测试 $\phi(t,x)$，有
$$
 \pi_r(\phi(r))-\pi_s(\phi(s))\le
     \int_s^r\pi_t\!\left(\partial_t\phi+\tfrac12|\nabla\phi|^2\right)dt
                    +\frac n2\int_s^r a(t)\,dt .                   \tag{5}
$$
对有限时间张量和可在空间因子的有理线性组合上同时使用 (1)，再按系数连续性换成各时刻的实系数。加上时间导数项，用 $2uv\le u^2+v^2$ 即得。一般光滑测试作时空一阶一致逼近。对本身、时间及空间一阶导数均有界的光滑测试，以扩大空间紧窗截断再在 (5) 中作有界收敛。

给有界 Lipschitz 函数 $g$，令
$$
      Q_\tau g(x)=\sup_y\{g(y)-|x-y|^2/(2\tau)\},\qquad
                       \phi(t,x)=Q_{r-t}g(x)\quad(t<r).
$$
$Q_0g=g$。由先给 $y$ 平移可知 Lipschitz 常数不增，又 $0\le Q_\tau g-g\le\tau\operatorname{Lip}(g)^2/2$。对中间坐标配方得半群公式。因此 $\phi$ 在时空上 Lipschitz，并有
$$
                \phi(t+h,x+hv)\le\phi(t,x)+h|v|^2/2
                           \quad(0<h<r-t)
$$
对任意恒向量 $v$ 成立。在闭内时间段作时空非负光滑卷积，所得光滑 $\phi_\epsilon$ 满足相同不等式。令 $h\downarrow0$，优化 $v$ 得
$\partial_t\phi_\epsilon+|\nabla\phi_\epsilon|^2/2\le0$。用 (5)，先在 $[s,r']$，$r'<r$，送卷积半径至零，再令 $r'\uparrow r$，得到
$$
          \pi_r(g)-\pi_s(Q_{r-s}g)\le \tfrac n2\int_s^r a(t)\,dt .
                                                                    \tag{6}
$$

为核对 (4) 的常数，写 $\tau=r-s$。上述左侧取上确界是 $W_2(\pi_s,\pi_r)^2/(2\tau)$。一侧用任意耦合积分即可。另一侧先两端均为半径 $R$ 球内的有限离散概率。有限运输线性规划的对偶为最大化
$\sum_j g_j\pi_r(y_j)-\sum_i h_i\pi_s(x_i)$，
约束 $g_j-h_i\le |x_i-y_j|^2/(2\tau)$。平移所有系数使 $\min h_i=0$。取
$$
       g(y)=\min\!\left(2R^2/\tau,\
                       \min_i\{h_i+|x_i-y|^2/(2\tau)\}\right).
$$
它满足 $g(y_j)\ge g_j$、$Q_\tau g(x_i)\le h_i$，且有界、Lipschitz 常数至多 $2R/\tau$，故足以达到有限对偶值。一般概率先投影到半径 $R$ 球，再以球内有限网在 $R^{-2}$ 精度逼近。两端的 $W_2$ 误差均趋零，平均位移乘 $R$ 亦趋零，由 $R(|x|-R)_+\le |x|^2\mathbf1_{|x|>R}$ 即得。故刚才所取 $g$ 与 $Q_\tau g$ 的积分误差均趋零。由此可用 (6) 得 (4)。

## 经验概率

映射
$$
              (x_1,\ldots,x_n)\longmapsto
                          n^{-1}\sum_i\delta_{x_i}
$$
从 Euclidean 距离到 $W_2$ 的 Lipschitz 常数至多 $n^{-1/2}$，用同编号耦合即可。设 $\widehat P_s^n$ 为 $\pi_s^n$ 的推前。按 (4)，
$$
             \mathbb W_2(\widehat P_s^n,\widehat P_r^n)^2
                            \le (r-s)\int_s^r a(t)\,dt .
$$
对每个固定 $\rho\in\mathcal P_2(\mathbb R^d)$，从该概率独立抽取 $n$ 次后，经验概率到 $\rho$ 的期望距离平方趋零。确实先把 $\rho$ 用有限值映射作均方误差任意小的逼近，经验概率用同一份样本随之搬运，期望代价不超过同一均方误差。有限值时每个频数比例的均方误差至多 $1/(4n)$，总变差乘有限直径平方控制运输代价。恢复任意 $\rho$ 后，原期望距离平方至多 $4\rho(|x|^2)$，由经原点的三角不等式即可。故在 $P_s$ 下可用支配收敛，得到 $\mathbb W_2(\widehat P_s^n,P_s)\to0$。于是
$$
                \mathbb W_2(P_s,P_r)^2
                              \le (r-s)\int_s^r a(t)\,dt .
$$
最后将区间等分，用三角不等式，右端变为各小段上 $a$ 的平均值开平方再积分。分片平均在 $L^1$ 中收敛，平方根在 $L^2$ 中收敛，由此得 (2)。本引理不假设不同时间的读数存在给定的联合概率。
