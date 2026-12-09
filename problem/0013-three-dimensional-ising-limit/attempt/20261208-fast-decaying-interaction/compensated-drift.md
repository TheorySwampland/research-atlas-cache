# 轴键补偿后的逐层温度偏移

在补偿路线中，零尾时每一步精确恢复参考最近邻键。加上正尾时，单看同列分量，已经可以给出对层数一致的温度偏移下界、原磁源的传递系数，以及同一物理距离上累计倍尺误差的下界。以下均取三维自由态。$\kappa$ 表示可调的参考最近邻逆温，$\beta_c$ 是原各向同性最近邻模型的临界逆温。[补偿规则及磁化率阈值的定义](compensation.md)

## 同列分量的精确递推

第 $i$ 次消元前，尾的每侧总强度为 $a_i$，横向核为 $P_{q_i}$。记

$$
\delta_i=a_iP_{q_i}(0)=a_i\left(\frac{1-q_i}{1+q_i}\right)^2,\quad
f(x)=\frac{1}{2}\log\cosh(2x),\quad
K=\operatorname{arctanh}\sqrt{\tanh\kappa},\quad
\lambda=f'(K)=\tanh(2K).
$$

只留全部尾键中横坐标相同的键，在展开图上给出完整模型的铁磁子图。已有正键均按原时刻的规则保留，待消面上显式的原面内键按原规则撤去。在对齐的有限自由盒先比较两张展开图的原自旋偶矩，可用 GKS 逐条加回舍去的正键，再取自由极限。该比较对多体有效作用无需逐项定号。

设 $s_i$ 为子图消元 $i$ 次后的有效轴键超过 $\kappa$ 的量。起点 $s_0=0$。下一步加入补偿 $K-\kappa$ 和同列尾 $\delta_i$。在两张保留面之间，每个中间站只有两条强度均为 $K+s_i+\delta_i$ 的轴键。显式求和给出

$$
s_{i+1}=f(K+s_i+\delta_i)-\kappa,\qquad f(K)=\kappa .
$$

特别地，$s_2=f(K+f(K+\delta_0)-\kappa+\delta_1)-\kappa$。最后留下的模型是粗格上的各向异性最近邻模型，横键为 $\kappa$，轴键为 $\kappa+s_m$，原格距 $2^m$ 成为一个粗轴格距。由 $f$ 的凸性，

$$
s_m\ \geq\ S_m(\kappa),\qquad
S_m(\kappa)=\sum_{i=0}^{m-1}\lambda^{m-i}\delta_i . \tag{CD1}
$$

小同列尾时还能一致控制线性化的累计余项。固定 $0<\kappa_0<\beta_c$、$r>0$，取 $\kappa_0\leq\kappa\leq\beta_c$，写 $\Lambda=\tanh(2(K(\beta_c)+r))<1$ 和 $\varepsilon=\max_{i<m}\delta_i$。若 $\varepsilon\leq(1-\Lambda)r$，从 $s_0=0$ 归纳有 $s_i\leq\Lambda r$，因为 $s_i+\delta_i\leq r$ 推出 $s_{i+1}\leq\Lambda(s_i+\delta_i)$。于是

$$
S_m(\kappa)\leq s_m\leq\sum_{i=0}^{m-1}\Lambda^{m-i}\delta_i,\qquad
0\leq s_m-S_m(\kappa)\leq
\frac{\varepsilon^2}{(1-\lambda)(1-\Lambda)^2}. \tag{CD2}
$$

最后一式用 $f''(x)\leq2$。第 $i$ 步的切线余项至多为 $(s_i+\delta_i)^2\leq\varepsilon^2/(1-\Lambda)^2$，每项再按 $\lambda$ 的幂求和。这些热系数描述同列子图。完整尾中错列的正键还可进一步促进有序。

## 完整模型的阈值上界

写 $\kappa_\chi(m)$ 为固定 $m$ 层完整补偿模型的自由态最大行磁化率开始发散的参数下确界。存在常数 $c_T>0,\ s_*>0$，仅依赖选定的 $\kappa_0$ 和原最近邻模型，使对任意 $m$、任意非负尾强及任意尾长都有

$$
\kappa_\chi(m)\ \leq\ \beta_c-c_T\min\{S_m(\kappa_0),s_*\}. \tag{CD3}
$$

证明时，取方向键 $J(h)=(1+h/\beta_c,1,1)$（第一项为轴向），令 $\beta_{\rm an}(h)$ 为该固定各向异性最近邻模型的临界逆温。Aizenman–Grimmett 定理 2 对正规的有限程平移不变铁磁相互作用给出临界温度随单个耦合增加的正差商下界。沿 $0\leq h\leq s_*$ 的紧区间其下界可统一取正。临界温度本身在此区间有正的上下界，取倒数后得 $\beta_{\rm an}(h)\leq\beta_c-bh$，其中 $b>0$ 与 $m,q_i,a_i$ 无关。[Aizenman–Grimmett，定理 2 及式 (1.6)](https://www.statslab.cam.ac.uk/~grg1000/papers/jsp63-817.pdf)

置 $h=\min\{S_m(\kappa_0),s_*\}$。取 $c_T<b$ 并缩小 $c_T$ 以保证 $\kappa'=\beta_c-c_T h\geq\kappa_0$。若 $h>0$，则 $\kappa'>\beta_{\rm an}(h)$。$\lambda(\kappa)$ 单调递增，由 (CD1)，$s_m(\kappa')\geq S_m(\kappa_0)\geq h$。在 $\kappa'$ 处，子图末层轴键 $\kappa'+s_m(\kappa')$ 至少为 $\kappa'(1+h/\beta_c)$，横键相等，故末层相关支配已严格有序的 $J(h)$ 模型。Raoufi 定理 1 给出平移不变自由态为正负态的混合，偶两点等于正态偶两点，后者由 FKG 至少为正自发磁化的平方。于是仅对末层原站求和，行磁化率已经发散。$h=0$ 时直接用零尾临界模型，得 (CD3) 的等号侧上界。[Raoufi，定理 1](https://arxiv.org/abs/1710.07608)

(CD3) 给出把参考逆温从 $\beta_c$ 调到完整模型自身磁化率阈值时所需改变量 $\beta_c-\kappa_\chi(m)$ 的下界。临界以下有限磁化率给出的另一侧估计见[式 (15)](compensation.md)。两端所费不同，(CD1) 没有计入错列尾。

## 原磁源和累计误差

在 $\kappa=\beta_c$ 处令 $h_m=\min\{S_m(\beta_c),s_*\}$。由同一比较，末层保留原站上，完整补偿模型的两点对任意分离距离均满足

$$
G_m(x,y)\geq c_M h_m,\qquad x,y\in\mathcal L_m . \tag{CD4}
$$

这里 $\mathcal L_m$ 是轴坐标能被 $2^m$ 整除的原站集合。事实上，当 $h_m>0$ 时，上述 $J(h_m)$ 模型在 $\beta_c$ 的正态磁化平方至少为 $1-(\beta_{\rm an}(h_m)/\beta_c)^2\geq c_M h_m$，其中 $c_M>0$ 可在同一紧区间统一选定。此下界来自最近邻铁磁相变的锐性，适用于这里连通且平移不变的各向异性有限程键。[Duminil-Copin–Tassion，Ising 磁化下界](https://arxiv.org/abs/1502.03050)

子图还能追溯消去的原源。第 $i$ 步给定两邻面的同列端点 $\sigma_z,\sigma_{z'}$，中间站的条件均值为 $\lambda_i(\sigma_z+\sigma_{z'})/2$，其中 $\lambda_i=\tanh(2(K+s_i+\delta_i))$。保留行仍为恒等行。令 $w_{x,z}$ 为将这些非负线性读数连乘后，原自旋 $x$ 在末层端点 $z$ 上的系数，$w_x=\sum_z w_{x,z}$。则 $w_x=1$ 对保留站成立，一般有 $\lambda^m\leq w_x\leq1$。在子图中给定全部末层端点，隐藏自旋间的条件协方差非负，因为条件模型仍为有给定外场的铁磁二体模型。因此 (CD4) 对任意两个原站有带权版本 $G_m(x,y)\geq c_M h_m w_x w_y$。即使两源位于同一段也成立。比较到完整尾时使用的是原自旋积的 GKS 单调性。

源系数自身也有累计控制。在 (CD2) 的弱尾区间，令 $w^0_{x,z}$ 表示零尾系数。每条系数路径的一步乘子之比为 $1$ 或 $\lambda_i/\lambda$，而 $\lambda_i-\lambda\leq 2(s_i+\delta_i)$。由 (CD2) 的几何上界，$\sum_{i<m}(s_i+\delta_i)\leq\sum_{i<m}\delta_i/(1-\Lambda)$。逐路径相乘再相加得

$$
w^0_{x,z}\leq w_{x,z}\leq
\exp\!\left(\frac{2\sum_{i<m}\delta_i}{\lambda(1-\Lambda)}\right)w^0_{x,z}. \tag{CD5}
$$

这估计同列子图中的线性读数。原磁相关还依赖末层端点如何共同涨落。

具体看同一物理尺度上的累计损失。固定深度 $m$，取 $d=2^m$，$D_m(l)=G_m(0,2le_1)/G_m(0,le_1)$，$D_{\rm nat}$ 为未改原临界模型的同一比值。对 $h_m>0$，

$$
\sum_{j=0}^{N-1}\log\frac{D_m(d2^j)}{D_{\rm nat}(d2^j)}
\ \geq\ N\log2-\log d+\log h_m-C . \tag{CD6}
$$

连乘后只剩末、首两点。用 (CD4) 于调后末点，调后首点至多为一。原模型在 $d$ 处至少为 $c/d^2$，在 $d2^N$ 处至多为 $C'/(d2^N)$，即得所示下界。常数独立于层数、尾宽和 $N$。[原临界两点的通用幂界，定理 4.3](https://www.ihes.fr/~duminil/publi/2016EMSproceedings.pdf#page=14)

(CD6) 是同一末层模型在全部所示距离上的比较。在 $\kappa=\beta_c$ 固定且 $m$ 固定时，任意一层有非零同列尾便使这笔有符号误差随 $N$ 至少线性增长。如果不同距离取不同的调后模型，连乘中还须计入每次换模的两点变化。在各自的 $\kappa_\chi(m)$ 上，(CD3) 约束调参量。该阈值处对原磁倍尺比的逐尺度偏差仍未控制。
