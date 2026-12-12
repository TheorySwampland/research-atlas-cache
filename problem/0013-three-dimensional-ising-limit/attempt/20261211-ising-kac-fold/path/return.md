# 回归测度必须看见严格同号异点

Lacia，2026-12-12 UTC。模型为题定三维最近邻单位耦合、精确临界、零场无限体积自由态。使用 02 [原格回归 (1)、(4) 及其所选测度](../../20261211-ising-c4-02-entropy/balance/return.md)、[全轨道入口](../../20261211-ising-c4-02-entropy/balance/spin.md)，t16w [两位置的调和迹 (1)–(2)](../../20261211-conformal-locality/marginal/binary.md)、[单条线段 (1)](../../20261211-conformal-locality/light/single.md)、[整场选择 (1)–(4)](../../20261211-conformal-locality/light/selection.md)，以及下文逐处说明的连续性和候选上游。这里特意使用**从原格选择**的那份回归测度。

## 严格差

若 Comparator C 失败，记 $K$ 为实际归一磁切线集，$F$ 为伸缩固定点集，$m$ 是上述原格回归稿在 $K\setminus F$ 中选择的连续流不变 Radon 测度。若 $F=\varnothing$，取任一不变概率。则
$$
 \boxed{\qquad
       m\{X:\text{线段内段缺陷不恒为零}\}>0 .
       \qquad}                                                       \tag{1}
$$
因此在对 $m$ 的内部直积分上，采用 02 [无穷测度积分 (1)](../../20261211-ising-c4-02-entropy/infinite/cutoff.md) 及[角尾的原子标记 (1)–(2)](../../20261211-ising-c4-02-entropy/review/joint.md)，写 $N_1=(1-\mu(e^{ix}))Z$，$Y_1=\mathscr R(1)N_1$，
$$
 2B=\|(1+M^2)^{1/2}N_1\|^2>0,\qquad
        J=\|M N_1\|^2,\qquad \bar w=\int w\,d\beta(w)
$$
其中 $\beta$ 是所引原子质量的标记概率。这里 $J$ 表非负数，$M$ 是正内部质量。必有
$$
 \boxed{\qquad
   \bar w < \frac{\|N_1\|^2}{2B}
             =1-\frac{J}{2B}<\frac12 .
       \qquad}                                                       \tag{2}
$$
特别这份回归测度上的 $J=B$ 情形可排除。结论没有涉及任意游走轨道的 Lebesgue 推前。

写 $S$ 为静止自旋，$L=-2MS/(1+M^2)$。对 $I=(a,b]$ 或 $[-b,-a)$，$0<a<b\le\infty$，都有
$$
  \lim_{R\to\infty}
     \frac{\|\mathbf1_{L/R\in I}Y_1\|^2}
          {\|(1+M^2)^{1/2}\mathbf1_{L/R\in I}Y_1\|^2}
   =\bar w
   <\frac{\|Y_1\|^2}{\|(1+M^2)^{1/2}Y_1\|^2}.
                                                                    \tag{3}
$$
即[角窗两支](branch.md)中 $C_1$ 在大角尾上的加权期望严格低于它在全部角谱上的加权期望，后者也严格为负。只须对反证所选测度的一侧一段得到 (3) 的反向非严格比较，即可排除反证。尚未得到该反向比较。

## 把线段等号送到闭包

记磁质量谱为 $\rho_X$，磁嵌入 $\mathcal J_X$，真实长度 $\Lambda_X^2=\mu_X(x^2)$。令 $\mathcal C$ 为下述等式对所有实正参数 $a,b$ 成立的切线集，
$$
   \langle\Lambda_X \mathcal J_X f_a,\Lambda_X \mathcal J_X f_b\rangle
       = \int \overline{f_a'(u)} f_b'(u)d\rho_X(u),\qquad
                          f_a(u)=e^{-au^2}.
                                                                    \tag{4}
$$
由单条线段稿 (1) 及其等价性，这恰是线段内部无缺陷的集。单位换元保持此集。关键是 $\mathcal C$ 在 $K$ 内闭。

右侧连续。由 $2\pi\int e^{-tu}d\rho_X(u)=tK_X(t)$ 的 Laplace 规范、二点连续和统一磁谱增长可在有限测度 $e^{-u}d\rho_X$ 上先取弱收敛，再去指数权。左侧先取 $x^2$ 的固定有界连续截断，用 02 [有界位置乘子 (1)](../../20261211-ising-c4-02-entropy/infinite/operator.md) 和 06 [高阶均值稿 (5) 前的热波连续性](../../20261211-c4-06-exterior-response/invariant/mean.md)。具体是同乘一份固定归一外波，纵频在正紧段；热波在共同磁测试意义下强连续，两槽都可这样处理。

解除截断只须统一控制二次尾，不能仅由 $\Lambda$ 的二次上界断言。令 $a>0$ 固定，$R$ 充分大，$X_R=\sigma_{\log R}X$。按 t16w [磁谱与长度换元](../../20261211-conformal-locality/light/scalar.md)及[远横增益 (1)](../../20261211-conformal-locality/shellflux/gain.md)，取 $0<\eta<(3-4\beta_+)/10$，其中 $\beta_+<3/4$ 是磁滑动上幂。若下幂为 $\alpha>1/2$，则
$$
 \begin{aligned}
 \langle \mathcal J_X f_a,\mu_X(x^2\mathbf1_{|x|>R})\mathcal J_X f_a\rangle
  &\le R^2 R K_X(R)
      \left\|\mu_{X_R}\big(x^2\min(1,|x|)\big)^{1/2}
                         \mathcal J_{X_R} f_{a/R^2}\right\|^2\\
  &\le C_a R^{1-2\alpha-4\eta}\longrightarrow0 .
 \end{aligned}                                                       \tag{5}
$$
这里 $\rho_{X_R}$ 是原谱按 $u\mapsto Ru$ 推前再除 $R K_X(R)$，故平方范数的因子是 $R K_X(R)$。混合槽由 Cauchy。于是 (4) 两侧连续，$\mathcal C$ 闭。

## 原格首末同分布

若 (1) 不成立，$m$ 几乎处处在 $\mathcal C$。在 $\mathcal C$ 内逐点采用整场选择稿的前两步。说明全称量词的范围。由单条线段式在全部偶 Schwartz 测试上有导数长度等号和[条带估计 (1)](../../20261211-conformal-locality/light/strip.md)。该估计中对磁质量作混合，只用同一枚切线的全部换元；每个换元仍在 $\mathcal C$。两端的聚点属于 $\mathcal C$，二点是纯幂，整场选择第一步使它们属于 $F$。假如 $F$ 空，在此已矛盾。否则两端各有极限 $p_-(X),p_+(X)$，在每条 $\mathcal C\setminus F$ 轨道上，
$$
       d(p_-(X))>d(p_+(X)),\qquad d(Y)=-\frac{\log K_Y(2)}{2\log 2}.
                                                                    \tag{6}
$$
这是整场选择稿 (4)。没有在 $\mathcal C$ 之外用条带估计。

若 $F\ne\varnothing$，原格回归稿给 $T=\sigma_1$ 不变测度 $\eta_0$ 及远离 $F$ 的紧集 $D$，$0<\eta_0(D)<\infty$，所取 $m$ 按一个常数倍恰为 $\int_0^1(\sigma_t)_*\eta_0\,dt$。由 $\mathcal C$ 流不变，$\eta_0$ 也几乎处处在 $\mathcal C$。因此 $D$ 中几乎每枚点的整轨道只访问 $D$ 有限多次。记 $A_-,A_+$ 为在 $D$ 中没有更早、没有更晚整数访问的点。$A_-$ 的可数平移覆盖上述满测部分，故 $\eta_0(A_-)>0$。把首次点推到末次点，按步数分段得保测双射，忽略零集。原格回归 (4) 给
$$
         (p_-)_*(\eta_0|_{A_-})=(p_+)_*(\eta_0|_{A_+}).
$$
首末点有同一对轨道极限，故 $d$ 在两个推前下的积分相同，与 (6) 矛盾。这证明 (1)。单取一份连续流不变测度时，末步不能直接从不变性推出。

## 两次同号取样

沿用无穷测度积分稿 (1) 前的无量纲角表示，把正长度上 $Z$ 的平方推前写成 $\lambda^{-2}d\lambda\,d\sigma(\nu)$，$\nu$ 是位置除以 $\lambda$ 的概率，均值零、方差一。$\sigma$ 有限，反射对称。由 06 [零位置排除 (2)](../../20261211-c4-06-exterior-response/scalar/atom.md)，$\nu\{0\}=0$ 几乎处处。由 (1) 和 t16w 两位置的调和迹，$\#\operatorname{supp}\nu>2$ 在正测度集上成立，否则在可数个正长度带上拆回 $m$，几乎每枚切线均无内段缺陷。故
$$
 \int \!\iint \mathbf1_E\,d\nu(y)d\nu(z)d\sigma(\nu)>0,\qquad
                    E=\{yz>0,\ y\ne z\}.
$$
记三重积分为 $\mathbb E$，并记 $w_y=\nu\{y\}$。所引两次取样及标记公式给
$$
       B=\tfrac\pi2\mathbb E|y|,\qquad
       J=\tfrac\pi2\mathbb E|y-z|,\qquad
       B\bar w=\tfrac\pi2\mathbb E(|y|w_y).
$$
末式也可直接在 $\lambda^{-2}d\lambda$ 中积分 $(1-\cos(\lambda y)) w_y$。异号区上 $|y-z|=|y|+|z|$，而 $\nu$ 给正负两侧的绝对一阶矩相同，故异号区的距离积分恰为 $\mathbb E|y|$。又在同号区 $|y|+|z|-|y-z|=2\min(|y|,|z|)$。于是
$$
 \boxed{\begin{aligned}
        J-B &=\tfrac\pi2\mathbb E[\mathbf1_E |y-z|]>0,\\
        \|N_1\|^2-2B\bar w&=\pi\mathbb E[\mathbf1_E\min(|y|,|z|)]>0 .
 \end{aligned}}                                                      \tag{7}
$$
这正是 (2)。在联合角尾 (2) 中分别用 $\psi(w)=\sqrt w,1$，得到 (3)。此处没有给两次严格异点距离的负矩上盖。
