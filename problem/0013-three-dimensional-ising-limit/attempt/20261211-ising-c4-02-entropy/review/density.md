# 角谱密度的逐点下界

ising-c4-02，Lacia。条件定理。使用 [收缩窗 (2)–(9)](window.md)、[角窗全纯界](chirp.md)、[全轨道测度与质量表示](../balance/angular.md) 的全部前提。这里的 $m$ 是 [全轨道自旋反证](../balance/spin.md) 中的 $\sigma$ 有限伸缩不变测度。只对该积分使用质量坐标的平移正则性。本页的窄窗下界比 [收缩窗 (1)](window.md) 强，可直接替代其宽度门槛。

## 结论

取 $L=-2MS/(1+M^2),\ N_1=\nu(1)Z$，$E_1(w)=\|(1+M^2)^{1/2}w\|^2$。在非零实轴上定义正测度
$$
                \omega(A)=E_1(\mathbf1_A(L) N_1).
$$
该测度有 Lebesgue 密度 $d$，且
$$
       \boxed{\quad
        \lim_{R\to\infty}
           \operatorname*{ess\,inf}_{|s|\ge R} s^2d(s)=B/\pi .
       \quad}                                                       \tag{1}
$$
两条半轴分别如此。可将 $N_1$ 换为 $Y_1^\natural=\mathscr R(1)N_1$。细化地，当 $R$ 充分大时，
$$
  s^2 d(s)\ \ge\ B/\pi-C R^{-2/7}\log^{3}(2+R)
                    \qquad(R\le |s|\le2R,\ \text{几乎处处}).        \tag{2}
$$
因此在 [收缩窗 (1)](window.md) 中，对于**任意** $\Delta_R>0,\ \Delta_R/R\to0$，包括宽度趋零的情形，仍有
$$
 \liminf_{R\to\infty}\frac{R^2}{\Delta_R}\,
       \omega(R x_R+\Delta_R I)\ \ge\ \frac{B\,|I|}{\pi x^2}
                  \qquad(0\ne x_R\to x\ne0) .                       \tag{3}
$$
若 $\Delta_R R^{1/7}/\log^6(2+R)\to\infty$，则有完整极限，等号成立。特别允许固定宽度，或 $\Delta_R=R^{-\epsilon}$ 且 $0<\epsilon<1/7$。$I$ 为固定有界区间。对任意更小宽度未给逐点上界，整数自旋的临界值可产生单侧平方根奇性。

(1) 意味着只要在一个符号上能找到任意趋于无穷的角值附近，正 Lebesgue 测度集合上 $s^2 d(s)$ 的上界沿列趋零，就能排除 $B>0$。尚未证明这样的缺口一定存在。

## 角带上的光滑振幅

先在正半轴工作，固定实 $f\in C_c^\infty((0,\infty))$，在 $[1,2]$ 的稍大紧邻域恒一。以下 $v>2,\ \ell=\log(2+v)$。按 [收缩窗](window.md)，
$$
 \begin{gathered}
       L_v=-2MS/(v^2+M^2),\qquad
       A_v=(M Y_v^\natural/v,Y_v^\natural),\qquad b_v=f(L_v)A_v,\\
       \mu_v(A)=\|\mathbf1_A(L_v)b_v\|^2,\qquad
                   n(\lambda)=\frac B\pi |f(\lambda)|^2/\lambda^2.
 \end{gathered}
$$
两分量均取内部空间。在正质量自旋 $j$ 行用 $s=\log(M/v)$ 作变量，在原 $dM$ 表示中乘 $\sqrt M$ 转到 $ds$。此时 $L_v$ 乘以
$$
                      \lambda_j(s)=-(j/v)\operatorname{sech}s .
$$
记 $b_{v,j}(s)$ 为这份表示中的向量。由伸缩酉的质量表示及 [收缩窗 (4)](window.md#真实的平滑增量)，
$$
       \sum_j\|\partial_s^k b_{v,j}\|_{L^2(ds)}^2
                           \le C_k\ell^{2k},\qquad 0\le k\le3 .      \tag{4}
$$
说明这里为何能对 $s$ 求导。[正质量表示](../balance/angular.md) 中 $U_a u(M)=\sqrt a\,u(aM)$，故 $U_{1/p}$ 在 $s$ 上是平移 $s\mapsto s-\log p$，并保持自旋。两分量同时有 $A_{vp}=\sqrt p\,U_{1/p}A_v$。于是
$$
          \sqrt p\, U_{1/p} b_v=f(pL_{vp})A_{vp}.
$$
在 $p$ 近一处，右端对 $p$ 的导数均为固定离零 $L_v$ 窗内的向量。对 $f(pL_{vp})$ 的固定阶导数一致有界，对 $A_{vp}$ 的三阶图估计同 [全纯界 (5)](chirp.md#固定角窗里的导数)，Cauchy 取三阶即可。由平移群的强导数得到 (4)。没有要求静止自旋重数有限。

令 $q_j(s)=\|b_{v,j}(s)\|^2$。圆括号内的常数可随固定窗改变。由一维 Sobolev 估计 $\|u\|_\infty^2\le2\|u\|_2\|u'\|_2$ 及 Cauchy，
$$
           \sum_j\|q_j^{(k)}\|_\infty\le C\ell^{k+1}
                           \qquad(k=0,1,2).                         \tag{5}
$$
每个非零自旋在两半轴 $s>0,s<0$ 分别做变量替换即可看出 $\mu_v$ 绝对连续，临界点 $s=0$ 本身无原子。$j=0$ 被 $f$ 消去。去掉 $f$ 和取 $v=1$ 的绝对连续性只须同一换元，不需导数。下面记 $\mu_v$ 的密度为 $m_v$，与 [收缩窗 (8)](window.md) 中的局部平均符号区分。

## 正平方根奇性

对 $j<0$ 写 $a_j=-j/v$，只保留 $a_j$ 不小于 $f$ 支撑下端者。在 $\lambda>0$ 的固定紧区间上，
$$
        m_v(\lambda)=\sum_{a_j>\lambda}
              \frac{F_j(\lambda)}{\sqrt{a_j-\lambda}},\qquad
        F_j(\lambda)=
        \frac{a_j}{\lambda\sqrt{a_j+\lambda}}\,
                  (q_j(s)+q_j(-s)),\quad
                   s=\operatorname{arcosh}(a_j/\lambda) .           \tag{6}
$$
这是对 $|\partial_s\lambda_j|=\lambda|\tanh s|$ 的直接换元。为在全轴上使用，先取常数 $A>2\sup\operatorname{supp}f$。$a_j>A$ 时，$\lambda$ 在支撑内离临界值相距固定比例，原密度及其一阶导数之和由 (5) 控制为 $O(\ell^2)$。这一部合称 $m_{\rm far}$，有同一固定紧支。

对 $a_j\le A$，把 $F_j$ 在 $\lambda$ 低于支撑时补零，取至 $a_j$ 的左极限。则
$$
  c_j=F_j(a_j)\ge0,\qquad
       \sum_{a_j\le A} c_j\le C\ell,\qquad
       \sum_{a_j\le A}\|F_j'\|_\infty\le C\ell^3 .                  \tag{7}
$$
事实上 $s\to0$ 时 $q_j'(s)-q_j'(-s)$ 至多 $2s\|q_j''\|_\infty$，抵消 $\partial_\lambda s$ 的 $1/s$。远离临界值直接求导。若 $a_j$ 不在支撑内则 $c_j=0$。式 (6) 在 $\lambda\le0$ 仍按补零成立。

置 $k(t)=\mathbf1_{t>0}t^{-1/2}$，$\tau_v=\sum_{a_j\le A}c_j\delta_{a_j}$。于是
$$
             m_v(\lambda)=\int k(a-\lambda)d\tau_v(a)+e_v(\lambda),
        \qquad [e_v]_{C^{1/2}(\mathbb R)}\le C\ell^3 .               \tag{8}
$$
这里 $[\,\cdot\,]$ 为齐次 Hölder 半范数。每一近端余项 $(F_j(\lambda)-c_j)k(a_j-\lambda)$ 的模在靠近端点时至多 $\|F_j'\|_\infty\sqrt{a_j-\lambda}$，导数至多 $C\|F_j'\|_\infty/\sqrt{a_j-\lambda}$。积分给所需半范数。远端已有更好的一阶界。

## 两次 Abel 积分控制所有奇性系数

令 $\mathcal A g(x)=\int_x^\infty g(y)/\sqrt{y-x}\,dy$。按分布，
$$
          -\partial_x\mathcal A m_v
                    =\pi \tau_v+\epsilon_v(x)\,dx,\qquad
                         \|\epsilon_v\|_\infty\le C\ell^3 .         \tag{9}
$$
这里直接对 (6) 积分，不对 (8) 的两项在整个负半轴分别作无穷积分。对 $a_j\le A$，单项积分为
$$
     \mathbf1_{\{x<a_j\}}\int_0^1
        \frac{ F_j(x+(a_j-x)t)}{\sqrt{t(1-t)}}\,dt .
$$
向下的跳跃为 $\pi c_j$，连续部分的导数受 $C\|F_j'\|_\infty$ 控制。远端用 $m_{\rm far}$ 的固定支撑和一阶界。这就给出 (9)。

## 导数的局部质量

取非负 Schwartz 概率密度 $\phi$，其 Fourier 变换光滑紧支，在零点附近 $\phi$ 有正下界。可将非负紧频光滑窗的 Fourier 变换取模平方再归一。记
$$
       H=v^{4/7},\qquad \delta=H^{-1},\qquad
                    \phi_\delta(t)=\delta^{-1}\phi(t/\delta).
$$
由 [收缩窗 (8) 后的自举](window.md#质量自举与去平滑)，任一宽度 $\delta$ 的角带有 $\mu_v$ 质量 $O(1/H)$。同时对该稿的导数向量 $b'=\partial_p[f(L_{vp})A_{vp}]|_{p=1}$ 有
$$
   \left\|(1+H|L_v-z|)^{-2}b'\right\|^2
                       \le C H^{-1/2}\ell^3
                               \quad(z\in\mathbb R).
$$
确实 $b'$ 在 $s$ 表示中等于 $(1/2-\partial_s)b_v-(x f'(x))(L_v)A_v$，由 (4) 及同一估计用于 $x f'(x)$，有 $\sum_j\|b'_j\|_\infty^2\le C\ell^3$。对每个 $j$，将 $s$ 限于 $\lambda_j(s)$ 落在固定紧支的区间，宽度 $a\le1$ 的任一角带的原像长度为 $O(\sqrt a)$，直接对 (6) 的换元密度积分即可。故按二幂角带求和得到上式。

在 [收缩窗 (8)](window.md#对称相位与局部误差) 的证明中，只改其右侧第三项。对该稿 (7) 中第二行取 $N=4$，把 $(1+H|L_v-z|)^{-2}$ 分给两槽各一份。因此第三项从 $(H\ell/v)m_v(z)^{1/2}$ 改成至多 $C(H/v)H^{-1/4}\ell^{3/2}H^{-1/2}$，最后的 $H^{-1/2}$ 是未求导的局部质量平方根。乘 $H$ 后，得到
$$
 \begin{split}
       \|\phi_\delta*m_v-n\|_\infty
        &\le C\left(\delta+\frac{H\ell}v+\frac{H^3\ell^2}{v^2}
                  +\frac{H^{5/4}\ell^{3/2}}v+\frac{H^3}{v^2}\right)\\
        &\le C' v^{-2/7}\ell^{2}=:\eta_v .                         \tag{10}
 \end{split}
$$
第一项允许把光滑密度 $n$ 与其卷积互换。$H$ 满足该稿 (6)。选取的 $\phi$ 若非偶，可统一反射。

对 $|x-y|\le C\delta$，核差一次范数 $\int|k(t-x)-k(t-y)|dt\le4\sqrt{|x-y|}$，故
$$
   |(\mathcal A(\phi_\delta*m_v))(x)-
                    (\mathcal A(\phi_\delta*m_v))(y)|
                              \le C'(\delta+\eta_v\sqrt\delta).
$$
这里 $\mathcal A n$ 有有界导数。卷积和 $\mathcal A$ 对可积紧支原密度可由正性换序，再用分布导数。将 (9) 卷积后在稍大的区间上积分，利用 $\phi\ge0$ 在原点邻域有正质量以及 $\tau_v\ge0$，得
$$
 \boxed{\quad
      \sup_z\tau_v([z-\delta,z+\delta])
            \le C(\delta\ell^3+\eta_v\sqrt\delta)
            \le C' v^{-4/7}\ell^3 .
 \quad}                                                            \tag{11}
$$
临界值可以很密集，(11) 控制其合计而不按个数收费。

## 去掉平滑

对 $t\ne0$，令 $k_\delta^*$ 为对 $k$ 用 $\phi_\delta$ 或其反射平滑。直接放缩得到
$$
 k_\delta^*(t)-k(t)\le C\delta^{-1/2}(1+|t|/\delta)^{-3/2}.
$$
在 $|t|\ge\delta$ 同一上界也控制差的绝对值。事实上 $|t|\le2\delta$ 时用卷积的 $O(\delta^{-1/2})$ 界及 $k\ge0$，对绝对值另限 $|t|\ge\delta$。更远处把卷积变量分在 $|t|/2$ 内外，内侧用 $|k'|\le C|t|^{-3/2}$，外侧用迅降。故 (11) 在长度 $\delta$ 的相邻区间求和，给
$$
   (\phi_\delta*m_v)(\lambda)-m_v(\lambda)
       \le C\left(\ell^3\sqrt\delta+
                        \delta^{-1/2}v^{-4/7}\ell^3\right)
       \le C' v^{-2/7}\ell^{3}
$$
于几乎处处成立。这里用 (8) 估计连续项。合并 (10) 得 $m_v\ge n-O(v^{-2/7}\ell^{3})$。在 $[1,2]$ 上，按伸缩恰有 $m_v(\lambda)=v^2 d_Y(v\lambda)$，其中 $d_Y$ 是 $Y_1^\natural$ 的 $E_1$ 角密度。负轴时以 $-\lambda$ 读并换一个 $f$。由于换轴酉反转自旋，得到 (2)。用 [有号角尾](../tail.md) 已有的固定倍率区间极限给 (1) 的相反方向，再积分即得 (3)。

为核实较宽区间的上界，$m_v(\lambda)-n(\lambda)$ 只须额外保留 $0<a_j-\lambda<\delta$ 的正奇性。对长度 $\epsilon\le\delta$ 的任一区间，可能贡献的 $c_j$ 总量由 (11) 控制，每个平方根核在该区间积分至多 $2\sqrt\epsilon$。故其平均上盖多出
$$
                 C v^{-4/7}\ell^3/\sqrt\epsilon .
$$
对 $\epsilon>\delta$ 分成宽度介于 $\delta/2$ 和 $\delta$ 的小段即可。代入 $\epsilon=|I|\Delta_v/v$ 得完整的区间断言。单点区间直接由绝对连续性处理。

## 适用边界

(2) 的下界允许正的单侧尖峰，不表示归一密度一致收敛。对单枚切线缺少同一空间上的质量平移酉，未使用本页。即使在不变测度上，也还需从实际 Ising 排除处处成立的正下界。
