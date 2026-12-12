# 窗自身作标时反向谱的全变差首项

在题定三维最近邻、单位耦合、精确临界、零场、无限自由态的归一实际切线 $Z$ 上，取两枚固定非零非负光滑紧支体窗 $f,g$。设 $g_R$ 是沿第一轴平移 $R$ 的 $g$。采用[局部反演 (2)–(5)][inverse]、[两团酉块 (1)–(3)][scatter]、[严格次二次增长 (5)][growth]及[极分解 (1)–(4)][polar]，均为候选。本页更改反向谱中的磁标，原来的无穷远标仍只有[较弱的全变差上盖 (7)][affinity]。

## 结论

按[反向表示 (3)][split]，将远端磁荷换成
$$
          m_f(z)=D_f\log E e^{Z(z)}
               =\frac{E[Z(f)e^{Z(z)}]}{E e^{Z(z)}} .
$$
所得反向谱记为 $\rho^f_{Z,R}$。设 $V_Z=E[Z(f)^2]$，定义
$$
       dP_{Z,R}=\frac{d\rho^f_{Z,R}}{V_Z(1+u)^3},\qquad
       dP_0=\frac{du}{(1+u)^3},\qquad \tau_Z=\sqrt{K_Z(R)} .
$$
$P$ 是有限正测度，不要求质量一。记 $\alpha_{Z,i},\beta_{Z,j}$ 为 $f,g$ 各自正虚根高度，$a_{Z,i},b_{Z,j}$ 仍为两枚**无穷远**磁标权重，如[局部反演][inverse]。

沿 $R\to\infty$ 取 $\delta\downarrow0$ 使 $\tau_Z/\delta\to r_Z<\infty$，$Z=X,Y$。对 $c>0$，省略下标 $Z$ 写
$$
  F_d(s)=\frac{|s|\mathbf1_{\{|s|>d\}}}{\sqrt{s^2-d^2}}-1,\quad
  d_{ij}=\beta_j\sqrt{c a_i b_j},\quad
  D_{Z,c}(s)=\frac1{V_Z}\sum_{\beta_j=c\alpha_i}
                               \frac2{\alpha_i^2}F_{r_Z d_{ij}}(s).
$$
分式只在指标集内计算，$F_0=0$。则
$$
 \boxed{\quad
      \lim_{R\to\infty}\frac1\delta\int |dP_{X,R}-dP_{Y,R}|
       =\sum_{c>0}\frac1{(1+c)^3}
                \int_{\mathbb R}|D_{X,c}(s)-D_{Y,c}(s)|\,ds .
       \quad}                                                       \tag{1}
$$
右侧只和可数个根比，级数有限。也允许 $P_{Y,R}$ 换为 $P_0$，相应 $D_{Y,c}=0$。总变差用绝对质量，不除以二。在每个有界区间内还有总变差收敛
$$
      \frac1\delta (u\mapsto (u-c)/\delta)_* P_{Z,R}
                 \ \longrightarrow\ \frac{1+D_{Z,c}(s)}{(1+c)^3}\,ds .
                                                                    \tag{2}
$$
在不同的归一实际切线 $X,Y$ 上，取[两团根比分离 (4)][resonance]的同一对窗，则
$$
   \boxed{\qquad
        \int |dP_{X,R}-dP_{Y,R}|\asymp_{X,Y,f,g}
                               \sqrt{K_X(R)+K_Y(R)} .
       \qquad}                                                       \tag{3}
$$
上盖对任意两枚给定窗成立。下盖设失败，取右边为 $\delta$ 并使 $r_X,r_Y$ 收敛。一个至少为 $1/\sqrt2$，在对应场的独有首根比处，(1) 相应项严格正。事实上 $F_d$ 在 $|s|<d$ 内是负一，其余两侧为正，且不同 $d$ 的项相加后在中心的区间积分仍严格负，见[区间平均 (7)][inverse]。由此矛盾。该式仍需跨格宽的选择输入方能证明 C。

## 按一个坐标计数

写 $M(v)=E e^{i Z(v)}$，$v=-f/x+g_R/y$，$x,y>0$，$u=x/y$。对实际切线，所有根处 $\partial_x M$ 和 $\partial_y M$ 均非零，见[严格 Rayleigh (1)][ray]。$H_f(v)=E[Z(f)\sin Z(v)]=-x^2\partial_x M(v)$，故由[局部反演 (2)][inverse]的留数推导有
$$
 \begin{aligned}
    d\rho^f_{Z,R}
       &=(x/y)_*\left[
               \frac{2u}y x^2|\partial_x M|\,\delta_0(M)\,dx\,dy
                                               \right]\\
       &=(x/y)_*\left[
          \sum_{x:\ M(-f/x+g_R/y)=0}
                    \frac{2u}y x^2\,\delta_x(dx)\,dy\right].
 \end{aligned}                                                       \tag{4}
$$
这里求和只取正 $x$。一元正实部表示对该非负标成立，亦见[换标 (6)][relay]前。根处标与法向同号的事实也可直接用 $\partial_x M$ 和 $-\partial_y M$ 同号核实。独立时只计 $x=1/\alpha_i$ 的竖直线，令 $y=x/u$ 即给 $2\alpha_i^{-2}\,du$。按 Lee–Yang 乘积及[增长 (5)][growth]，这些系数和为 $V_Z$，所以独立版本恰为 $P_0$。实场曲线随标的读数在此变为未带向量权的计数。跨窗的协方差已在 (4) 的根曲线内，不另给一条水平独立线。

## 全部剂量的共同上盖

在 $x,y$ 上各用固定光滑二幂单位分割，片内写 $x=\lambda X_1,\ y=\mu X_2$，$X_j\in[1/2,2]$。再写 $X_j=\tan(\theta_j/2)$。由[二维坐标 (2)–(4)][chart]，固定 $z=e^{-i\theta_2}$，所求 $e^{i\theta_1}$ 恰为[极分解稿][polar]中 $S(z)$ 在上半圆的特征值，核维数一。所用矩阵 $U$ 取剂量 $1/\lambda,1/\mu$。去掉有限个角不影响 (4)。独立版本将 $S(z)$ 换成 $U^0_{11}$，对应于把原二块自伴矩阵 $T$ 的非对角置零。

对任意绝对值至多一的光滑测试 $\phi(u)$，(4) 加权为 $P_{Z,R}$ 后，每片是
$$
     q_{\lambda,\mu}\int \operatorname{Tr}
             F(\theta_2,S(e^{-i\theta_2}))\,d\theta_2,\qquad
     q_{\lambda,\mu}=\lambda^2
                \frac{\lambda/\mu}{(1+\lambda/\mu)^3}.
$$
这里 $F$ 是 $\phi(\lambda X_1/(\mu X_2))$ 乘有共同 $C^1$ 上盖的角截断。确实 $dy/y=dX_2/X_2$，$x^2=\lambda^2 X_1^2$，余下比值权及导数均有相同上盖。先积 $\theta_2$ 所得原函数关于 $\theta_1$ 的 Lipschitz 常数统一，按[路径稿 (5)][variation]分部或直接用 $\partial_{\theta_1}\phi=-(\sin\theta_2/\sin\theta_1)\partial_{\theta_2}\phi$ 即可。

记 $l(a)=\min(1,a^{-1})$，$L(a)=\int_0^{1/a}\min(1,s)\,ds/s$。按[酉块稿 (2) 及 (3) 的导数][scatter]，
$$
 \begin{aligned}
   \|U_{12}\|_2&\le C\tau_Z\sqrt{l(\lambda)l(\mu)}=:t,\\
   \|U_{11}-U_{11}^0\|_1&\le C\tau_Z^2 l(\lambda)L(\mu).
 \end{aligned}                                                       \tag{5}
$$
第二行沿第二剂量从零加到 $1/\mu$，被积式是两个非对角块的乘积。这里允许剂量比任意大。置 $m=\min(\lambda,\mu)$，有
$$
         \|U-I\|_2^2\le C(1+m^{-4/3}).
$$
事实上 $T$ 的非零谱是 $f+g_R$ 的正负倒根，用 Cauchy–Schwarz 将实指数矩分给两窗，再用[增长 (5)][growth]和 Jensen 公式，模大于 $v$ 的谱数至多 $C v^{-4/3}$ 且谱上界统一。剂量矩阵 $A=\operatorname{diag}(\lambda^{-1}I,\mu^{-1}I)$，$A^{1/2}T A^{1/2}$ 的第 $k$ 个奇异值至多是 $T$ 的相应值除以 $m$，用有限秩逼近可知。对每个奇异值 $s_k$，$\|U-I\|_2^2$ 中的贡献为 $4s_k^2/(1+s_k^2)$。在一处分段求和得到上述界。

因此[极分解 (4)][polar]中 $n$ 可取 $C(1+m^{-4/3})$，因为 $V_j$ 到 $U_{jj}$ 的迹距离至多 $t^2$。用 $V_0=U_{11}^0$，得片上的变差估计
$$
 \boxed{\quad
    \int|dP_{Z,R;\lambda,\mu}-dP_{0;\lambda,\mu}|
         \le C q_{\lambda,\mu}\big[t(1+m^{-4/3})
                                  +\tau_Z^2 l(\lambda)L(\mu)\big].
      \quad}                                                         \tag{6}
$$
两个角段按固定倍数略微放大即可，光滑测试足以读取总变差。

右边除以 $\tau_Z$ 有二幂可和的共同上盖。只看 $m\le C_{f,g}$，其余片同时无根，由 $T$ 的范数上盖。若 $\lambda=m\le\mu$，则 $q_{\lambda,\mu}\asymp m^3/\mu$，固定 $m$ 的权和为 $O(m^2)$。若 $\mu=m\le\lambda$，则 $q_{\lambda,\mu}\asymp m^2$，还需在 $\lambda>1$ 时保留 $\sqrt{l(\lambda)}$。此时固定 $m$ 的修正权和为 $O(m^2(1+\log^+(1/m)))$。两项再乘 $1+m^{-4/3}+L(m)$ 后仍然可和。这就证明全量 $O(\tau_Z)$，以及丢去足够大有限片集外的剩余变差任意小于 $\epsilon\tau_Z$。这一尾部结论直接用于 (2)，无需分别将两条全谱的尾质量压到 $\epsilon\delta$。

## 有限剂量的首项

只须对 (4) 用一个固定光滑紧支权 $\chi(x,y)$。按[局部反演 (3)–(5)][inverse]，单根图在 $C^1$ 下与独立线相差 $O(\tau_Z^2)$。竖直线参数用 $y$ 即可。水平线图沿 $x$ 变化时有 $|dy/dx|\le C\tau_Z^2$，故在 (4) 只给同阶总质量，无需给它配一条独立线。

双根 $x_0=1/\alpha_i,\ y_0=1/\beta_j$ 的比值 $c=x_0/y_0$，写 $\tau=\tau_Z$。用同稿的坐标 $D E=-\tau^2$，其中 $x=x_0+(a_i/2)D+O(D^2)$，$y=y_0+(b_j/2+o_R(1))E+O(E^2)$，第二式一次系数可光滑依赖 $D$。在 $|u-c|\le M\tau$ 上写 $D=\tau z,E=-\tau/z$。$|z|$ 在固定正紧区间内，$dy/\tau$ 趋于 $(b_j/2)dz/z^2$。于是 (4) 除以 $\tau$ 的极限局部权及横坐标为
$$
   \chi(x_0,y_0)\,2x_0^2 n_0\,dz/z^2,\qquad
     s=(u-c)/\tau\ \longrightarrow\ l z+n_0/z,\qquad
   l=\beta_j a_i/2,\quad n_0=c\beta_j b_j/2 .
$$
横坐标按 $C^2$ 收敛，权密度按一致收敛。处理两枚折点及换元同[局部反演 (5)][inverse]，在任一有界区间按总变差收敛。因 $2\sqrt{l n_0}=d_{ij}$，与独立版本之差的极限恰为 $\chi(x_0,y_0)\,2x_0^2 F_{d_{ij}}(s)\,ds$。另乘 $(1+c)^{-3}/V_Z$ 得归一权。若 $r_Z>0$，改 $\tau$ 为 $\delta$ 只需作收敛到正常数的线性伸缩。若 $r_Z=0$，直接用全量 $O(\tau_Z)$ 的变差上盖。

每张固定片在全部有限个根比的 $M\delta$ 邻域以外的变差至多
$$
                   C\tau_Z^2+C\tau_Z^2/(M\delta)
                      \qquad(M\text{ 充分大}).
$$
在双根图的竖直支 $|E|\ge |D|$，用 $y$ 作参数，有 $|x-x_0|\le C\tau^2/|y-y_0|$ 和 $|dx/dy|\le C\tau^2/|y-y_0|^2$，故在同一 $u$ 处的密度差至多 $C\tau^2/|u-c|^2$。水平支交换坐标，保留 (4) 的 $|dy/dx|$ 即给相同的密度上盖。两支在 $|D|=|E|$ 的端点均在 $O(\tau)$ 邻域内。详见[固定剂量外区 (6)][affinity]的相同换元。

最后，(6) 使单片的首项可以先和有限片，再按变差尾一致逼近。具体对每张片，在各中心用任意大固定的局部区间，得到该片极限函数绝对积分之和不超过 (6) 除以 $\delta$ 的上极限。故各片的这些和可求和，即使重合根比在各片的正负部分不同。对有限片，先在各不同的中心分别求和后再取绝对值，用上一段去掉 $M\delta$ 邻域外并送 $M\to\infty$，得到 (1) 的有限片版本。两条场的尾都用 (6) 及对独立版的三角不等式，$P_0$ 在求全和后为共同基准。由此得到 (1)。对单一中心同法，将 $P_0$ 单独加回即得 (2)。

[inverse]: inverse.md
[scatter]: ../sector/scatter.md
[growth]: ../rayleigh.md
[polar]: polar.md
[affinity]: affinity.md
[split]: ../sector/split.md
[resonance]: ../sector/resonance.md
[ray]: ../rayleigh.md
[relay]: relay.md
[chart]: chart.md
[variation]: variation.md
