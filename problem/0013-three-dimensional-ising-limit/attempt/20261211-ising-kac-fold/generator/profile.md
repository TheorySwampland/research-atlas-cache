# 伸缩修正在真实正面源中的局部极限

**条件结果。** 沿用[伸缩稿](velocity.md)、05 [矩阵二次权](../../20261211-ising-c4-05/regression/shear.md)、[面积压强](pressure.md)、t13t [逐边稿](../../20261211-conformal-locality/choice/magnetic/planar.md)、[反号压强](../../20261211-conformal-locality/choice/magnetic/pressure.md)、[磁点外估](../../20261211-conformal-locality/local/point.md)以及下文引稿的候选前提。固定任一实际归一切线，$g(d)^2$ 为面上距离 $d$ 的磁二点，滑动幂 $1/2<\alpha\le\beta<3/4$。采用[面积压强 (2)](pressure.md)的 $r_t$，故 $t r_t^2g(r_t)=1$。常数对切线、强度和半径的选择一致。

对非负有界紧支面源 $h$ 记
$$
        m_h(x)=E_h \xi(x),\qquad
        v_{h,A}(x)=E_h V_A(x),\qquad
        v_h=v_{h,I}.
$$
下标 $h$ 为用 $e^{\xi(h)}$ 倾斜。$A$ 为实对称二阶矩阵，$\|A\|\le1$，$V_I=V$。这些记号都指平均后的函数。记 $m(t),v(t)$ 为全平面常强度 $t$ 的数值，按紧支耗尽取得，令 $p(t)=\int_0^t m(a)\,da$。零强度取零。则存在 $\delta,c>0$，使
$$
 \boxed{\begin{aligned}
          &m(t)\asymp g(r_t),\qquad
            \frac{v(t)}{m(t)}
                 =2\left(1-\frac{p(t)}{t m(t)}\right)
                         \in[c,1-c] \qquad(t>0),\\
          &\left|m_h(x)-m(h(x))\right|
             +\left|v_{h,A}(x)-\tfrac12\operatorname{tr}(A)v(h(x))\right|
                 \le C g(r_t)(r_t/L)^\delta ,\\
          &\hspace{30mm} 0\le h\le t,\qquad
                    \|\nabla h\|_\infty\le t/L,\quad L\ge r_t .
 \end{aligned}}                                                     \tag{1}
$$
第二行对整个平面一致，也包括零点。证明的中间结论 (5) 是双法向核对任意强度远场扰动的上盖。$p$ 是常面源的每面积压强。因而 (1) 把任意方向探针下的强正源首项归于一个常场函数，无需先证明它为纯幂。

## 逐圈绝对上盖

记 $K_h(x,y)$ 为[反号压强 (1)](../../20261211-conformal-locality/choice/magnetic/pressure.md)的法向核，$K_0(d)=-(g(d)^2)'/d$，$d=|x-y|$。有
$$
 \begin{aligned}
      v_{h,A}(x)&=\tfrac12\int (y-x)^{\mathsf T}A(y-x)
                                   h(y)K_h(x,y)\,d^2y,\\
      \nabla m_h(x)&=\int(y-x) h(y)K_h(x,y)\,d^2y
                              \qquad (x\notin\operatorname{supp} h).
 \end{aligned}                                                      \tag{2}
$$
第一式由[单环稿 (3)](annulus.md)和 05 的矩阵权扩展在每个多项式系数成立。把指数展开求和，绝对包络只须 $d^2K_0(d)\le Cg(d)^2$ 和余腿的 Wick 界。第二式由逐边稿 (1) 对单腿微分后同样求和，因外源与微分点有正距。单腿均值本身对任意点可由 Wick 展开，包络为 $\int g(|x-y|)^2 h(y)\,d^2y$ 乘指数矩的上盖。各式先取连续紧支窗，继而可用有界的几乎处处逼近。特别地，在积分中可用扇区截断。

若 $0\le k\le h$，则
$$
            0\le K_h(x,y)\le K_k(x,y)\le K_0(d).                     \tag{3}
$$
由[单流删除 (1)](../../20261211-conformal-locality/choice/magnetic/delete.md)，每个求和项中删图的归一配分除以全图的归一配分随各非负镜源坐标非增，因为对数之导数为两磁化之差，由增键 GKS 非正。先在有限图比较，再取原格自由耗尽及固定正高度的格极限，最后高度趋零。

对 $D>0$ 有不依赖其余场的上盖
$$
 \boxed{\quad
    \int_{D\le d<2D} d^2 h(y)K_h(x,y)\,d^2y
       \le C\min\big(g(D),\, D^2 g(D)^2\!
                   \sup_{D\le d<2D}h\big).
 \quad}                                                            \tag{4}
$$
第二项直接用 (3)。为证第一项，把圆环分成固定数目的扇区，每个扇区内有单位向量 $e$ 使 $e\cdot(y-x)\ge D/2$。把 $h$ 截在单个扇区为 $k$。由 (3)，该扇区的积分至多 $8D e\cdot\nabla m_k(x)$。这里正好能用 (2) 的第二式，因截后有了内孔。给定远端正似然，磁点外估给 $|\nabla m_k(x)|\le C g(D)/D$，其常数与扇区内的源强度无关。求和得 (4)。

故若 $0\le h\le t$，则 $|v_{h,A}(x)|\le v_h(x)\le C g(r_t)$，其中 $d\ge R$ 的贡献至多 $C g(R)$，$d\le D$ 的至多 $C tD^2g(D)^2$。分别用 $\alpha>0$ 和 $\beta<1$ 求二幂和。类似地 $0\le m_h(x)\le Cg(r_t)$，因为 $B_{r_t}(x)$ 外由磁点外估，添加内源的增量由 GHS 至多是与零场二点卷积的结果。若另一个非负源与 $h$ 在 $B_R(x)$ 内相同，则两者的 $m$ 之差至多 $C g(R)$，直接用 GHS 以零背景下外源的贡献控制。

## 远源扰动

只要求非负源 $h,k$ 在 $B_R(x)$ 内相同。对 $d=|x-y|\le R/4$，
$$
 \boxed{\qquad
       |K_h(x,y)-K_k(x,y)|
           \le C K_0(d)\frac{g(R)}{g(d)} .
 \qquad}                                                           \tag{5}
$$
证明另用 t13s [任意共同实场的交叉比 (3)](../../20261211-tangent-uniqueness/box/posterior.md)和 10 [反号分量半径尾 (4)](../../20261211-ising-c4-10-replica-coupling/plane/arm.md)。先取固定的两枚正高度，均小于 $d/16$，在原格用反号二点归一单流删除的权。令 $S$ 为容纳删除分量及其镜像的以 $x$ 为心的半径，与 $C d$ 取大。若 $S\le c R$，取能覆盖删除点及其邻站的 $O(S)$ 格盒为内组，距 $x$ 至少 $R$ 的站为外组。改动外场后内组的边际密度比在
$$
                  \exp\big[\,-C g_R/g_S,\, C g_R/g_S\,\big]
$$
内。这里 $g_R,g_S$ 为原格对应尺度的量。确实交叉比控制任意给定外记录后的内表相对边际的密度，变化外场只是更换外记录上的混合，内外之间的共同场任意。

对一份固定删除，记 $D$ 为删图，$G$ 为全图。所用比值 $M_D(h)/M_G(h)$ 可以写成**全图**在 $h$ 下对
$$
          \exp\left(-\sum_{e\ {\rm incident\ to\ the\ deletion}}
                                      J_e\sigma_{e^-}\sigma_{e^+}\right)
$$
的期望除以全图零场对同一因子的期望。删除点补为孤点，全部源都在镜面上，因此没有源项被删。该因子非负、局部，故比值的相对变化受上段密度比控制。两比值本身都不大于一，所以绝对变化至多 $C g_R/g_S$。若 $S>cR$ 直接用一。

在 $S\asymp 2^j d$ 上，10 的尾估给归一权至多 $C 2^{-2\alpha j}$，且在所需的有限个二幂档 $g_R/g_S\le C(g_R/g_d) 2^{\beta j}$，因此取极限后和至多 $C g(R)/g(d)$。末档 $S>cR$ 的概率至多 $C(d/R)^{2\alpha}$，也够用。这里可先固定 $d,R$ 及两正高度，只取有限多个半径的格极限上盖再求和，最终常数与高度无关。用 $2\alpha>\beta$，恢复反号二点并除以两高度乘积，送高度为零，得 (5)。边缘格站的取整可把 $R$ 缩为 $R/2$。所有截断的格极限按反号压强稿的 (1) 传递。

## 冻结源

若 $h,k$ 在 $B_R(x)$ 内相同且其中都不超过 $t$，则对 $0<D\le R/4$，
$$
        |v_{h,A}(x)-v_{k,A}(x)|
                \le C\big[g(D)+t D^2g(D)g(R)\big].                  \tag{6}
$$
在 $D$ 外用 (4)，内用 (5) 与 $(y-x)^{\mathsf T}A(y-x)$ 的平方距离上盖。若 $R\gg r_t$，选 $D=r_t(R/r_t)^{\alpha/4}$，则 (6) 除以 $g(r_t)$ 后至多 $C (r_t/R)^{\alpha^2/4}$。对固定 $t$，$R\to\infty$，故可按局部一致截断定义任意有界非负全平面源的 $v_{h,A}(x)$，$m_h(x)$ 亦然，且满足相同估计。常源 $t$ 由平移和旋转不变性给 $m(t)$ 与 $\operatorname{tr}(A)v(t)/2$。

若在整个平面 $0\le h,k\le t$ 且 $(1-\epsilon)k\le h\le(1+\epsilon)k$，$0<\epsilon<1/2$，则
$$
        |v_{h,A}(x)-v_{k,A}(x)|
                    \le C\epsilon^{\alpha/4} g(r_t).                \tag{7}
$$
由 (3) 夹住 $K_h$。$u\mapsto K_{\sqrt u k}(x,y)$ 非增、凸且值在 $[0,K_0(d)]$，用反号压强稿的完全单调性。故 $u\in[1/4,9/4]$ 时斜率绝对值至多 $4K_0(d)$。从而 $|h(y)K_h-k(y)K_k|\le C\epsilon t K_0(d)$。在 $D=r_t\epsilon^{-1/4}$ 外用 (4)，内用此式，代入即得。磁化的相应差由 GHS 至多 $C\epsilon g(r_t)$，因沿 $k$ 的磁化非负、凹且在零点为零。对无穷支撑先共同截断。

现在取 (1) 的 $h$，令 $\ell=r_t/L$ 充分小及 $R=\sqrt{r_t L}$，先把 $B_R(x)$ 外全部换为常数 $h(x)$，费用由 (6) 和磁点外估给出。若 $h(x)\ge t\ell^{1/4}$，改后的源与常数 $h(x)$ 的相对误差至多 $\ell^{1/4}$，用 (7)。若 $h(x)<t\ell^{1/4}$，改后的两源都不超过 $2t\ell^{1/4}$，用上盖 $Cg(r_{2t\ell^{1/4}})\le Cg(r_t)\ell^{(q_--1)/4}$，其中 $q_-=2/(2-\alpha)$。因此第二行成立，例如可取
$$
             \delta=\min\{\alpha^2/8,\ \alpha/16,\ (q_--1)/4\}.
$$
$\ell$ 不小时只用全局上盖即可。

## 常面源的识别

$m(t)$ 非减、凹，由 $Cg(r_t)$ 上盖在零点连续。下盖用 $B_{r_t}(0)$ 上常数 $t$ 的源即可。单腿分子只取一次项得 $c t r_t^2 g(r_t)^2=cg(r_t)$，其余项均非负。分母由 Wick 和 $t r_t^2g(r_t)=1$ 一致有界。这也给 $p(t)\asymp t m(t)$。对单位方片 $Q$ 有
$$
 \boxed{\qquad
 \left|\frac{1}{L^2}\log E e^{t\xi({\bf1}_{LQ})}-p(t)\right|
                  \le C t g(L) .
 \qquad}                                                           \tag{8}
$$
把对数配分沿强度从零积分到 $t$。内点到边界距离 $R$ 时，有限源和无限源磁化之差至多 $Cg(R)$，而 $L^{-2}\int_{LQ}g(R)\le C g(L)$，只需 $\beta<1$。这证明 $p$ 为常面源每面积压强。

对固定非负光滑紧支 $f$ 用 $h(x)=f(x/L)$，有
$$
       \int h(x)v_h(x)\,d^2x
              =\int \big[2h(x)+x\cdot\nabla h(x)\big]m_h(x)\,d^2x .
$$
这是[伸缩导子](velocity.md)在正指数上的恒等式。除以 $L^2$ 后用已证的局部逼近，必要时将强度上盖常数放大到同时控制 $\|\nabla f\|_\infty$。送 $L\to\infty$，得
$$
             \int f v(f)=\int (2f+x\cdot\nabla f)m(f)
                                     =2\int\big[f m(f)-p(f)\big].
$$
$C^1$ 的原函数 $p$ 足以分部积分。以光滑窗在单位方片内逼近常数 $t$，边带面积趋零，用 (7) 或全局上盖，即得 (1) 的等式。

最后令 $\gamma_\pm=q_\pm-1$，其中 $q_+=2/(2-\beta)$。对 $0<u<1$，
$$
   u\le m(ut)/m(t)\le1,\qquad
       c u^{\gamma_+}\le m(ut)/m(t)\le C u^{\gamma_-}.
$$
第一组由凹性，第二组由两面幂和已证的 $m(t)\asymp g(r_t)$。因 $0<\gamma_-\le\gamma_+<1$，在固定的一个小正区间内第二组把第一组的两端各向内推一个正常数。关于 $u$ 在单位区间积分，得 $p(t)/(t m(t))$ 一致严格介于 $1/2$ 和一。证完 (1)。

## 归一极限中的独立探针

若沿[面积压强 (4)](pressure.md)的子列 $t_j\to\infty$，$a_X(t_j u)/a_X(t_j)\to\varphi(u)$，则对任意非负紧支光滑窗 $f$ 和任意实 Schwartz 窗 $F$，
$$
 \boxed{\quad
    \lim_j\frac{t_j}{a_X(t_j)} E_{t_j f} V_A(F)
       =\operatorname{tr}(A)\int F(x)
            \left[\varphi'(f(x))-\frac{\varphi(f(x))}{f(x)}\right]d^2x .
 \quad}                                                            \tag{9}
$$
方括号在零点取零。事实上 (8) 取 $L=1$，故 $p(t_j u)/a_X(t_j)$ 在有界区间局部一致收敛到同一个 $\varphi$。由[沿源稿 (3)](virial.md)前的可微性论证和凸斜率夹逼，$t_j m(t_j u)/a_X(t_j)\to\varphi'(u)$。用 (1) 代入，误差除以 $g(r_{t_j})$ 为 $o(1)$，再由全局上盖控制无穷尾即可。$X$ 也可随 $j$ 变化。结合[沿源稿 (1)](virial.md)，对 $W_*(F)$ 的相应右端成为 $\int F(\varphi'(f)-2\varphi(f)/f)$。该括号对每个正值都严格负，直接用 (1) 的统一间隔和 $\varphi'(u)\ge\varphi(u)/u>0$。

此式将 $V_A$ 的测试与外源的形状分开。它只给正源倾斜的一阶均值，不能在 $h=0$ 处对强度极限微分来推回 $V$ 的方差。
