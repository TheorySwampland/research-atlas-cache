# 一份磁样本同时读出所有奇异坐标

## 1　结论

用[嵌套分隔网格](wallentropy.md)、[精确条件核](wallsew.md)、[两面识别 (3)](wallgraph.md)及其候选前提。给定固定端 $Q$ 及磁单位，网格不依赖实际 $v$。每档仅使用新加的 $N_n\asymp r_n^{-3}$ 对双球，$r_n$ 为外半径。记其中心 $z_i$，读数取
$$
       T_{ia}=r_n^{k_a}\big(O_{a,\rho r_n}(z_i)-O_{a,r_n}(z_i)\big),
       \qquad
       V_{n,a}=\frac{\sum_{i=1}^{N_n} T_{ia}}{d_a r_n^{p_a}N_n},
       \qquad
       \sigma_a^2=\|O_{a,1}\|_2^2(\rho^{-2k_a}-1).
$$
这些都是给定 $Q$ 后确定的有界单球测试的线性组合，$d_a>0$ 见该稿。按下面的纸面候选，在 $X_v$ 下
$$
 \boxed{\begin{array}{ll}
    k_a>3/2:& V_{n,a}\to v_a\quad\text{几乎处处且二次收敛},\\
    k_a=3/2:& N^{-1}\sum_{n\le N}V_{n,a}\to v_a
                               \quad\text{几乎处处且二次收敛}.
       \end{array}}                                                \tag{1}
$$
因此[相对熵 (3)](wallentropy.md)的互奇异一侧也成立。即使存在更高的未知坐标，也无须按维数从高到低逐项估计扣除。

还可读出一档的极限噪声。对所有基元同时有
$$
  \boxed{\quad
    \left(\frac{1}{\sqrt{N_n}}
       \sum_i(T_{ia}-d_a r_n^{p_a}v_a)\right)_a
         \ \Longrightarrow\ \mathcal N(0,\operatorname{diag}(\sigma_a^2)).
     \quad}                                                        \tag{2}
$$
等号 $k_a=3/2$ 的信息须靠越来越多档积累。这里不主张整份磁似然本身已经满足渐近正态展开。

## 2　条件偏移

省略档号记 $r=r_n$。同时给定所有新双球外的磁资料 $\mathcal F_n^-$，它含旧网格。由真球面分隔，各新内面条件独立，其条件律只看各自大球面。按单位坐标读大球面 $S_i$，记 $m_{ia}=E_{X_v}[T_{ia}\mid\mathcal F_n^-]$。将[精确条件核 (1)](wallsew.md)在系数 $\delta_r v$ 处展开（原点一阶 Taylor），得
$$
   m_{ia}=\sum_b r^{p_b}v_b D_{ab}(S_i)+O_{L^m(X_v)}(r^{2p_*}),
       \qquad E_Q D_{ab}=d_a\mathbf1_{a=b}.                         \tag{3}
$$
$D_{ab}$ 为单位二球面条件均值的一阶系数。具体是把 $T_a$ 乘 $U^{Q,b}_{S,U}(B_1)-U^{Q,b}_S(B_1)$ 后在 $Q$ 下条件至 $S$。它是偶读数，有所有有限次矩，均值由[两面识别 (3)](wallgraph.md)给出。余项来自[壁核 (1)](uvspherewall.md)和分母负矩。按[一致短端 (1)](wallgraph.md)，$E_{X_v}D_{ab}=E_Q D_{ab}+O(r^\nu)$。

对任意这类一致二次有界的偶球面读数，在网格平均里的中心化二次范数至多 $C r^\lambda$，任取 $1<\lambda<\min(d_-,3/2)$。相距 $j r$ 的两球，先分别条件到固定小比例间距的互离外球，条件独立和偶传递各付 $Cj^{-d_-}$，故协方差至多 $Cj^{-2d_-}$。壳计数 $C(1+j)^2$ 即得。由此
$$
   \left\|\frac1{N_n}\sum_i m_{ia}-d_a r^{p_a}v_a\right\|_2
       \le C\left(r^{2p_*}+r^{p_*+\nu}+r^{p_*+\lambda}\right).
                                                                    \tag{4}
$$
三项指数都严格大于二，故除以 $r^{p_a}$ 后仍可逐档绝对求和。这也是更高坐标不会污染低坐标的原因。

## 3　剩余噪声

$T_{ia}$ 一致有界。逐档平均的中心噪声除以 $d_a r^{p_a}$ 后二次矩至多 $C r^{3-2p_a}$。$k_a>3/2$ 时按档求和即可。等号时它是相对各档依次揭晓的鞅差，因 $\mathcal F_n^-$ 含前面所有双球面，且 $m_{ia}$ 只读本档外球面。将第 $n$ 档除以 $n$，平方可和，鞅收敛和 Kronecker 引理给平均趋零，二次收敛由正交性。与 (4) 合并得 (1)。

对二阶条件矩，(3) 的同一方法先在 $Q$ 下取 $E_Q[T_a T_b\mid S_i]$，余量在一次矩中为 $O(r^{p_*})$。前者有界且翻号偶，按上面协方差估计和换律，网格平均在概率下趋于 $\sigma_a^2\mathbf1_{a=b}$。条件均值乘积的平均趋于零。因此给定 $\mathcal F_n^-$ 后，任一线性组合的中心独立和除以 $\sqrt{N_n}$，其条件特征函数趋于相应高斯特征函数。直接逐项 Taylor，三阶余项和为 $O(N_n^{-1/2})$。撤条件再以 (4) 消去偏移，得到 (2)。
