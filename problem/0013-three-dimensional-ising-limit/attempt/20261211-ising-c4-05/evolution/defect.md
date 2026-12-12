# 逆质量波在真实面梯度中的有限余项

**ising-c4-05，条件证明。** 使用[单点谱标架 (1)–(5)](frame.md)、[法向能量](../energy/normal.md)、[单点能量 (1)–(4)](../energy/potential.md)、c4-07 的[半空间质量逆波 (1)–(5)](../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md)及其候选输入。先在任一实际磁切线 $X$ 内工作。

## 结论

令 $\mathbf P$ 为真面水平自伴动量，$A$ 为正时间生成元，$\mathsf M^2=A^2-|\mathbf P|^2$ 为质量平方。记
$$
 \begin{aligned}
    q_h(x)&=\mathsf M^{-2}u_{\Theta(x,h)},\qquad
    q_h(g)=\int g(x)q_h(x)\,d^2x,\quad h>0,\\
    V(p,t)&=V_\Theta(p,t),\qquad
    k=|p|,\quad b_k(t)=\sinh(kt)/k,\quad b_0(t)=t,\\
    S(p,h)&=U_{p,\mathrm{tr}}\left(e^{-h\sqrt{k^2+m^2}}\right)
                =\int_h^\infty b_k(t-h)V(p,t)\,dt,\qquad
    Q_h=S(0,h).
 \end{aligned}
$$
$q_h$ 是 07 端定义在半空间一侧的逆质量波的真面代表。$Q_h$ 是单点能量空间内的二次法向权向量。$m$ 为质量。积分记号遵循标架稿，$V(p,t),S(p,h)$ 是 $\mathcal H_0$ 内的向量。

有连续的 $\mathcal H_0$ 值函数
$$
 \boxed{\begin{aligned}
   D_X(p)
      &=\lim_{h\downarrow0}\big[S(p,h)-Q_h\big]\\
      &=\int_0^\infty
           \big[b_k(t)V(p,t)-t V(0,t)\big]\,dt,\\
   \|D_X(p)\|&\le C\sqrt{k},\qquad
   \|S(p,h)-Q_h-D_X(p)\|\le C k\sqrt h .
 \end{aligned}}                                                     \tag{1}
$$
被积向量的范数在两个端点都可积。取 $\nabla u(y)$ 表把 $u$ 送入真实平面各位置能量空间后，再按平移搬回 $\mathcal H_0$，如下节定义。对光滑紧支面权 $g$，有
$$
 \boxed{\begin{aligned}
  \nabla q_h(g)(y)&=g(y)Q_h+\mathcal D_X g(y)+E_h(y),\\
  \widehat{\mathcal D_X g}(p)&=\widehat g(p)D_X(-p),\\
  \|\mathcal D_X g\|_{L^2_y(\mathcal H_0)}
       &\le C\|g\|_{\dot H^{1/2}},\qquad
  \|E_h\|_{L^2_y(\mathcal H_0)}
       \le C\sqrt h\,\|\nabla_P g\|_2 .
 \end{aligned}}                                                     \tag{2}
$$
这里 $\nabla_P$ 是面上通常的空间导数，与 $\nabla$ 区分。由[标量判据](scalar.md)，若 $D_X=0$ 则该切线有尺度律。下文还给出无限质量轨道上的有界标量检测。**未得到使 $D_X$ 消失的估计。**

## 能量向量的水平 Fourier 变换

对支在正高度紧集上的读数 $F$，令
$$
       \nabla u_F(y)=v_0(\tau_{-y} F).
$$
由能量密度和平移，$\int\|\nabla u_F(y)\|^2d^2y=\|A^{1/2}u_F\|^2$。因此可先按 $u_F$ 取商，再延拓到整个 $\operatorname{Dom}A^{1/2}$。确实正时间 $t$ 的水平真面柱函数给 $e^{-tA}u$，对固定 $t$ 在二次空间逼近 $u$ 即得型域逼近，然后令 $t\downarrow0$。移动读数支撑向右时 $\nabla$ 作为 $y$ 函数向右同移。

$u_{\Theta(x,h)}$ 本身有正高度分离壳代表，故
$$
     \widehat{\nabla u_{\Theta(g,h)}}(p)
                               =\widehat g(p)V(-p,h) .
$$
要得到逆质量乘子，可先取实多项式 $P$，将原插入换成 $P(\Delta_{x,h})\Theta(x,h)$，其中 $\Delta_{x,h}$ 是三维二阶偏导之和。真面预测即 $P(\mathsf M^2)u_{\Theta(x,h)}$。分离壳的位置导数在型域有意义，由两个高度有正间隔的反射内积核直接微分；对 $\nabla$ 可先用分布导数。由标架稿 (1)，右端多出的因子恰为 $P(m^2)$。谱测度有正指数矩，$m^{-2}$ 在这份向量的二次范数及型范数下均可积成平方。确切地按 $d^2p/(2\pi)^2$ 和 $d\rho_0(m)$ 积分，图范数平方的质量权为
$$
     |\widehat g(p)|^2(1+\lambda)\frac{m^4 e^{-2h\lambda}}{2\lambda},
                    \qquad \lambda=\sqrt{k^2+m^2}.
$$
支在正质量的边际在乘子 $m^{-2}$ 下的平方可积性由 $\rho_0([0,R])\le CR$ 及 $1/\lambda$ 的二维局部可积性得到。按半空间逆波稿的偶多项式稠密性，在该图范数逼近逆质量平方，进而
$$
              \widehat{\nabla q_h(g)}(p)=\widehat g(p) S(-p,h).
                                                                    \tag{3}
$$
特别 $S$ 记录的是实际面上平方根能量的梯度，无需另建一份自由场。由标架稿 (4)，它有前述时间积分表示。

## 去掉高度

由标架稿的单层估计按 $t$ 换单位，
$$
 \begin{aligned}
 \|V(p,t)-V(0,t)\|&\le C t^{-5/2}\min(1,kt),\\
 e^{kt}\|V(p,t)\|&\le C\left[t^{-5/2}+k^{5/4}t^{-5/4}\right].
 \end{aligned}                                                       \tag{4}
$$
首式由 $C^1$ 及范数上盖，次式用质量谱。$0<t<1/k$ 时 (1) 被积向量范数至多 $C k t^{-1/2}$，另端至多 $C k^{1/4}t^{-5/4}$。这证明积分存在、第一上盖及 $p$ 连续性。

若 $0<h\le1/k$，先去掉 $0<t<h$，损失 $O(k\sqrt h)$。在 $h<t<1/k$，把两份系数的自变量由 $t$ 改为 $t-h$，用
$$
     |b_k(t)-b_k(t-h)-h|\le C h k^2 t^2
$$
及 (4)，被积误差至多 $Ch(k^2t^{-1/2}+kt^{-3/2})$。在 $t>1/k$ 直接用 $b_k(t)-b_k(t-h)\le C h e^{kt}$，两份积分总费用至多 $C h k^{3/2}$。合并得 (1)。若 $h>1/k$，用 $\|S(p,h)\|+\|Q_h\|\le C h^{-1/2}$ 和第一上盖即可。配 (3) 及 Plancherel 得 (2)。

## 全轨道上的一个有限系数

现取 c4-07 [全轨道稿 (1)](../../20261211-ising-c4-07-radial-comparison/orbit/average.md)中 $0<r<1$ 的测度 $\mathfrak m$。使用[本端平均稿 (1)](../average.md)的归一，允许总质量无穷。存在 $0\le c_{\mathfrak m}<\infty$ 使
$$
 \boxed{\qquad
        \int\|D_X(p)\|^2\,d\mathfrak m(X)=c_{\mathfrak m}|p|,
     \qquad
        \int \|\mathcal D_Xg\|^2\,d\mathfrak m(X)
             =c_{\mathfrak m}\|g\|_{\dot H^{1/2}}^2 .
         \qquad}                                                     \tag{5}
$$
右端 $\dot H^{1/2}$ 用 Fourier 权 $|p|d^2p/(2\pi)^2$。若这些上游候选输入成立且 C 失败，这里的 $c_{\mathfrak m}$ 必须严格正。

证明有限性。由单点能量稿 (1)–(2)，平均的质量测度为
$$
                \int d\rho_{0,X}(m)\,d\mathfrak m(X)
                              =\frac\pi6\,dm .
$$
确实 $Q_s,Q_t$ 的配对是 $\int e^{-(s+t)m}d\rho_{0,X}/2$，对其正 Laplace 变换使用唯一性即可。因此 (4) 次式对 $L^2(d\mathfrak m)$ 的范数仍成立。在小 $t$，$\|V(p,t)\|\le\|V(0,t)\|$，且
$$
      \|V(0,t)\|^2=4\pi t\, b_X(2t),\qquad
           \int\|V(0,t)\|^r\,d\mathfrak m\lesssim_{\mathfrak m} t^{-5r/2}.
$$
首式为平面迹核的负导数，次式用伸缩。将 (4) 首式的逐切线上盖用于 $2-r$ 次幂，其余 $r$ 次幂用本式，给
$$
 \left(\int\|V(p,t)-V(0,t)\|^2 d\mathfrak m\right)^{1/2}
       \lesssim_{\mathfrak m} t^{-5/2} \min(1,kt)^{1-r/2}.
$$
因 $1-r/2>1/2$，(1) 的积分即使先取混合范数仍收敛。这里用到 07 端较强的幂，单用本端平均稿的 $\sqrt{b_X}$ 可积性只能在此粗算出对数。各范数可测，可先用有限高度分离磁矩及其导数、真实面预测的柱逼近计算，再用能量标定及截断的向量内积取极限。

把 $X$ 换为 $X_{[a]}=X(a\,\cdot)/g_X(a)$。单点能量向量的尺度因子为 $a^{3/2}$，应力乘 $a^3$，故 $V_{[a]}(p,t)$ 在两空间的自然等距识别下为 $a^{5/2}V_X(p/a,at)$。由 (1) 得 $D_{X_{[a]}}(p)=a^{1/2} D_X(p/a)$。用面内旋转与 $\mathfrak m$ 伸缩不变性即得 (5)。若系数为零，按可数稠密动量及 (1) 的连续性，几乎每条切线均有 $D_X=0$。由[标量判据](scalar.md) 得这些切线上 $\Theta=0$ 在分离二点意义成立，违背 $\int b_X(1)d\mathfrak m=1$。
