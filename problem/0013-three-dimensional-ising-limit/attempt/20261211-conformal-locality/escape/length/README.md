# 一枚中点读数的选择判据

使用[中点上盖 (1)](upper.md)、[纯幂及型序的等号](../../light/selection.md)、[02 的端点回归 (6)–(7)](../../../20261211-ising-c4-02-entropy/balance/return.md)及[07 的有限阶共轭](../../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)等候选输入。未独立核验上游，未作 Lean 验证。

## 结论

对每枚实际切线 $X$ 用二点 $K_X(1)=1$ 归一，记
$$
                P(X)=P_X(1,1/2)
$$
为[单条线段式 (1)](../../light/single.md)的中点值。若对所有实际切线
$$
                        P(X)\le 0,                                  \tag{1}
$$
则完整 Comparator C 成立。此处检验的是端点为零的**双原函数**，不是线段密度。还可用下文只涉及一份平衡平均的条件 (5)。两个条件目前都没有证明。

## 从磁二点确定比较参数

写 $k(l)=2/\sqrt{e^{2l}-1}$。对 $D>1/2$，定义
$$
   \Phi_D(X)=\int_0^\infty k(l)
                     [1-e^{-2Dl}K_X(e^{-l})]\,dl .
$$
对 $D$ 严格递增，导数严格正。它在 $D=1/2$ 也连续，且为负数。事实上按[磁质量 (1)](../../light/scalar.md)，$K_X(e^{-l})>e^l$ 对 $l>0$，因为磁质量在正半轴，归一非零。当 $D\to\infty$ 时 $\Phi_D(X)\to\pi$。在大 $l$ 用 $k(l)=O(e^{-l})$ 和 $K_X(e^{-l})\le C e^{2\beta l}$，$\beta<3/4$，这些结论对 $X$ 有共同可积上盖。分离二点在实际切线集上连续。因此有唯一根
$$
 \begin{aligned}
         \Phi_{\nu(X)}(X)&=0,\\
         A(X)&=\left.\partial_D\Phi_D(X)\right|_{D=\nu(X)}
              = 2\int_0^\infty l\, k(l)e^{-2\nu(X)l} K_X(e^{-l})\,dl .
 \end{aligned}                                                       \tag{2}
$$
$\nu$ 与 $A$ 在紧切线集连续，$\nu$ 落在 $(1/2,\infty)$ 的一个紧段内，$A$ 有共同正下界。若 $X$ 是维数 $d$ 的固定点，则 $\nu(X)=d$。未假设固定点存在。

## 一阶变化式

写 $\sigma_x$ 为长度乘 $e^x$ 再按单位二点归一，$F_D(x)=e^{2Dx}K_X(e^x)$。上盖稿 (1) 中的方括号就是
$$
        \pi F_D(x)-\int_0^\infty k(l)F_D(x-l)\,dl
           = F_D(x)\Phi_D(\sigma_xX).
$$
$K_X$ 对数导数的各阶局部界可由 Laplace 表示及共同滑动幂取得，特别 $|rK'_X(r)|\le C K_X(r/2)$。故可对 (2) 沿轨道微分，$\dot\nu$ 有界。在 $x=0$ 取比较参数 $D=\nu(X)$，先按常参数对 $x$ 求导，再用隐函数公式。得
$$
 \boxed{\qquad
       \frac{P(X)}{A(X)}-\frac{\dot\nu(X)}{4\pi}
              =\frac{\mathcal R_{\nu(X)}(X,0)}{A(X)}\ \ge\ 0 .
 \qquad}                                                            \tag{3}
$$
其中 $\dot\nu(X)=\left.\partial_x\nu(\sigma_xX)\right|_{x=0}$。按[上盖等号](upper.md#一处等号)，在每枚非固定切线上 (3) 右侧**严格正**。所用读数均可测。具体地，中点可由[单条线段公式](../../light/single.md)以内部解析密度及两端零值确定。也可用下述分布逼近，避免在直积分中选择不连续的纤维坐标。

对 $w$ 内段由 $\partial_w^2P_X(r,w)=-r\Lambda_{X,a}(r,rw)$，以两端为零的 Green 核在 $[\epsilon,1-\epsilon]$ 解出 $P_X(r,1/2)$ 减去 $[P_X(r,\epsilon)+P_X(r,1-\epsilon)]/2$。固定 $\epsilon$ 时先以光滑内段测试逼近该核，再以 $r$ 的光滑概率窗趋于一处，最后送 $\epsilon\to0$。因各切线的内段解析、端点连续，这给逐点极限。分布测试按[线段延拓 (1)–(6)](../../../20261211-c4-06-exterior-response/filter/segment.md)由分离磁矩、应力矩及有截断的逆质量配对的极限给出。也可由[调和矩 (1)](../../midpoint/harmonic.md)逐次取多项式检验，如下。

## 平衡平均

若 C 失败，按 07 的全体固定时选定整场，有非固定切线。取 [02 回归稿](../../../20261211-ising-c4-02-entropy/balance/return.md)构造的非零不变正 Radon 测度 $m$，支于非固定集。则在所列输入下，必须有
$$
              \int \frac{P(X)}{A(X)}\,dm(X)>0                        \tag{4}
$$
或此积分的正、负部均无穷。事实上，若 $(P/A)_+$ 可积，(3) 使 $(\dot\nu)_+$ 可积。$-\dot\nu$ 的单位段积分等于 $\nu(X)-\nu(\sigma_1X)$，故该回归稿末节的 (6)–(7) 给 $\dot\nu\in L^1(m)$ 且其平均为零。由 (3)，此时 $(P/A)_-$ 也可积，而右侧严格正，得到 (4)。若正部无穷且负部有限，(4) 按扩展实数理解。

于是充分条件为在非固定集非空时取得一份该回归构造的 $m$，满足
$$
               \int \frac{P(X)}{A(X)}\,dm(X)\le0
                 \qquad\text{且正部有限}.                            \tag{5}
$$
显然 (1) 已足够。用任意一条连接两不同固定点轨道的长度测度代替 $m$ 时，导数积分会保留端点差，不能原样应用 (5)。

由此排除全部非固定切线后，按[07 的共轭稿](../../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)排除固定点集合内的慢漂移。再按[题面量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)得固定探针归一的全正实格距弱收敛、非零性和全部混合矩收敛，其它正常数归一的非零极限仅差正倍数。未要求原格有纯幂归一。

## 中点读数的另一份逼近

在[调和矩稿](../../midpoint/harmonic.md)的候选输入下，对 $j\ge1$，$I_{j,X}(1)$ 是线段分布作用在 $[w(1-w)]^j$ 上的值。端点接触被这份测试消去。由[单条线段稿](../../light/single.md)的解析界，若 $u=w(1-w)$，有 $P_X(1,w)=O(u^\epsilon)$、$\partial_w P_X(1,w)=O(u^{\epsilon-1})$，某个 $\epsilon>0$。导数界可用半径 $\tfrac12\min(w,1-w)$ 的圆与其积分表示得到。对内段积分两次分部，端项趋零，故
$$
            I_{j,X}(1)= -\int_0^1 P_X(1,w)\,
                                 \partial_w^2 [w(1-w)]^j\,dw .
$$
对 $j=n+1$，负二阶导的多项式依次张成 $1,u,\ldots,u^n$，因最高次项系数为 $2j(2j-1)$。故全部 $\int_0^1 P_X(1,w) u^n\,dw$ 可由连续读数的有限线性组合得到。除以 $\int_0^1 u^n\,dw$ 再令 $n\to\infty$ 得 $P(X)$。这里需要线段分布对端点没有额外的导数接触，见所引调和矩稿。

[一阶调和矩 (1)–(5)](average.md)改为检验 $I_{1,X}(1)\le0$，仍足以证明 C。该替代只需一个分离欧氏应力矩，并可用平面零动量剪切测量。取共同长度的 $s^6e^{-s^2}$ 平滑后，正型给指数核 $e^{-l}$，比较参数只需要一份过去尺度的幂权积分。

若一枚切线已有短距离尺度律端点，按[自旋二首项 (1)](shear.md)，不需趋近速率即可在双镜奇磁对中提取实际应力。再按[短距公式 (1)–(4)](short.md)，快速支的点迹首能级 $d<2$ 时，
$$
       \frac{I_{1,X}(r)}{r^3 K_X(r)}
           \longrightarrow \frac{\Delta_Q}{4C_T}
                                \int_0^\infty u^4 b_X(u)\,du .
$$
若 $X$ 非固定，右侧严格正。$d=2$ 的一次局部项也已计算。仅在固定距离上取 $Q$ 的三点极限会漏掉这个全距离项。

[全部调和矩 (1)–(7)](descendant.md)采用[高自旋排除](../current.md)。当 $d<2$ 时，$P_X(r,w)/(r K_X(r))$ 的多项式矩趋于 $\mathrm{Beta}(5/2,5/2)$ 概率矩乘 $\Delta_Q\mathcal B_X/(8C_T)$。首项包括应力的全部最高自旋平移后裔。$d=2$ 时还含有一份来自 $O_Y$ 的局部修正。
