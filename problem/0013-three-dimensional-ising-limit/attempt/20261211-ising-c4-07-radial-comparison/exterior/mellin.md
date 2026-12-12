# 光向检测在整个右半平面的延拓

Lacia，ising-07。采用[总物理耗散 (1)](signal.md)、[临界水平带宽 (1)–(5)](endpoint.md)、[有限时间检测 (1)–(2)](injection.md)、t16y [复磁波的低动量估计](../../20261211-scale-rigidity/sphere/cone.md#全水平动量的角宽)和各自候选输入。$F_t=e^{-tB}\Lambda_X$，$u_h=e^{-h A}\xi(0)$，$p=|\mathbf P|$，$P$ 为所选一轴动量，内积第二槽线性。

## 结论

对 $\Re\alpha>0$，置 $h=\alpha e^{-2t}$，定义
$$
      K_t^\circ(\alpha)=\langle u_{\bar h},e^{(1-h)P} F_t\rangle .
$$
只要求 $t$ 充分大使 $|h|\le1/4$。此时右槽在二次空间，左槽的共轭使整体全纯。存在解析函数 $K^\circ$，使
$$
 \boxed{\begin{aligned}
    K_t^\circ(\alpha)&\ \longrightarrow\ K^\circ(\alpha)
                                &&(\Re\alpha>0,\ \text{局部一致}),\\
    K^\circ(\alpha)&=-m_X'\!\left(\tfrac12\log(\alpha/2)\right)
                                &&(\alpha>0),\\
    |K^\circ(\alpha)-1|
            &\le C D^N|\alpha|^{1-\beta}
                          &&(0<|\alpha|\le1/4),\\
    |K_t^\circ(\alpha)-K^\circ(\alpha)|
            &\le C D^N |h|^{1-\beta}
                          &&(t\ge1,\ |h|\le1/4),
 \end{aligned}}                                                     \tag{1}
$$
其中 $D=|\alpha|/\Re\alpha$，$N$ 为固定有限数。特别[双向延拓](backward.md)的 $m_X(z)$ 在整个 $|\Im z|<\pi/4$ 全纯。$-m_X'(-w)$ 在每个闭内条带上趋一时有 $O(e^{-2(1-\beta)\Re w})$ 余项，固定阶导数可按 Cauchy 取相同误差。这里的 $K^\circ$ 与原场二点 $K$ 区分。

## 一次带权的耗散

在平移协变动量表示中写 $\Phi_Y=\widehat{D Y}$，$Q[Y]=\|\nabla\Phi_Y\|^2$，$Z_t=e^p F_t$。先有
$$
        \int_0^\infty
          \left(\|D F_t\|^2+\|(1+p)^{-1}\Phi_{Z_t}\|^2\right)dt
                  \le C .                                         \tag{2}
$$
这里 $\Phi_{Z_t}$ 仅按有限动量截断的共同局部表示。按[闭带边 (5)](endpoint.md)，对 $m(k)=\sinh(p)/\sqrt{1+p}$ 有
$$
      m^2-|\nabla m|^2
        =-\frac1{1+p}+\frac{\cosh p\,\sinh p}{(1+p)^2}
                        -\frac{\sinh^2p}{4(1+p)^3}
        \ge c\,e^{2p}(1+p)^{-2}-C .
$$
先在 $p=N$ 封顶取常数，低端负部仍由固定常数控制。按闭带边稿的光滑乘子逼近及 (5)，用 $\int\|DF_t\|^2dt<\infty$，在有限段上保留正项，单调放宽该段即证 (2)。

还需
$$
       \int_0^\infty \|\mathbf1_{p>1}\nabla\Phi_{Z_t}\|^2dt
             \le C,\qquad
       \int_0^\infty\|\Phi_{F_t}\|_{H^\epsilon_k}dt\le C_\epsilon
                                      \quad(0<\epsilon<1/2).        \tag{3}
$$
首项将 $e^p=2\sinh p+e^{-p}$ 使用在 $p>1$。为控制剩下的 $e^{-p}$ 项，在此区间直接写 $e^p=\sinh p\,(2/(1-e^{-2p}))$，用[闭带边 (1)](endpoint.md)及 (2) 控制系数的导数。次项由 $\|\Phi_{F_t}\|=\|D F_t\|$ 平方可积，及谱定理给 $\|\nabla\Phi_{F_t}\|\le C t^{-1/2-\beta}$，$0<t\le1$。插值再对时间作 Hölder，所需 $\epsilon(1/2+\beta)<(1+\epsilon)/2$ 由 $2\epsilon\beta<1$ 保证。大时间两项无指数权时均由谱隙支付。

## 光参数的微分

对 $t>0,\ |h|\le1/4$ 有
$$
      \partial_t K_t^\circ(\alpha)
       =-Q(u_{\bar h}, e^{(1-h)P} F_t)
              +h^2\langle (A+2P)u_{\bar h},e^{(1-h)P} F_t\rangle .
                                                                    \tag{4}
$$
第二槽采用 $a=1-h$ 的内带值，第一项按型读。对实正 $h$，$e^{aP} B F_t$ 在内带存在，由[复时间收缩 (4)](backward.md)对 $U=B^{-1}\Lambda_X$ 取两次时间微分。故可直接使用[带边稿 (3)](../ground/horizon.md)的平移搬移式。点波的时间与位置各贡献 $2h$，二次时钟贡献 $1-(1-h)^2$ 和 $2(1-h)h$，两差即上式。

一般复 $h$，左边和右端按 $\alpha$ 全纯，第一项对几乎每个 $t$ 在 $Q$ 型域合法。确实 (2)–(3) 在 $p>1$ 控制 $e^p$ 权，内带留固定指数余量。$p\le1$ 直接用 $F_t$ 的 $B$ 图。第一槽在 $Q$ 型中的解析性来自 t16y [越管 (2)–(3)](../../20261211-scale-rigidity/sphere/crossing.md)及其所引的复磁波远尾。故按实正 $h$ 的恒等式延拓足够。以下对第一项只用几乎处处时间和局部可积上盖，不要求 $Q u_{\bar h}$ 在普通二次空间全纯。

置 $r=|h|$。后一项模至多
$$
           C D^N r^{1-\beta}(1+t^{-\beta})
$$
由物理正时间谱、滑动幂及闭带边 (1)。下文 $N$ 可按需增大有限量。

## 两端分别作一次分部和角平均

磁槽有
$$
 \begin{aligned}
    \|\Phi_{u_{\bar h}}\|_{\dot H^{2-\epsilon}_k}
                         &\le C_\epsilon D^N r^{3/2-\epsilon} g(r),\\
    \|(1+p)^{-1/2}\nabla\Phi_{u_{\bar h}}\|
                         &\le C D^N r g(r) .                        \tag{5}
 \end{aligned}
$$
换到 $r$ 为一后，复磁波用真时空 Schwartz 测试，代价至多 $C D^N$，由[倒走稿的单位代入](../ground/backward.md#角权中再省半次)及[双光端点的参数费用](../ground/endpoint.md#小正热时间的多项式代价)的同一构造。其梯度在位置半径 $R\ge1$ 外的二次范数至多 $C D^N/R^2$，见 t16y [全水平角宽 (2) 的证明](../../20261211-scale-rigidity/sphere/cone.md#全水平动量的角宽)。这给首式，因位置乘 $|y|^{2-\epsilon}$ 可在各环平方求和。对于次式，在单位动量 $p'=rp$ 上用 $(1+p)^{-1}\le r/p'$。同稿低频估计给 $\mathbf1_{p'\le b}$ 上梯度 Fourier 导数的二次范数至多 $C D^N b(1+|\log b|)$，故负一次平方权可积，两次因子 $r^{1/2}$ 分别来自位置一阶导数的单位换算和此负幂。

现以 $\chi(p)$ 光滑截断 $p\le1$，在 $p\ge2$ 为零。两槽中 $u_{\bar h},F_t$ 水平转动不变，$Q$ 也如此，可将 $e^{(1-h)P}F_t$ 投到零角频，写为 $I_0((1-h)p) F_t$，$I_0$ 是角平均指数。对低频部分，
$$
  |Q(u_{\bar h},\chi(p)I_0((1-h)p) F_t)|
        \le C_\epsilon D^N r^{3/2-\epsilon}g(r)
                                          \|\Phi_{F_t}\|_{H^\epsilon_k}.
$$
确实在 $k$ 上按 $\dot H^{2-\epsilon}$ 与 $\dot H^\epsilon$ 配对，两端阶数和为二。低频乘子及其固定有限阶导数一致有界。这一步只将少于一阶的导数留给 $F_t$，不能把 $\|F_t\|_{B^{1/2}}$ 直接在零端积分。

对于高频部分置 $m_h(p)=(1-\chi(p))I_0((1-h)p)e^{-p}$。有
$$
        |m_h(p)|+(1+p)|m_h'(p)|
                               \le C D (1+p)^{-1/2}.
$$
角平均中的指数模至多 $e^{-p\Re h-c p\varphi^2}$，求导因子至多 $C(|h|+\varphi^2)$，在 $[-\pi,\pi]$ 角上积分即可。于是按 (5) 次行，
$$
    |Q(u_{\bar h},m_h(p) Z_t)|
        \le C D^N r g(r)
          \left(\|\mathbf1_{p>1}\nabla\Phi_{Z_t}\|
                        +\|(1+p)^{-1}\Phi_{Z_t}\|\right).
$$
括号平方可积，见 (2)–(3)。两部分合并，由 $r=|\alpha|e^{-2t}$，在 $\{t\ge t_0: |\alpha|e^{-2t_0}\le1/4\}$ 整段上对 (4) 的绝对值积分，得
$$
      \int_{t_0}^\infty |\partial_t K_t^\circ(\alpha)|\,dt
                     \le C D^N\big(|\alpha|e^{-2t_0}\big)^{1-\beta}.
                                                                    \tag{6}
$$
此处 $t_0$ 可取零，以一次反常积分解释。

## 两个端点

(6) 直接给右半平面局部一致的解析极限及 (1) 末行。若 $|\alpha|\le1/4$，下端 $t\downarrow0$ 的极限也存在且全纯，因为 (4) 的各上盖在该区间的任意紧子集上一致可积。对实正 $\alpha$，它为一，正如[带边注入的起点](injection.md#先保留正时间)，先由 $F_t$ 的闭带边差去掉虚移，再以 $u_\alpha$ 在 $B$ 图中的配对取初值。因此由恒等定理，整个小半圆盘内下端均为一。按 (6) 积分给 (1) 第三行。

最后固定实正 $\alpha$，取 $s=t-\frac12\log(\alpha/2)$，有 $h_s=h+O(h^2)$、$\theta_s=1-h+O(h^2)$。因此 $K_t^\circ(\alpha)$ 与[有限时间读数](injection.md)的 $f(s,t)$ 相差至多 $C h g(h)$，由 $\|e^p F_t\|\le C$（$t\ge1$）及点波一阶平移上盖，位置微分移到点波即可。由该稿 (2) 得 (1) 第二行。将 $\alpha=2 e^{2z}$ 代入并取原函数即得全条带延拓。未将此解析延拓当作负时间热流在整个二次空间存在。
