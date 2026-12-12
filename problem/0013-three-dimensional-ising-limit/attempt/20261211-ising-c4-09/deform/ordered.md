# 磁荷谱乘指数变量后的两种序

采用[截断稿](cutoff.md)的 $Q,b,\mu_h,\rho_{h,u},M_p,R_p$。$h,u$ 取非负有界紧支体窗。输入为该稿所列的实际切线候选、[双流删图与完全单调](../../20261211-conformal-locality/choice/magnetic/delete.md)及[正谱表示](../coefficient/kernel.md)。以下也可在有限图读单站磁化，远端归一改为相应的单站二点权。

## 两种序

以 $\mathsf E$ 表均值一的指数随机变量，令 $\xi_h$ 为 $\mu_h$ 中每个 $\lambda$ 乘独立 $\mathsf E$ 后的测度，质量仍为 $m(h)=\int h$。则
$$
  \boxed{\qquad
    \xi_{h+u}-\xi_h=\int_0^1\rho_{h+\theta u,u}\,d\theta\ge0,
       \qquad
    h\le k\Longrightarrow
             \rho_{h,u}\le_{\rm st}\rho_{k,u}.
       \qquad}                                                       \tag{1}
$$
第一份比较是非负测度序。第二份比较质量相同，表示任意上尾质量非减。它们不要求 $\mu_{h+u}-\mu_h$ 本身非负。

证明首式，将左侧对 $e^{-s t}$ 积分，得到
$$
    \frac{Q(\sqrt s(h+u))-Q(\sqrt s h)}{\sqrt s}
                =\int_0^1 b(\sqrt s(h+\theta u))[u]\,d\theta .
$$
右端正是 (1) 右侧测度的 Laplace 变换。全部 $\rho_{h,u}$ 随基窗的固定线段弱连续，由变换逐点连续及零处总质量相同可知，因此测度积分有意义。

证第二式，先在有限铁磁图。对任意两图 $D\le G$，允许删站，$a\ge0$ 固定时
$$
       s\longmapsto
           \frac{m_{G,i}(\sqrt s a)-m_{D,i}(\sqrt s a)}{\sqrt s}
$$
完全单调。确实按[删图稿 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md)，逐键恢复时磁化对键的导数为键读数对实源的导数。除以 $\sqrt s$ 后，是双流中删图指数与余图磁化除以 $\sqrt s$ 的非负混合，两因子均完全单调。孤站本身在活动坐标直接用 $\tanh(\sqrt s a_i)/\sqrt s$，其余坐标贡献零。再对同一公式中的协方差求源导数，
$$
       \frac{-\kappa_{ijl}(\sqrt s a)}{\sqrt s}
           = 2G_{ij}\,E_K\!\left[e^{-2A_K(\sqrt s a)}
                 \frac{m_{G,l}(\sqrt s a)-m_{G-K,l}(\sqrt s a)}
                      {\sqrt s}\right].
$$
右端完全单调。将一个标记送往远端并按磁荷取单位，另两标记用非负权。故对 $h\le k$，
$$
   s\longmapsto \frac{b(\sqrt s h)[u]-b(\sqrt s k)[u]}s
      =\int_0^1
       \frac{-D^2 Q(\sqrt s[h+\theta(k-h)])[u,k-h]}{\sqrt s}
                 \,d\theta                                         \tag{2}
$$
完全单调。这里也可先在原格有限图对两点的差商积分，再对远端和网格取逐点极限，有限差分保持符号。左边是
$$
       [\rho_{k,u}((t,\infty))-\rho_{h,u}((t,\infty))]\,dt
$$
的 Laplace 变换。这份有号测度总变差有限，因为两份一阶矩来自零处解析导数。(2) 和 Bernstein 定理、变换唯一性给括号几乎处处非负，再由右连续性得到每个 $t$ 的上尾序。

## 一般正阶

对 $p>0$ 定
$$
   M_p(h)=\int\lambda^p\,d\mu_h,\qquad
   R_p(h)=\int[\lambda/(1+\lambda)]^p\,d\mu_h,\qquad
   T_p=M_p-R_p.
$$
利用 (1) 和指数分布写
$$
 \begin{aligned}
       DM_p(h)[u]&=\int \frac{v^p}{\Gamma(1+p)}\,d\rho_{h,u}(v),\\
       DR_p(h)[u]&=\int G_p(v)\,d\rho_{h,u}(v),&
           G_p(v)&=\frac1{\Gamma(p)}\int_0^v r^{p-1}e^{-r}\,dr .
 \end{aligned}                                                       \tag{3}
$$
此处 $\Gamma$ 为 Gamma 函数。第二个核在 $\lambda\mathsf E$ 下的均值为 $\int r^{p-1}e^{-r-r/\lambda}dr/\Gamma(p)=[\lambda/(1+\lambda)]^p$，$\lambda=0$ 直接取零。在任一固定窗线段，$\rho$ 的各整数阶矩是其 Laplace 变换在零点的导数，按同一正半径圆盘上的解析估计局部一致有界。故可从 (1) 的线段积分求出所写右导数，内点可取双向。$p$ 为正整数时第二行化成[截断稿 (3)](cutoff.md)。

三个核 $v^p/\Gamma(1+p)$、$G_p(v)$ 及其差都非负且非减。因此 $M_p,R_p,T_p$ 均随非负窗增大而增大，它们沿非负方向的导数也随基窗增大而增大，且 $DR_p(h)[u]\le m(u)$。这里未从混合方向逐项正性推出有号方向的 Hessian 半正定。

## 任意高阶的删去量

沿用[截断稿的损失密度](cutoff.md#选取要保留的部分)。对任意 $p>0$ 和 $0<\delta<1$，令 $w=h\mathbf1_{\{\ell_h>\delta\}}$。则
$$
            m(w)\le C_{p,\delta} R_p(h).                          \tag{4}
$$
取整数 $N\ge p$。由 $G_N(v)\ge (1-e^{-v})^N/N!$，对 $\rho_{t h,w}$ 用 Jensen 再对 $0<t<1$ 平均，
$$
     \int_0^1 DR_N(t h)[w]\,dt
        \ge \frac{(\int w\ell_h)^N}{N!m(w)^{N-1}} .
$$
$G_N$ 的下盖可直接比较导数并用零点值相同。左侧不超过 $R_N(h)\le R_p(h)$，故得 (4)。
