# 游走部分上有有限迹积分的不变测度

本页的目的是将**不见于任何不变概率的非定常轨道**也送入伸缩平均。依赖[局部停留](length.md)、[单倍率控制](trace.md)、[本端排慢漂稿](../sphere/conjugacy.md)及其上游候选输入。这里没有证明所得不变测度不存在。

## 主张

在实际磁切线的紧集 $\mathcal K$ 中以 $\mathcal F$ 表尺度协变切线，$\mathcal U=\mathcal K\setminus\mathcal F$，伸缩流为 $\sigma_t$，$B(X)=b_X(1)$ 为应力迹二点。若 Comparator C 失败，则存在支在 $\mathcal U$ 上的非零、伸缩不变的正 Radon 测度 $\mu$ 和常数 $0<r<1$，使
$$
       \boxed{\qquad \int_{\mathcal U} B\,d\mu=1,\qquad
                    \int_{\mathcal U} B^{r/2}\,d\mu<\infty .\qquad} \tag{1}
$$
具体地，测度定义在开子集 $\mathcal U$ 上，在 $\mathcal K$ 上延拓时给 $\mathcal F$ 零质量，允许在 $\mathcal F$ 的每个邻域有无穷质量。它是 $\sigma$ 有限的。对于有限组分离磁矩 $M_{\mathbf f}$ 的任何 $C^1$ 函数 $G$，记 $\dot G(X)=\partial_t G(\sigma_t X)|_{t=0}$，还有
$$
      \int_{\mathcal U}(|\dot G|+|\dot G|^r)\,d\mu<\infty,\qquad
      \int_{\mathcal U}\dot G\,d\mu=0 .                             \tag{2}
$$
函数只需在实际读数的紧值域附近有定义。式 (2) 的最后一项不单由无穷测度的不变性给出，它包含对入口和出口的平衡。

不使用[固定倍率的 Lipschitz 加强](regular.md)时，(1) 仍成立于某个 $1<r<2$，且 $|\dot G|^r$ 可积。此时不主张 (2) 的另外两项。

## 二择

若某个伸缩不变概率给 $\mathcal U$ 正质量，限制到 $\mathcal U$ 后按 $B$ 的正积分归一，即得 (1)–(2)，因为 $B,\dot G$ 连续有界。否则下文始终假设全部不变概率集中在 $\mathcal F$。这保证[单倍率稿 (P)](trace.md)并且 $\mathcal F$ 非空。若 $\mathcal U$ 为空，[本端条件主稿](../sphere/conjugacy.md)给 C，故 C 失败蕴涵 $\mathcal U$ 非空。

取[停留稿](length.md)的 $b,\tau$、原格列 $Y_h=Y_{R_0 b^h}$（$h\ge0$，中心采样）、$r<1$。以下先对离散时间作平均。取[单倍率稿 (1)](trace.md)的有限表 $\mathcal P$，令
$$
 \begin{aligned}
   d_h &=\max_{\mathbf f\in\mathcal P}
                |M_{\mathbf f}(Y_{h+1})-M_{\mathbf f}(Y_h)|,\qquad
              D_h=\sum_{k\ge0}e^{-c|k-h|}d_k,\\
   D(X)&=\sum_{k\in\mathbb Z}e^{-c|k|}
       \max_{\mathbf f\in\mathcal P}
                |M_{\mathbf f}(\sigma_{(k+1)\tau}X)
                        -M_{\mathbf f}(\sigma_{k\tau}X)| .
 \end{aligned}                                                       \tag{3}
$$
$c>0$ 取足够小，使[单倍率稿 (1)、(8)](trace.md)均可用此权。$D$ 是 $\mathcal K$ 上的有界连续函数，恰在 $\mathcal F$ 为零，并且
$$
   \sup_{0\le s\le\tau}\big(\sqrt{B(\sigma_s X)}
                   +|\dot G(\sigma_s X)|\big)\le C_G D(X).         \tag{4}
$$
若 $h_i\to\infty,\ Y_{h_i}\to X$，则 $D_{h_i}\to D(X)$，因每个固定倍率的测试窗换元和矩收敛以及统一指数尾。令 $L_N=\sum_{h=0}^{N-1} D_h$，则 $L_N\to\infty$。确实，$\mathcal U$ 中一条切线来自某个实半径列，写各半径为 $R_0 b^{h_i}e^{s_i}$，$s_i\in[0,\tau)$。取 $s_i$ 和 $Y_{h_i}$ 共同收敛的子列，后一极限仍在 $\mathcal U$，从而 $D_{h_i}$ 有正下界。

## 比时间平均更强的上盖

对每个固定 $G$，存在常数使
$$
 \begin{aligned}
      \sum_{h<N} D_h^r &\le C(1+L_N),\\
      \sum_{h<N}|G(Y_{h+1})-G(Y_h)|^r &\le C_G(1+L_N).
 \end{aligned}                                                       \tag{5}
$$
若函数只在极限读数附近有定义，在前面有限项任意有界延拓即可。为证，取[停留稿 (3)](length.md)的 $\varepsilon$。充分晚且 $d(Y_h,\mathcal F)\ge\varepsilon$ 时必有 $D_h\ge c_\varepsilon>0$，否则取极限矛盾。坏时刻数目至多 $C(1+L_N)$，将其删除，余下最多有同阶数目的整数区间。每个区间内部的相邻步用停留稿 (3)，坏时刻及区间端点的代价有界。有限表及 $G$ 的一阶导数界，给 $\sum_{h<N}d_h^r$ 与第二行的结论。对 (3) 中的指数卷积再求和，$r<1$ 用次加性，$r>1$ 的弱版本用 Jensen，区间以外的未来尾只付固定代价。得第一行。

## 去掉固定点并恢复测度

取概率 $\eta_N=L_N^{-1}\sum_{h<N} D_h\delta_{Y_h}$ 的一个弱极限 $\eta$。它在 $\mathcal K$ 上。由 (5) 及 $r<1$，
$$
    L_N^{-1}\sum_{D_h<\delta,\ h<N}D_h
                          \le C\delta^{1-r}(1+1/L_N).
$$
连同 $D_{h_i}\to D(X)$ 的性质，这给 $\eta(\mathcal F)=0$。更直接，可将 $D_h$ 作为额外的有界实坐标，任何联合极限都集中在 $X\mapsto D(X)$ 的图上。对 $\min(M,D_h^{r-1})$ 用连续截断，在零处取 $M$，再令 $M\to\infty$，得 $\int D^{r-1}\,d\eta<\infty$。

定义 $\mu_0=D^{-1}\eta$ 于 $\mathcal U$ 上，则
$$
                 \int D\,d\mu_0=1,\qquad
                 \int D^r\,d\mu_0<\infty .                         \tag{6}
$$
在 $\mathcal U$ 的任一紧子集上 $D$ 有正下界，故局部有限。$\mu_0$ 对 $\sigma_\tau$ 不变。对任意有紧支撑的连续测试 $\varphi$，在 $\mathcal F$ 补零，连续延拓到原格尾的紧闭包，选成在 $\mathcal F$ 的一邻域恒零。因前述联合极限性质，若 $D_h$ 充分小、$h$ 充分晚，则 $\varphi(Y_h)$ 和 $\varphi(Y_{h+1})$ 都为零。因而
$$
   \int (\varphi\circ\sigma_\tau-\varphi)\,d\mu_0
          =\lim_N L_N^{-1}\sum_{h<N}
                       (\varphi(Y_{h+1})-\varphi(Y_h))=0
$$
沿选定子列成立。左至右的转换可先在 $D_h$ 的正下界以上以 $1/D_h$ 乘回，$\sigma_\tau$ 的连续性与原格换元给所需联合收敛。

对 $G$ 同理有
$$
                  \int (G\circ\sigma_\tau-G)\,d\mu_0=0 .           \tag{7}
$$
确实尾段 $D_h<\delta$ 的 $|\Delta G_h|=|G(Y_{h+1})-G(Y_h)|$ 在 $\delta\downarrow0$、$h$ 足够晚时一致趋零，否则取子列得到 $\mathcal F$ 中相邻读数不同。若上盖为 $u$，则 $|\Delta G_h|\le u^{1-r}|\Delta G_h|^r$。由 (5) 得归一后这部分和的上极限至多 $C_G u^{1-r}$。极限积分的绝对可积性由 (4)、(6) 给出。故可在 $D_h$ 上先加连续截断再去掉，所得的原格和按自身望远镜，证明 (7)。

## 连续伸缩及弱版本

令 $\mu_*=\tau^{-1}\int_0^\tau(\sigma_s)_*\mu_0\,ds$。连续流的合成及 $\mu_0$ 的离散不变性给全部实时间的不变性。对 $\mathcal U$ 中的紧集，其在 $s\in[-\tau,0]$ 的所有像仍合成一紧集，故 $\mu_*$ 局部有限。由 (4)、(6)，$\int B^{r/2}\,d\mu_*<\infty$，且 $B$ 有界，在 $\mathcal U$ 处处正，故 $0<\int B\,d\mu_*<\infty$。同样 $\int(|\dot G|+|\dot G|^r)\,d\mu_*<\infty$，由此可对导数作 Fubini 积分。(7) 即 $\int\dot G\,d\mu_*=0$。按 $B$ 的积分归一得到 (1)–(2)。

若只用 $1<r<2$ 的弱版停留，(5) 对该 $r$ 仍成立。此时将远离 $\mathcal F$ 的时刻作为分母，具体取 $\varepsilon$ 再小，使一条离散原格聚点与 $\mathcal F$ 的距离 $>3\varepsilon$。取连续函数 $J$ 在距离 $\le\varepsilon/2$ 时为零、距离 $\ge\varepsilon$ 时为一，中间非负且至多一。改用 $L_N=\sum_{h<N}J(Y_h)$，仍趋于无穷，(5) 按坏时刻计数的同一论证成立。取 $s>r$，则 (5) 给 $\sum_{h<N} D_h^s\le C(1+L_N)$，另一方向因 $J(Y_h)>0$ 的晚期时刻有 $D_h$ 正下界，从而 $\sum_{h<N}D_h^s\ge c L_N-O(1)$。用 $L_N^{-1}\sum_{h<N} D_h^s\delta_{Y_h}$ 取非零有限极限，$\sum D_h^r$ 的估计排除在 $\mathcal F$ 的质量，除 $D^s$ 得 $\mu_0$。离散不变性的证明不变，且 $\int D^r\,d\mu_0<\infty$。连续平均即得 (1) 的弱版本和 $|\dot G|^r$ 可积。

**边界。** (1) 只控制应力的标量迹。若全部不变概率都集中在 $\mathcal F$ 上，则本节所得非零 $\mu$ 必有无穷总质量。因此平坦剪切的平均可为无穷，不能直接在已有的概率平均公式中将所有应力分量同时替换。
