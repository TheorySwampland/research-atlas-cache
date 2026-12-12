# 远剖面的正一阶质量图

Lacia，ising-06，2026-12-12 UTC。采用[实时间格 (1)](strip.md)、[独立热时和推进的图阶 (1)–(9)](regularity.md)、[两热时 (1)–(6)](../jet/affine.md)及相同的候选前提。每次固定一枚实际切线。$D_M=(1+M^2)^{1/2}$，$\mathcal H^q$ 按 $(1+L)^{q/2}$ 计阶，$L=M^2+k^2$。写 $Z_j=(tL)^j e^{-tL}\zeta_\eta$，$\chi$ 是横质心开间隙内光滑紧支窗。下文指数损失 $\rho>0$ 可以任意小，$0<t\le1$。

## 两窗上同一条直线

设 $g$ 实光滑有界，各阶导数有界，在两横窗邻域等于同一仿射函数 $A(x)=c+dx$。记 $V=G_g-c-dY$。则对 $0\le q\le1$，任意固定非负整数 $p,j$，
$$
  \boxed{\quad
      \left\| D_M^q(1+k^2)^{p/2}\chi(Y)V Z_j\right\|
               \le C_{q,p,j,\rho}\, t^{1-\delta-q/2-\rho}.
  \quad}                                                          \tag{1}
$$
尤其 $q=1$ 的指数可取任意小于 $1/2-\delta$ 的正数。$g$ 为远剖面时 $c=d=0$。这里 $dY$ 只在光滑横窗内使用。

对这样的 $g$，先有负阶上盖
$$
       \|\chi V Z_j\|_{\mathcal H^{-2r}}
           \le C t^{1+\gamma},\qquad
       \delta<r<1/2,\qquad 0<\gamma<\min(r-\delta,(3-4\beta)/10).
                                                                    \tag{2}
$$
对远剖面且紧支时这是实时间格 (1)。允许有界光滑的两窗共同仿射时，按两热时 (4)–(6) 的证明两枚 $D_i g$ 都为零，实时间格 (2) 的 $F$ 两次均取 $A$。单腿用 t16w [内段 (1)](../../20261211-conformal-locality/marginal/interior.md#结论)，同样没有端点主项。舍去格的 $Y$ 先移到固定测试窗。因此[实时间格 (8)–(12)](strip.md#实轴反演)给完全相同的指数，任意固定次数热时导数亦然。双楔乘法对有界 $g$ 可由加常数拆为两非负有界剖面，$b(c+dY)$ 单独用真实平移和零旋转求导。没有把无界剖面直接送入有界剖面的模包含。

取 $\chi$ 实，复值情形分开处理。令 $F=\chi V$。它是光滑有界的共同乘子，因 $\chi(Y)Y$ 有界。按 t16w [平方乘子 (3)](../../20261211-conformal-locality/midpoint/arc.md#乘子的图估计)，其二重对易子为
$$
 \begin{aligned}
   \Gamma(F)&=\tfrac12[F,[L,F]]\\
      &=\chi^2 G_{(g'-d)^2}
          +2\chi\chi' V(G_{g'}-d)+(\chi')^2 V^2 .
 \end{aligned}                                                     \tag{3}
$$
具体在每个共同谱点，位置概率为 $p$，将 $F$ 的变分剖面导数 $\chi(g'(x)-d)+\chi' V$ 取 $p$ 下的平方平均即可。$Y$ 可先按该稿对一次矩的有界逼近处理，或用外部微分直接得到 (3)。$g'-d$ 及其平方均在两窗邻域为零。式 (3) 中每项有一个可用 (2) 的因子，另一个因子在当前窗稍大邻域为有界的 $\mathcal H^{\pm 2r}$ 乘子。故
$$
 \begin{aligned}
      |\langle Z_j,\Gamma(F)Z_j\rangle|
       &\le C t^{1+\gamma-r-s/2},\qquad 2\delta<s<\min(2r,1/2).
 \end{aligned}                                                     \tag{4}
$$
另一槽只用 $\|Z_j\|_{\mathcal H^{2r}}\le C t^{-r-s/2}$，由 $\zeta_\eta\in\mathcal H^{-s}$ 即得。

置 $X=\|F Z_j\|_{\mathcal H^1}$，$Z_j$ 在 $L$ 的域内。平方乘子公式给
$$
   X^2=\Re\langle F(1+L)Z_j,F Z_j\rangle
                           +\langle Z_j,\Gamma(F)Z_j\rangle .
$$
这里 $(1+L)Z_j=Z_j+t^{-1}Z_{j+1}$。由 (2) 和 (4)，
$$
   X^2\le C t^\gamma\|F Z_j\|_{\mathcal H^{2r}}
                          + C t^{1+\gamma-r-s/2}.
$$
取 $\theta=(1-2r)/(1+2r)$，则 $\|F Z_j\|_{\mathcal H^{2r}}\le C t^{\theta(1+\gamma)}X^{1-\theta}$。选 $s$ 充分靠近 $2\delta$，使 $r-\gamma>s/2$。若第一项控制左边，得到 $X\le C t^{\gamma+\theta/(1+\theta)}=C t^{1/2+\gamma-r}$。若第二项控制左边，所得幂更高。再在 $\mathcal H^{-2r}$ 和 $\mathcal H^1$ 之间插值，得
$$
              \|\chi V Z_j\|_{\mathcal H^q}
                         \le C t^{1+\gamma-r-q/2},\qquad -2r\le q\le1 .
$$
取 $r$ 充分接近 $\delta$、$\gamma$ 充分接近 $r-\delta$，即得 (1) 的 $p=0$ 情形。将 $k^m$ 穿过 $\chi V$ 时只新增光滑内段窗和 $G_{g'}-d,G_{g^{(h)}}$，$h\ge2$。它们都属于相同的远剖面类。$k^m Z_j$ 只需把 $\eta$ 换为常数倍的 $(\partial_y+\partial_z)^m\eta$。因此 (1) 对任意固定 $p$ 成立。

## 全横轴和精确上幂

上节的证明只用本端的负阶读数。另采用 07 [双磁距离 (1) 的共轭热群估计](../../20261211-ising-c4-07-radial-comparison/wave/distance.md#复热参数估计)（Git blob `23111bf4f6`）在指定纤维的版本，可在 (1) 同时撤去 $\chi$ 和 $\rho$。具体地，
$$
 \boxed{\quad
      \|D_M^q(1+k^2)^{p/2} V Z_j\|
            \le C_{q,p,j} t^{1-\delta-q/2},
           \qquad 0\le q\le1 .
 \quad}                                                           \tag{1a}
$$
这条推论不需双楔乘法。若只用已有距离式而不追求精确幂，全横轴版本也可直接带任意小损失使用。

取非负光滑 $h$ 在两窗稍小的邻域为零、远处为 $|x|$，使
$$
         |g(x)-A(x)|+|g'(x)-d|^2\le C h(x)^2 .
$$
可先用递增的有界近似且保持统一斜率。令 $Q=\sqrt{G_{h^2}}$，先固定有界近似并将根号换成 $Q_\lambda=\sqrt{G_{h^2}+\lambda}-\sqrt\lambda$。由 07 距离稿，$e^{-\tau Q_\lambda}\zeta=\zeta$，且对 $|z-t|\le t/4$、$\tau>0$，共轭热群 $T(z)=e^{\tau Q_\lambda}e^{-zL}e^{-\tau Q_\lambda}$ 有
$$
        \|T(z)\|_{0\to0}+\sqrt t\,\|T(z)\|_{-1\to0}
                              \le C e^{C\tau^2t}.
$$
此处阶数按 $\mathcal H$。令 $P_D$ 为 $\sqrt{1+L}$ 的 $[D,2D)$ 谱投影，$D=1,2,4,\ldots$。t16w [双磁波 (2)](../../20261211-conformal-locality/shellflux/pair.md)给 $\|P_D\zeta\|\le CD^{2\delta}$。不需断言 $\zeta\in\mathcal H^{-2\delta}$，直接在 $T(z)$ 输入端分段，
$$
  \|T(z)\zeta\|\le C e^{C\tau^2t}
      \sum_D D^{2\delta}\min\{1,t^{-1/2}/D\}
                   \le C' e^{C\tau^2t}t^{-\delta} .
$$
用到 $0<2\delta<1$。分段施于整个共轭乘积，未将 $e^{-\tau Q_\lambda}$ 穿过 $P_D$。在圆盘作 Cauchy 估计，再按 07 稿解除根号与 $h$ 的截断，得到 $\|e^{\tau Q} Z_j\|\le C_j e^{C\tau^2t}t^{-\delta}$。取 $\tau=t^{-1/2}$ 即得
$$
           \|G_{h^2}Z_j\|\le C_j t^{1-\delta}.
$$

令 $f_R=(g-A)\omega(\cdot/R)$，$\omega$ 实光滑紧支，在零点附近为一。对充分大 $R$，$|f_R|+|f_R'|^2\le C h^2$，常数与 $R$ 无关。于是 $\|G_{f_R} Z_j\|\le C_j t^{1-\delta}$。对 $G_{f_R}$ 作平方乘子计算，
$$
 \begin{aligned}
   \|\sqrt L G_{f_R} Z_j\|^2
      &=t^{-1}\Re\langle G_{f_R}Z_{j+1},G_{f_R}Z_j\rangle
                                   +\langle Z_j,G_{(f_R')^2}Z_j\rangle\\
      &\le C_j t^{1-2\delta}.
 \end{aligned}
$$
各谱点的一阶矩有限且质心为零，故 $G_{f_R}\to V$ 逐谱点成立。由 $G_{h^2}$ 的支配在 $Z_j$ 上取普通强极限，再用闭图弱下半连续性得 $V Z_j$ 的相同一阶图界。插值得 (1a) 的 $p=0$。对固定 $p$ 可先把 $k$ 穿过 $G_{f_R}$，所需 $f_R^{(m)}$ 与其一阶导数平方均有相同的 $C_m h^2$ 上盖，因在两窗附近恒零、远处至多线性增长。仍由共同横移将多出的 $k$ 权加在 $\eta$ 的导数上，最后以闭图取极限即可。

## 任意光滑剖面

设 $g$ 光滑有界且各阶导数有界，可在两端取不同值和斜率。仍用 $R_g=\Delta_g E_t\zeta_\eta$，此处 $\Delta_g$ 带端点参数。对任意固定 $p$、$0\le q<1$，有
$$
 \boxed{\quad
  \|D_M^q(1+k^2)^{p/2}\chi R_g\|
     \le C_{p,q,\rho}\,t^{e(q)-\rho},\qquad
  e(q)=\frac{1-\delta/2-2\delta^2-(1+\delta/2)q}{1+2\delta}.
 \quad}                                                           \tag{5}
$$
若在两横窗邻域分别仿射，两条直线允许不同，则可将幂换为
$$
           e_{\rm aff}(q)=
                  \frac{1-2\delta^2-(1+\delta)q}{1+2\delta}.         \tag{6}
$$
这里 (5)–(6) 是局部估计。它们未把依赖 $y,z$ 的 $\Delta_g$ 当成固定乘子代入平方乘子公式。

给出低端图。任取 $\delta<r<1/2$，先在正紧 $b$ 带使用共同热时。混合差按[两热时 (1)](../jet/affine.md#结论)为 $O(\epsilon^{1+\gamma})$。单腿按[当前点的分解](regularity.md#任意光滑剖面的单磁槽)。切向项为 $-\epsilon e^{-\epsilon a_i}\Psi_{\partial_i((D_i g)\eta)}$，在图配对中是 $O(\epsilon)$。对剩下的真空腿仍可插入严格负转移，在有效带上将该页 (2) 取 $Q(x)=e^{-x}$ 于 $x\ge0$，负半轴作 Schwartz 延拓。用 (2) 后的零阶抵消和一次余项，得 $O(\epsilon^{1-\delta/2})$ 的普通范数。t16w [负频窗 (5)](../../20261211-conformal-locality/marginal/negative.md#共同频带的加强)将测试槽送入普通空间，故同阶配对成立。非有效带由[内段支撑](../../20261211-conformal-locality/marginal/interior.md#横质心的选择)或实时间稿 (3)、(5) 的同一 Taylor 估计支付，均允许当前的一个 $Y'$ 因子。若两窗分别仿射，按 t16w 内段单腿剩余项本身有严格超过一阶的幂，故整份为 $O(\epsilon)$。

按[两种权转换](regularity.md#横移后的热乘子)及任意高横向阶数插值，所得 $\chi R_g$ 在 $D_M^{-2r}$ 且带任意固定次 $k$ 权的图中，正紧 $b$ 带二次范数为 $O(\epsilon^{h-\rho})$，其中一般 $h=1-\delta/2$，分别仿射 $h=1$。要在 $b=3/2$ 取值，可直接对共同热时式乘一枚稍大正带的光滑窗，再对 $\log b$ 作一维 Sobolev 插值。任意固定高次导数在同一负阶图中一致有界，因为 $a$ 的对数热乘子有界，$b$ 只另出现为有界前因子或 $t=\epsilon/(2b)$ 的分母。用任意高阶插到一阶，损失可任意小。重标后得到固定 $t$ 的
$$
               \|D_M^{-2r}(1+k^2)^{p/2}\chi R_g\|
                                \le C_{p,r,\rho} t^{h-\rho}.
$$
高端用[图阶 (7)–(8)](regularity.md#降低交换子的测试阶数)的 Duhamel 积分。它在每个 $0<\alpha<1$ 均成立，幂 $(1-\alpha-s)/2$ 允许负值，因为只需两积分端的指数各小于一。令 $\alpha\uparrow1$、$s\downarrow2\delta$，上盖指数趋于 $-\delta$。在低端与此高端间插值，取 $r\downarrow\delta$，所得幂可任意逼近
$$
                    \frac{(1-q)h-(q+2\delta)\delta}{1+2\delta}.
$$
分别代入两种 $h$ 便是 (5)–(6)。各处幂损失之和可以预先取小于所给 $\rho$。

## 对局部推进的应用

对实光滑紧支 $g$ 取 $l'=xg'-g$ 如[图阶 (1)](regularity.md#两种图)。该式的测试费用
$$
               \|D_M^{2-\alpha}\psi\|+\|D_M^{-\alpha}J\psi\|
$$
可用以下范围，允许内部质量和自旋无上界。各范围仍要求 $J$ 的真实算子输入及横质心支在固定内段。

* 一般 $g$，可取 $1/2<\alpha<(1-\delta/2-2\delta^2)/(1+\delta/2)$。右端严格大于 $2/3$。
* $g$ 在两窗分别仿射时，$l$ 也分别仿射。可取 $1/2<\alpha<(1-2\delta^2)/(1+\delta)$。
* 若 $g$ 在两窗均等于 $A$ 且 $\int_y^z(g(x)-A(x))\,dx=0$，则 $l$ 在两窗也是同一条直线。可直接取 $\alpha=1$。对远剖面只须它在两磁窗之间的积分为零，外侧两个分支不必消矩。

证明按[图阶 (9)](regularity.md#降低交换子的测试阶数)。各范围恰保证 $R_g,R_l$ 在局部 $D_M^\alpha$ 图中乘任意固定次数 $k$ 权后有正幂。此处可在测试支撑稍大邻域插 $\chi=1$，所以 $Y L R_g$ 的 $Y$ 可在测试侧保留，$k^2$ 可在右侧直接作用于 $\chi R_g$。首行只需测试的 $D_M^{2r}$ 权，因 $2r<1\le2-\alpha$ 已被包括。另在最后一种情形，若 $A(x)=c+dx$，则两端之间 $l(z)-l(y)=-c(z-y)-2\int_y^z(g-A)$，从而给出所用的同一直线条件。

[两个不同常值](plateau.md)进一步将 (1a) 推到两窗斜率相同、截距可不同的情形。该稿 (6) 因此撤去上一条 $\alpha=1$ 所需的中间积分条件。

**界限。** 以上未得到任意光滑 $g$ 的 $\alpha=1$ 结论。式 (1a) 对 $\chi V Z_j$ 的普通范数上盖仍容许在除以 $t$ 后增长，不能据此声称普通范数的法向导数趋零。
