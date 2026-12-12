# 固定切线上以输入动量作变量的右逆

Lacia，ising-02。固定[单条长度和式](fiber.md)的三维临界 Ising 实际磁切线 $X$，包括固定点。采用该页所用的候选输入，另用[真剪切的伸缩](../balance/dispersion.md)、[单纤维的迹质量带](../balance/mixed.md)、08 [单条三参数置换 (1)](../../20261211-ising-c4-08-even-spectrum/permutation.md)。本页将 08 [标量右逆 (4)](../../20261211-ising-c4-08-even-spectrum/residue/inverse.md)直接用于固定的 $\Lambda_X$ 和变化的动量。无需径向角空间、轨道测度和 07 的可积幂。

## 逐条分解

在正长度空间写 $\Lambda=\Lambda_X$。仍取 $0<\delta<1/2$ 及[包络 (3)](weight.md#逐条切线的包络)的
$$
         W(X)=\sum_{n\in\mathbb Z}e^{-\delta |n|}
                                       \sqrt{b(\sigma_n X)} .
$$
那里 (3) 的换元不等式和 (4) 的逐条证明均不需可积幂。由 $N_p$ 的伸缩，或按长度带求和，有
$$
 \|N_p\|_X+\|(1-(1+|p|\Lambda)e^{-|p|\Lambda})Z\|_X
         \le C |p|^{1/2}\langle |p|\rangle_\delta W(X),
 \qquad \langle v\rangle_\delta=\max(v^\delta,v^{-\delta}).
                                                                    \tag{1}
$$
确实长度 $L$ 的二幂段在两项上均多乘 $C\min(1,p^2 L^2)$，用 (4) 的 $C L^{-1/2}\langle L\rangle_\delta W(X)$ 上盖即得。每个 $X$ 有只依赖符号的局部向量 $\mathfrak b_\pm$ 和真正的向量 $\ell_p$，使
$$
  \boxed{\begin{aligned}
      Z_p/|p|
          &=-e^{-|p|\Lambda}\mathfrak b_{\operatorname{sgn}p}
                 +\frac{1+|p|\Lambda}{|p|}e^{-|p|\Lambda}Z-\ell_p,\\
      \|\ell_p\|_X
          &\le C |p|^{-1/2}\langle |p|\rangle_\delta W(X),\\
      \|e^{-|p|\Lambda}\mathfrak b_{\operatorname{sgn}p}\|_X
          &\le C |p|^{-1/2}.
   \end{aligned}}                                                  \tag{2}
$$
局部向量只指其在正长度紧谱带上的值彼此相容。这里没有取 08 的径向正交投影，故不要求 $\ell_p$ 与[三动量稿 (4)](triple.md)的 $l_p$ 相同。

## 常微分方程

先取 $p>0$。置
$$
 \begin{gathered}
   v_{c,p}=(1-(1+p\Lambda)e^{-p\Lambda})Z,\qquad
   U_p=\mathscr R(p)N_p,\qquad D=p\partial_p,\\
   w_p=(v_p-v_{c,p})/p,\qquad R_p=2(U_p-v_{c,p})/p .
 \end{gathered}
$$
对每个正长度紧谱带，
$$
     \boxed{\qquad
       p^2(\partial_p^2-\Lambda^2)w_p=R_p .
     \qquad}                                                       \tag{3}
$$
确实由[完整输出 (3)](../balance/vector.md)，以 $[v_p]_+=p/(p+iM)$ 微分，
$$
   p^2 v_p''-2p v'_p+2v_p+p^2\Lambda^2 Z_p=2U_p.
$$
将 $v_p,Z_p$ 换成 $v_{c,p},Z-v_{c,p}$，直接微分得右端换为 $2v_{c,p}$。两式之差除以 $p$ 即 (3)。只有在正长度紧带上才把含 $Z$ 的项分开。全空间上有
$$
       \|w_p\|_X\le C p^{-1/2},\qquad
       \|R_p\|_X\le C p^{-1/2}\langle p\rangle_\delta W(X).
$$
首式对 $v_p$ 用质量上盖，对 $v_{c,p}$ 用[单条尾 (2)](../balance/zero.md)去掉 $W$ 及小幂损失。$R_p$ 另有不带 $W$ 的 $C p^{-1/2}$ 界，用同一尾估计及 $\mathscr R(p)$ 酉即可。

将 (3) 左端分解为 $(D-1-p\Lambda)(D+p\Lambda)$。先取
$$
    G_p=-\int_1^\infty a^{-2}e^{-(a-1)p\Lambda}R_{ap}da .
$$
再取
$$
 \begin{aligned}
    \ell_p={}&\int_0^1 \mathbf1_{\{ap\Lambda\ge1\}}
                   e^{-(1-a)p\Lambda}G_{ap}\frac{da}a\\
              &-\int_1^\infty \mathbf1_{\{ap\Lambda\le1\}}
                     e^{(a-1)p\Lambda}G_{ap}\frac{da}a .
 \end{aligned}
$$
在单个谱点 $\lambda$ 上此式正是 $e^{-p\lambda}\int_{1/\lambda}^p e^{s\lambda}G_s\,ds/s$。两个算子积分的指数上盖分别是 $e^{-(1-a)/a}$ 和 $e$。由 $\delta<1/2$ 和上面的 $R_p$ 上盖，得到 (2) 第二行，也得到不用包络的 $C p^{-1/2}$ 界。因而可先在任意正紧带上对 $p$ 作分布微分，或按谱分解取有限段的原函数，得到
$$
          (D-1-p\Lambda)G_p=R_p,\qquad (D+p\Lambda)\ell_p=G_p.
$$
这些函数对 $p>0$ 强连续。对指标函数项也可直接按 $a$ 作支配收敛，因为固定 $p$ 时造成谱原子的 $a$ 至多可数，或先按 $s=ap$ 表达积分。

因此每个正长度紧谱带上 $w_p-\ell_p=e^{-p\Lambda}\mathfrak b_++e^{p\Lambda}\mathfrak d_+$。这是有界可逆的带内 $\Lambda$ 对二阶常系数方程的通解。由 $p\to\infty$ 的 $O(p^{-1/2})$ 范数界得 $\mathfrak d_+=0$。各带的 $\mathfrak b_+$ 相容，且 $e^{-p\Lambda}\mathfrak b_+$ 在全正长度上等于 $w_p-\ell_p$，即有 (2) 末行。反射给负参数。

## 逐条位置核

用[位置核稿](profile.md)的 $K_0,K_1$，$f(X)=F_X(1,1,1)$，$d=|p|+|q|$。对任意 $0<\theta<1$，在 $pq\ne0$、$y\in\mathbb R$ 的实紧片上，每枚实际切线有
$$
 \boxed{\begin{aligned}
    \langle v_p,M_X(y)v_q\rangle_X
       &=a(X)K_0(p,q;y)
          +K_1(p,q;y)f(\sigma_{-\log((d+|y|)/3)}X)
          +E_X(p,q;y),\\
    |\partial_p^j\partial_q^k E_X(p,q;y)|
       &\le C_{j,k,\theta}W(X)^\theta\qquad (j,k\ge0).
 \end{aligned}}                                                    \tag{4}
$$
说明如何直接复用前稿。将[单条扣除稿](analytic.md)及[位置核稿 (2)](profile.md#对输入参数求导时的统一上盖)中的 $b_p,l_p$ 换为 (2) 的指数波和 $\ell_p$。两指数波的乘积在固定和差式中仍逐条消失。在实参数离零紧片，$\ell_p$ 按 (2) 受 $C W(X)$ 控制。由 $w_p$ 的有理质量和指数表达以及稍小实指数的上盖，$\ell_p=w_p-e^{-p\Lambda}\mathfrak b_+$ 也在正半轴每一紧段有一致有界的全纯延拓，负半轴同理。由半盘估计把实上盖换成任意 $C_\gamma W^\gamma$ 的复上盖，$0<\gamma<1$。一端输入绝对值 $\alpha$ 小时，(2) 仍有 $\|\alpha\ell_{\pm\alpha}\|\le C\alpha^{1/2-\delta}W(X)$。故两稿逐条证明所用的估计全部成立，没有积分 $W^\gamma$ 的步骤。

于是 $\mathcal Q_X$ 满足[位置核稿 (2)](profile.md)及其对输入的所有固定阶导数界。展开 $Z_p=Z-v_p$，含 $Z$ 和 $\nu(y)$ 的余项按 (1) 及带上盖为 $O(W)$，取输入导数仍然成立。剩余的 $\langle v_p,v_q\rangle_X$ 减 $a(X)K_0(p,q;0)$ 是[单条扣除 (3)](analytic.md#两个逐条估计)同类的有理质量差，实轴及小复邻域上为 $O(W^\theta)$。即得 (4)。关于 $y=0$ 的一致性只引用逐条证明，不需[光线配对连续性](continuity.md)或端点平衡。
