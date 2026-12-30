# 一枚固定点与末次返回

ising-10，Lacia。采用[首态的带边系数 (1)–(2)](anchor.md)、02 [原格回归 (3)](../../20261211-ising-c4-02-entropy/balance/return.md)及其上游的 07 局部长度稿。模型、全部目标和单位见[入口](../ATTEMPT.md)。以下是条件归约，未证明所需首态假设。

## 二分

$\mathcal K$ 是选定单位的全部实际切线紧集，$\mathcal F$ 为其中的全尺度固定点，$\mathcal K_0$ 如带边稿，包含所有固定点。按共同换元看作同一长度流 $\sigma_s$，$s$ 增大对应原格半径放大。假定
$$
                        \mathcal K=\mathcal K_0 .                    \tag{1}
$$
特别，[对角与一次变化 (1)](tangent.md)逐条成立就足够。则
$$
   \boxed{\quad
      \mathcal F\ne\varnothing
       \quad\Longleftrightarrow\quad
       \text{完整 Comparator C}.
       \quad}                                                       \tag{2}
$$
此外若 C 失败，所有完整轨道均无固定聚点。写
$$
          \mathcal O=\bigcup_{X\in\mathcal K}\omega(X).
$$
存在 $\delta>0$ 使
$$
          \sup_{Y\in\overline{\mathcal O}} |c(Y)|\le1-\delta.         \tag{3}
$$
(3) 用到下文的共同失配论证，不能仅由各自的严格上盖取上确界。

## 末次返回

若所有切线均为固定点，用[07 固定点选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及[单位归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)即得 C。否则若 $\mathcal F\ne\varnothing$，取 02 [回归稿 (3)](../../20261211-ising-c4-02-entropy/balance/return.md#近固定点的两条几何性质)的开邻域 $V_0$。以 $Y_n$ 为原格实半径 $e^n$ 的归一律。有整数子列趋向任一给定固定点，因为长度比可取紧子列且极限点固定。也有不在 $\mathcal F$ 的聚点，理由相同，非固定点在任何有限尺度换元后仍非固定。用02 回归稿的紧度量空间中的距离，取足够小的 $b>0$，使 $\mathcal K$ 中到 $\mathcal F$ 距离至多 $b$ 的点留在 $V_0$，且有无穷多次 $Y_n$ 距 $\mathcal F$ 至少 $2b$。

在一列趋于 $\mathcal F$ 的 $Y_{n_j}$ 以前，取末次距离至少 $b$ 的时刻 $m_j$。则 $m_j\to\infty$ 且 $n_j-m_j\to\infty$，后一句因为任何有界滞后的子列仍趋近固定点集。抽取 $Y_{m_j}\to X$，则 $X$ 非固定，而 $\sigma_l X$ 对每个正整数 $l$ 均留在上述 $b$ 邻域。任一正整数时刻的无穷远聚点 $P$ 连同其全部双向整数移动均在 $\overline V_0$。由 02 的 (3)，$P$ 为固定点。此时[带边稿 (2)](anchor.md#结论)迫使 $X$ 固定，矛盾。这个步骤仅对真实的正向回返取末次跨越，不需要对原格迭代取逆。

反之，完整 C 给唯一归一切线，共同换元仍是该切线，故必有固定点。

## 共同失配

假定 (1) 成立而 C 失败。令
$$
      Z_\epsilon(X)=U_\epsilon e^{lP}w_r,\qquad
      r=(\epsilon^{-1}+\epsilon)/\sqrt2,\quad
      l=(\epsilon^{-1}-\epsilon)/\sqrt2.
$$
若 (3) 失效，取 $Y_j\in\omega(X_j)$ 使 $|c(Y_j)|\to1$。在每条 $X_j$ 上沿到达 $Y_j$ 的子列，t16v [倾斜稿 (2)–(4)](../../20261211-tangent-uniqueness/shell/ground/tilt.md)给弱聚点 $z_j$，且由带边稿与 t16v [单点定标 (3)–(6)](../../20261211-tangent-uniqueness/shell/ground/anchor.md)得
$$
     q_j=c(Y_j),\qquad
     |q_j|^2\,\rho_j([0,S])\le N_j(S),\qquad
     \|z_j\|^2\le\|u_{\sqrt2,j}\|^2 .
$$
这些是每一条 $X_j$ 自己的内部空间中的命题。下文先在各自空间估计确定的磁质量窗，再由实欧氏配对取极限，不先拼接不同切线上的光面算子。

记 $L_j=I_j\mathcal B_j^*$，$P_{j,S}=\mathbf1_{\Lambda_j\le S}$，$h_{j,S}=L_j\mathbf1_{[0,S]}$，$D_j(S)=N_j(S)-|q_j|^2\rho_j([0,S])$。由单点稿 (5)，
$$
       D_j(S)=\|c_{j,S}-q_j h_{j,S}\|^2 .
$$
该稿 (6) 的分层积分给任意 $0<a<b<\infty$，
$$
       \int_a^b D_j(S)\,dS\le C_{a,b}(1-|q_j|^2) .                 \tag{4}
$$
确实只需在纵动量 $1\le u\le2$、横动量 $|k|\le1$ 上保留超额项，再在 $[a,b]$ 上用 $2u S e^{-uS^2}$ 的正下盖。$d_j\in[2\alpha,2\beta]$，常数及真磁规范一致。

对 $a\le S<T\le b$，
$$
    |q_j|\|P_{j,S}(h_{j,T}-h_{j,S})\|
                    \le \sqrt{D_j(T)}+\sqrt{D_j(S)} .               \tag{5}
$$
只用 $P_{j,S}c_{j,T}=c_{j,S}$ 和长度支撑。令 $\varphi_{j,t}(R)=(2t)^{-\delta_j} e^{-R^2/(4t)}$，$\delta_j=(d_j-1)/2$，由 t16v 的 (4) 知 $L_j\varphi_{j,t}=I_j e^{-tM^2}$。由 (4)–(5)，对任一固定 $t>0$，
$$
   \int_0^\infty 2S\,
      \|P_{j,S} L_j(\mathbf1_{(S,\infty)}\varphi_{j,t})\|^2\,dS
                          \longrightarrow0 .                      \tag{6}
$$
先把长度窗光滑截在 $[a,b]$。在该区间把它在 $S$ 以上的部分写成 $\mathbf1_{(S,T]}$ 对 $-\varphi'(T)dT$ 的积分，截后窗在 $b$ 处为零。用 (5) 及 Cauchy、(4) 即得。$S<a$ 的贡献可直接用等距性支付 $O(a^2)$，$S>b$ 为零。去掉截断的误差在平方根范数中不超过原长度窗尾部的 $\|R\varphi\|_{L^2(\rho_j)}$，在 $d_j$ 的紧区间上一致消失。

(6) 即 t16w [长度截断 (5)](../../20261211-conformal-locality/escape/length/upper.md)的非负差在纯幂磁质量上的趋零。因 $L_j$ 对较短长度保支撑，左边也就是
$$
   \int R^2|\varphi_{j,t}|^2\,d\rho_j-
                        \|\Lambda_j I_j e^{-tM^2}\|^2 .
$$
第一项为 $\int |(e^{-tM^2})'|^2 d\rho_j$，由 Gamma 积分。故单条高度下的 $D_{X_j}(t,t)\to0$。这些差在 $t$ 的紧正段上一致有界，在零端的增长至多固定幂，在无穷端也至多固定幂，由上式直接取高斯积分。对 $w=1/2$ 用 t16w [线段式 (1)](../../20261211-conformal-locality/light/single.md)，由支配收敛得 $P_{X_j}(1,1/2)\to0$。

为避免对线段原函数先验要求跨切线连续性，也可直接对每个固定 $r>0$、$0<w<1$ 用同一线段式。纯幂时 $D(t,u)$ 在参数表上半正定，见 t16w [型序 (3)](../../20261211-conformal-locality/light/selection.md#第一步纯幂二点且有-2-时选定该切线的整场)。故
$$
   |D_{X_j}(t,u)|\le
           \sqrt{D_{X_j}(t,t)D_{X_j}(u,u)}
                 \le C(tu)^{(1-\delta_j)/2} .
$$
用 $t=w/(4l),u=(1-w)/(4l)$ 后，乘 $l^{1/2}e^{-r^2 l}$ 在 $l\downarrow0$ 至多 $C l^{-1/2+\delta_j}$，在无穷端指数可积。故 $P_{X_j}(r,w)\to0$ 且可在 $w$ 上积分。按[逐切线一次调和矩](../../20261211-conformal-locality/escape/length/average.md)及[调和权的端点消去](../../20261211-conformal-locality/midpoint/harmonic.md)，$I_{1,X_j}(r)\to0$。该矩在每个固定 $r$ 上随切线连续，因远端与近点的去截断误差一致，分离紧集用[应力连续性](../../20261211-conformal-locality/trace/compact.md)。因此任一极限 $X_*$ 在全部正距离均有 $I_{1,X_*}(r)=0$。

此时 $K_{X_*}(r)=r^{-d_*}$，将一次调和矩稿 (2) 的 $D$ 取为 $d_*/2$，平滑幂核的导数为零，左端整项为零。按该式的严格性，$X_*$ 为固定点，与 (2) 及 C 失败矛盾。证得 (3)。

## 适用范围

故在上述候选链及附加首态条件下，若 C 仍失败，切线紧集中可以取一个没有固定点的极小闭不变集，其上二点具有完全相同的幂且首态的归一磁幅度一致缺失固定正量。幂在每条轨道上不变，在极小集上由连续性恒定。没有从实际 Ising 无条件证明 (1)，也尚未排除这一种极小集。
