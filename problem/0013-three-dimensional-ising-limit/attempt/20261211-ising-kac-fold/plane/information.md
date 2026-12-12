# 不同律迫使正向互信息超过每个固定的对数倍数

在[反向熵稿](reverse.md)中，$D_{\rm f}=I((U_A,V_A);(U_B,V_B))$ 始终是 $o(\lambda)$。这里给出更细的下盖，所用输入是[无穷秩](rank.md)及[桥的曲率 (4)](../transport/score.md)。$\lambda$ 指桥强度，$s$ 是两份面报告的共同信号因子，均使用固定探针标准差作单位。

**结论。** 两条切线不同，则
$$
 \boxed{\qquad
 \lim_{s\downarrow0}
       \liminf_{n,\lambda\to\infty}
      \frac{I(V_A;U_B\mid U_A)}{\log\lambda}=+\infty .
 \qquad}                                                            \tag{1}
$$
因此 $D_{\rm f}$ 亦有同一下盖。内极限对两条收敛格距列和任意共同趋强的桥成立。更精确地说，任给 $N$ 与 $0<\epsilon<1$，对每个充分小的固定 $s>0$，当 $n,\lambda$ 都充分大时
$$
 I(V_A;U_B\mid U_A)\ge (1-\epsilon)\tfrac N2\log\lambda-C_{s,N,\epsilon}.
                                                                         \tag{2}
$$
其中 $N$ 枚输入、输出测试可分置两半内任意预设的非空小圆盘。即使只读这 $N$ 枚输出，并把第一层除这 $N$ 枚输入外全给出，条件互信息也有 (2) 的下盖。$s$ 的上限及常数可依赖两枚切线与小圆盘。

## 降到有限个输入坐标

取[无穷秩 (1)](rank.md)的 $N$ 个正交输入 $g_j$ 与输出 $f_i$。在共同细化中额外补齐所需的有限个测试方向，逐半分别补。新坐标在两个边际都只是正交补纯噪声，按同一 $\lambda$ 的纯高斯桥独立接入，原两半的条件互信息不变。记 $b=(U(g_j))_{j=1}^N$，$w$ 为 $U$ 的其余坐标，含全部 $U_A$。令
$$
    Y=s^{-k}(V(f_i))_{i=1}^N,\qquad
    u(b,w)=E[Y\mid U] .
$$
链式法则给 $I(V_A;U_B\mid U_A)\ge I(Y;b\mid w)$。由两侧曲率界，
$$
     E[\|Y-u(b,w)\|^2\mid U]\le C_N s^{-2k}/\lambda .              \tag{3}
$$
$D_bu=s^{-k}D_{n,\lambda}$ 正是[无穷秩 (4)](rank.md)的矩阵。给定 $w$ 后 $b$ 的密度记为 $p_w$。第一边际负对数密度 Hessian 在 $[I/2,I]$ 内，故条件密度也如此。令 $b_w$ 为其众数。以众数处的二次 Taylor 界再归一化即得
$$
 c_N e^{-\|b-b_w\|^2/2}\le p_w(b)
                  \le C_N e^{-\|b-b_w\|^2/4}.                       \tag{4}
$$
无条件下 $b$ 的二次矩一致有界，由 (4) 故众数也如此。可先固定充分大的 $R$，使 $|b|>R$ 或 $|b_w|>R$ 的总概率小于 $\epsilon/5$。

## 一致的有限分块与局部逆

证明存在有限个标签 $\ell(b,w)$，标签零以外的每一块在固定 $w$ 下均满足
$$
    |u(b,w)-u(b',w)|\ge c\,|b-b'|
                      \qquad(\ell(b,w)=\ell(b',w)\ne0),             \tag{5}
$$
且 $\Pr(\ell=0)\le\epsilon$。$c>0$ 和标签数可选为与 $n,\lambda$ 无关。仅有几乎处处 Jacobian 可逆并不能直接给一致分块，下面说明怎样从 (4) 和跨区导数的强逼近得到。

由于 $Z_N$ 在标准白噪声下几乎处处可逆，取 $a>0$ 使其最小奇异值 $\le 5a$ 的概率小于 $\epsilon/10$。按任意预定二次精度取矩阵值有限坐标多项式 $P_0$ 逼近 $Z_N$。用[无穷秩 (4)](rank.md)，先定充分小的 $s$，再让 $n,\lambda$ 足够大，使
$$
  E\|D_bu-P_0(U)\|_{\rm HS}^2\le\eta^2,\qquad
  \Pr(\sigma_{\min}(P_0(U))< 3a)<\epsilon/4.                         \tag{6}
$$
$\eta$ 可以任意小，先按 $N,R,a,\epsilon$ 选，后定 $P_0$ 与 $s$。第二项由有限读数趋于标准白噪声及固定多项式连续性，坏集先用 $\le 3a$ 的闭集上盖。将 $P_0(U)$ 写成 $P_0(b,d)$，其中 $d$ 只是余部 $w$ 中某个固定有限维投影，可在一开始补齐所有这些方向。取 $R'$ 大使 $|d|>R'$ 的概率小于 $\epsilon/5$。在 $|b|\le R+2,|d|\le R'$ 上记 $P_0$ 对 $b$ 的 Lipschitz 常数为 $L$。

对每个 $|b_w|\le R$，在 $b$ 空间取
$$
        e_w(b)=\mathbf1_{\{|b|\le R+2\}}\|D_bu(b,w)-P_0(b,d)\| .
$$
记 $\mathcal M e_w$ 为所有以 $b$ 为心的球上的 Lebesgue 平均上确界。则
$$
  \Pr\{|b_w|\le R,\ \mathcal M e_w(b)>\tau\}
                      \le C_{N,R}\eta^2/\tau^2 .                   \tag{7}
$$
事实上超水平集的 Lebesgue 测度至多为 $C_N\tau^{-2}\int e_w^2$，可对任意紧子集取有限球覆盖，按半径从大到小保留不交球，三倍球覆盖原并，对保留球用 Cauchy。再由 (4) 在识别坏集概率时用全局密度上界，在积分 $e_w^2$ 时用 $|b|\le R+2$ 内的密度下界，最后用 (6)。

若 $|b|,|b'|\le R$，$\rho=|b-b'|\le1$，且 $|d|\le R'$，则
$$
  |u(b',w)-u(b,w)-P_0(b,d)(b'-b)|
     \le C_N\rho\big(\mathcal M e_w(b)+\mathcal M e_w(b')+L\rho\big).
$$
确实先扣线性函数 $P_0(b,d)b'$，对从两端连到中点为心半径 $\rho/2$ 球内的同一个点的两段积分导数，再将该点均匀平均。沿线段比例 $t$ 的中间点落在对应端点半径 $t\rho$ 球内，分布密度至多为该球均匀密度的 $2^N$ 倍，正好由相应的最大函数支付。桥的条件均值在有限坐标下光滑。

取 $\tau$ 使 $2C_N\tau<a$，取 $\eta$ 使 (7) 小于 $\epsilon/5$。再把 $|b|\le R$ 分成有限块，直径至多一且 $C_N L\rho<a$。将上述所有坏集标记为零，其余按所在块标记。由 (6) 最小奇异值与前项估计得到 (5)，可取 $c=a$。总坏概率至多为 $\epsilon$。选取 $\eta$ 不依赖多项式的梯度界，故没有先后依赖问题。

## 从分块导出信息量

固定 $w$ 与一个概率 $q_j(w)>0$ 的非零标签 $j$。由 (4) 的上界，
$$
       h(b\mid w,\ell=j)\ge\log q_j(w)-\log C_N .
$$
在给定 $w,\ell=j,Y$ 后取两份独立后验样本 $b,b'$，由 (5) 及 (3)，
$$
      E[\operatorname{tr}\operatorname{Cov}(b\mid w,\ell=j,Y)
                                                   \mid w,\ell=j]
      \le C_N c^{-2}s^{-2k}/\lambda .
$$
这是后验样本的平方差均值的一半，用 $u(b,w)-u(b',w)$ 控制，再扣同一个 $Y$。因标签完全由输入决定，(3) 的逐输入上界在各标签上均保留。由高斯熵上界及 Jensen，得
$$
          I(Y;b\mid w,\ell=j)
             \ge\tfrac N2\log\lambda+\log q_j(w)-C_{N,s,c}.
$$
标签零只取下盖零。按 $q_j(w)$ 平均时，标签费用不超过有限标签数的对数。由 $I(Y;b\mid w)\ge I(Y;b\mid w,\ell)$ 得 (2)。再取任意 $N$ 即得 (1)。

[同律稿](equal.md)处理另一方向。此处没有交换 $s$ 与 $\lambda$ 的极限，也没有给一个任意固定 $s$ 上的无穷下盖。
