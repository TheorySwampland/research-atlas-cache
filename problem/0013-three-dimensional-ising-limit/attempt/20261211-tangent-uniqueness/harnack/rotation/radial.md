# 二次位置权下的共同图估计

采用[交线多尺度凹平均 (3)–(8)](axis.md)、[标记传播 (1)–(4)](propagation.md)、[角向型域 (1)](lift.md)、[二次权强通量](flux.md)及其候选输入。以下令 $o$ 为面内任意点，$\tau>0$，$r_y=|y-o|$，
$$
       \rho=\tau^2+r_y^2,\qquad \rho_R=\tau^2+\min(r_y,R)^2 .
$$
在 $L^2(\pi)$ 上定义
$$
     q_\rho(u)=\int\rho |D u|^2d\mu,\qquad
     \mathcal E_\rho=\{u\in\operatorname{Dom}\sqrt A:q_\rho(u)<\infty\}.
$$
采用这里给出的整个有限能域。该型是[椭圆有界截断](elliptic.md) $q_{\rho_R}$ 的递增上确界，故闭合，且含全部有界正高度紧支预测，稠密。记其自伴生成元为 $C_\rho$。

## 结论

$\operatorname{Dom} C_\rho\subset\operatorname{Dom}A$，并有
$$
      \boxed{\quad
       \tau^2\|A u\|_2+\tau\,\|\sqrt K(\sqrt\rho\,D u)\|
                           \le C\|(\tau+C_\rho)u\|_2.
       \quad}                                                          \tag{1}
$$
对 $u\in\operatorname{Dom} C_\rho$ 及任意 $o$ 所在交线 $\ell$，还满足
$$
       \boxed{\quad
          u\in\operatorname{Dom}L_\ell,\qquad
          \tau\|L_\ell u\|_2\le C\|(\tau+C_\rho)u\|_2 .
       \quad}                                                          \tag{2}
$$
常数一致于 $\tau,o$ 和实际切线。对 $u=u_J$ 及光滑有界预测代数，$C_\rho$ 的作用恰为[通量稿](flux.md)中二次权的强算子和链式展开。此处不预设该代数是 $C_\rho$ 的算子核。

## 由整排交线改成单个中心

在[交线稿 (4)](axis.md)中，每一层只在 $o$ 处取一枚半径 $r_j=2^j\tau$ 的正磁窗 $H_j$，$j\ge0$。令 $b_j=D u_{H_j}$，$s_y=\tau\vee r_y$，$i(y)$ 使 $r_{i(y)}\in[s_y,2s_y)$。用同一两端半盒估计有
$$
             b_j(y)/b_{i(y)}(y)
                    \le C\min(r_j/s_y,s_y/r_j)^p .
$$
当 $r_j\ll s_y$，远的磁窗一端付严格壁臂；当 $s_y\ll r_j$，低测试从 $s_y$ 向 $r_j$ 付同一臂。近档按清洁 Harnack。这里不必对任何一维或二维位置网格求和。故可取任意 $0<\alpha<1-1/p$ 作凹平均 $W=(\sum b_j^\alpha)^{1/\alpha}$，在有限档先取，余项中相反方向的几何平均指数为
$$
                           \theta=p(1-\alpha)>1 .
$$
依[交线稿 (5)–(6)](axis.md)的同一推导，得到
$$
       E\iint_{s_z>C_0s_y}(s_z/s_y)^\theta k(y,z)|v_y v_z| M_y M_z
                 \le C\left(\mathfrak h(v)+\tau^{-1}\|v\|^2\right).
                                                                        \tag{3}
$$
$\mathfrak h(v)=\|\sqrt K v\|^2$，$K$ 是不变速的标记生成元。$M_y,M_z$ 指同一面记录上的两份标记质量。

现在
$$
       \frac{(\sqrt{\rho_R(y)}-\sqrt{\rho_R(z)})^2}
                                 {\sqrt{\rho_R(y)\rho_R(z)}}
$$
在两尺度相差大倍时只按较大尺度除以较小尺度增长。因 $\theta>1$，由 (3) 可如交线稿 (7) 支付任意小倍 $\mathfrak h(v)$ 加 $C_\epsilon\tau^{-1}\|v\|^2$。在两尺度可比处同一分式至多 $C\min(1,|y-z|^2/\tau^2)$，仍用该稿的小距离论证。这里的论证也可直接用未截断的 $\rho$。

取 $b=D u$、$v=\sqrt{\rho_R} b$，$u\in\operatorname{Dom}A$。由 $\rho_R^{-1/2}$ 的上确界 $\le \tau^{-1}$ 和 Lipschitz 常数 $\le C\tau^{-2}$，按[乘法 (3)](axis.md)得到
$$
 \begin{split}
     \tau^2\|Au\|_2^2 &\le C\mathfrak h(v)+C\tau^{-1}\|v\|^2 ,\\
     c\mathfrak h(v)&\le\Re\langle L_{\rho_R}u,Au\rangle
                                               +C\tau^{-1}\|v\|^2 .
 \end{split}
$$
第二式按交线稿 (7) 后的恒等式。由 $\|v\|^2=\langle u,L_{\rho_R}u\rangle$，Young 给
$$
       \tau^4\|Au\|_2^2+\tau^2\mathfrak h(\sqrt{\rho_R}D u)
                        \le C\|(\tau+L_{\rho_R})u\|_2^2 .
$$
代入 $u_R=(\tau+L_{\rho_R})^{-1}G$ 后沿 $R\to\infty$，左侧用弱下半连续性，向量识别同[交线稿末节](axis.md)，得 (1)。

对 $w(y)=\operatorname{dist}(y,\ell)$，$w/\sqrt\rho$ 上确界至多一、斜率至多 $C/\tau$。由 (1) 及[乘法 (3)](axis.md)，
$$
          \tau\,\|\sqrt K(w D u)\|\le C\|(\tau+C_\rho)u\|_2 .
$$
故 $\delta(wD u)$ 为二次空间向量且范数由 $\|\sqrt K(w D u)\|$ 上盖。由[角向型域 (1)](lift.md)和[角向型核](regular.md)，其与测试的配对给角向型，证 (2)。若 $u$ 取有界正高度预测，$\rho_R D u\to\rho D u$ 这里未必在整张二次空间成立；识别算子时应按型配对取极限。具体 $L_{\rho_R}u$ 在原面二次空间按[强通量 (4)](flux.md)的环带上盖趋于 $L_\rho u$，截断边附近只需一致 Lipschitz 尺度范数。对任意 $v\in\mathcal E_\rho$，以 $\rho |D v||D u|$ 支配混合型，故 $u\in\operatorname{Dom} C_\rho$ 并有上述作用。对代数用该稿 (5) 的带权高矩及相同的乘积链式公式。

## 正时间后的角向算子

对于任意 $u\in\mathcal E_\rho$ 和 $t>0$，$P_t=e^{-tA}$，有
$$
       \boxed{\quad
        \|L_\ell P_t u\|_2
              \le C t^{-1/2}\|(t+|y-o|) D u\| .
             \quad}                                                      \tag{4}
$$
若 $F$ 仅读半宽 $R$ 的方片 $Q_R(o)$，不预设其法向能量，则
$$
                  \|L_\ell P_t F\|_2\le C(1+R/t)\|F\|_2 .           \tag{5}
$$
特别 $P_t F$ 可在 $A$ 与 $L_\ell$ 两份算子图范数中同时用有界正高度紧支预测逼近。

证明时在 (3) 之后的速度比较取 $\tau=t$。令 $v=D P_t u$，则
$$
        \mathfrak h(\sqrt{\rho_R}v)
             \le C |\langle\sqrt{\rho_R}v,\sqrt{\rho_R} K v\rangle|
                       +C t^{-1}\|\sqrt{\rho_R}v\|^2 .
$$
由[传播 (2)–(3)](propagation.md)，$\|(t+r_y)v\|+t\|(t+r_y)K v\|\le C\|(t+r_y)D u\|$，故上式统一于 $R$。送 $R\to\infty$，再用 $w/\sqrt\rho$ 乘法界，按 (2) 的同一型核识别给 (4)。对于局部 $F$，在前一半时间用[传播 (4)](propagation.md)，后一半时间用 (4)，证 (5)。取同片内有界面柱函数二次逼近 $F$，(5) 对差及 $A P_t$ 的谱界即给共同图逼近。

这一估计只保证从固定局部输入经正时间平移后的图逼近，尚未用它证明所有角向算子域向量的同类逼近。
