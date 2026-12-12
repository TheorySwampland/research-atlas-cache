# 热宽时间涂抹的有序相关

沿用[柱应力矩阵 (1)–(4)](charge.md)及[闭圈连通估计 (1)](thermal-cluster.md)。$t$ 是小的正逆温。令
$$
   \rho=e^{-tD}/Z(t),\qquad
   \omega(B)=\operatorname{Tr}(\rho B),\qquad
   \sigma_a B=e^{-atD}B e^{atD}.
$$
最后一式按能带矩阵读取。采用时间涂抹
$$
    \mathcal S_t B=
        \frac{1}{2\sqrt\pi}\int_{\mathbb R}
                          e^{-v^2/4} e^{ivtD} B e^{-ivtD}\,dv .
$$
矩阵元乘子为 $e^{-t^2(E_i-E_j)^2}$。对 $a$ 在任一固定复紧集，$\sigma_a\mathcal S_t B$ 把高斯权换成带复位移的高斯，绝对值至多 $C e^{-c v^2}$。在 $B$ 是应力矩阵时，这些均为[能量光滑域上的算子](charge.md#涂抹后的能量控制)。

取 $N$ 个分量 $\Sigma_i=S_{\mu_i\nu_i}(n_i)$，实局部正交标架。以通常分拆定义有序累积量 $\kappa_\omega$，每个子集的乘积保留原先的顺序。设 $d$ 是 $n_i$ 在单位球上的直径。对固定 $N\ge2$ 和任意 $M<\infty$，
$$
   \boxed{\quad
    \left|\kappa_\omega
             \big(t^3\sigma_{a_i}\mathcal S_t \Sigma_i:1\le i\le N\big)
               \right|
                           \le C_{N,M}(1+d/t)^{-M}.
                    \quad}
 \tag{1}
$$
单个归一插入均值有共同上盖。这里 $a_i$ 只需在固定复紧集，常数允许依赖它。$n_i$ 可重合。以下的 Gaussian 时间卷积是谱估计，不涉及任何数值抽样。

## 保持正实时间间隙

取 $p$ 为大于 $4N$ 的固定偶数。令 $\|\cdot\|_p$ 为 Schatten 范数。由 (1) 的反射号（见[矩阵稿](charge.md)），每枚 $\Sigma$ 乘 $1$ 或 $i$ 为 Hermitian，故
$$
               \|\rho^{1/(2p)} t^3\Sigma\rho^{1/(2p)}\|_p\le C_p .
 \tag{2}
$$
确实 $p$ 次幂迹是同一分量等距 $t/p$ 放置的欧氏热矩乘 $t^{3p}$ 及相位。用[点代表 (1)](stress.md)在半径 $c_p t$ 的小球取上盖即得。矩阵的正时间乘积由[柱矩阵](charge.md)确定。若在若干分量之间保留总和为一、每份至少 $1/p$ 的 $\rho$ 实幂，且各分量可在实时间独立酉演化，乘积迹有不依实时间的上盖。每枚两侧各取 $1/(2p)$，剩余 $\rho^\gamma$ 的 $1/\gamma$ 范数为一，用 Schatten Hölder 即可。对能量求和可先截带再取极限，保留严格正余量时一切在复时间小邻域内正常收敛。

选 $\lambda_i=(N-i)/N$，按给定次序令每枚归一插入作移位 $\sigma_{-\lambda_i}$。在 $\omega$ 的乘积中这给各枚之间及首尾相接处皆为 $1/N$ 的正实幂间隙。去掉部分插入只会合并间隙。对一组实数 $b_i$，$\max|b_i|\le1$，将每枚再沿实时间移 $t b_i z$，其中 $z$ 为复参数。对 $|\operatorname{Im} z|\le c_N$，实间隙仍大于 $1/p$。故按原次序取的所有子矩以及累积量 $G(z)$ 同时有共同上盖，并在条带内全纯。

## 从欧氏直径到实时间

在 $z$ 纯虚且 $|\operatorname{Im}z|\le c_N$ 时，有统一
$$
                         |G(z)|\le C_N e^{-c'_N d/t} .
$$
因为这些时刻保留了固定比例的欧氏正间隙，点可由物理时间尺度 $t$ 下的小球代表，$t^3$ 正好抵消点的代价，直接用[热圈连通界](thermal-cluster.md)。对实 $v\ge0$ 得
$$
                     |G(v)|\le C_N
                       \exp\big(-c'_N e^{-C'_N v}d/t\big).
 \tag{3}
$$
例如将 $G$ 除以共同上盖，取模对数，在右半条带用
$-c'_N(d/t)e^{-\pi\operatorname{Re} z/(2c_N)}
           \cos(\pi\operatorname{Im} z/(2c_N))$
作调和上盖。在有限长条窗口先加上远端余量，再增长窗口即可。这一步只移动**一个**复参数，方向 $(b_i)$ 可随实际实时间组选择。

## 移回所需矩阵次序

为计算 (1)，第 $i$ 枚从 $\sigma_{-\lambda_i}\Sigma_i$ 起步，把 $\sigma_{a_i+\lambda_i}\mathcal S_t$ 表为实时间卷积。高斯核的傅里叶变换精确给该矩阵乘子，例如 $e^{-u^2-bu}$ 对应 $(2\sqrt\pi)^{-1}\exp(-(v-i b)^2/4)$ 与 $e^{ivu}$ 的积分。先以有限能带核对每个子乘积，使用共同的 $\lambda_i$，未出现的卷积核积分为一。以 (2) 支配正间隙表达式，用[涂抹图范数 (3)](charge.md)支配其余有限能带极限。于是整个有序累积量也可一次卷积。对 $\mathbf v=(v_i)$，取 $v=\max |v_i|,\ b_i=v_i/v$ 代入 (3)。由
$$
           e^{-c e^{-C v} d/t}\le C_M e^{M C v}(1+d/t)^{-M}
$$
及高斯权的全部线性指数矩，得到 (1)。全程不在没有时间涂抹的矩阵之间直接取消正时间间隙。
