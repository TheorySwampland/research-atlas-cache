# 原紧支响应的一锥态误差有距离负幂

取[可和推进稿 (1)–(10)](summable.md)及[远角锥真空稿 (1)–(7)](vacuum.md)的相同前提。仍是原来的固定紧支光滑源 $f$，不用给 $Z_R$ 加快度磨光。这里以条带上的 Cauchy 公式代替可和推进稿的大余量角平均。记 $C$ 为楔收缩，$\omega_R$ 为真实两侧共有真空波的态，$R$ 为调制。以下 $c>0$ 可以缩小固定次数，均不依赖 $L,R$。

## 定量结论

对 $L\ge2$、$R\ge2$ 有
$$
 \boxed{\begin{aligned}
   \sup_{C\in\mathcal W_+(L),\,\|C\|\le1,\ |s|\le1}
         |\omega_R(\alpha_s C-C)| &\le C_f L^{-c},\\
   \sup_{C\in\mathcal G_K(L),\,\|C\|\le1}
         |\omega_R(C)-\|Z_R\|^2\omega_0(C)|&\le C_{K,f}L^{-c}.
 \end{aligned}}                                                       \tag{1}
$$
负侧同样成立。$K\ge1$ 固定，两项的 $c$ 可取不同。第二行允许同一锥内任意多个尺度的联合操作。对主波 $z_R(f)$ 同一方向的态距离，上盖为 $C_{K,f}(L^{-c}+R^{-\nu})$，因只在最后恢复主波。这里不经过群参数实解析延拓来主张任意旋向上同一个幂。

## 精确的下边与上边唯一的虚部

$L\le R$ 已由[可和推进稿 (6) 后](summable.md#余量不超过调制时)给出第一行的负幂。设 $L\ge R$，充分大。记 $D_L$ 仍为自伴楔收缩的宽 $L^{-1}$ 物理平移卷积，开楔余量至少 $L/2$。设
$$
   S=\tfrac12\log L,\qquad
   F(w)=\langle Z_R,\mathcal B_R^+ U_w D_L\Omega\rangle ,
           \qquad |\operatorname{Re}w|\le S,\quad
                             0\le\operatorname{Im}w\le\pi .
$$
按[整楔稿的条带两边](wedge.md#条带的两边)，$F$ 在矩形内全纯、连续至边，且有某个固定 $Q<\infty$ 使
$$
                     |F(w)|\le C_f L^Q.                              \tag{2}
$$
确实 $U_w D_L\Omega$ 的 $E^m$ 图在两边为 $O(L^m e^{m|\operatorname{Re}w|})$，在条带内用高斯三线给同一量级。可和推进稿 (9) 的 $R^q$ 在本段以 $L^q$ 估计。对 $\mathcal B_R^+-\mathcal B_R^-$ 也可用 (2)。

在整个实段 $|t|\le S$ 有
$$
 \begin{aligned}
        F(t)&=\omega_R(\alpha_t D_L)\in\mathbb R,\\
        F(t+i\pi)&=\omega_R(\alpha_t D_L^\sharp)+J(t),\\
        J(z)&=\langle Z_R,(\mathcal B_R^+-\mathcal B_R^-)
                                           U_{z+i\pi}D_L\Omega\rangle .
 \end{aligned}                                                        \tag{3}
$$
这是可和推进稿 (10) 前的精确有侧交换，余量在两边都至少 $\sqrt L/2$，足以容纳源平移。顶边第一项也为实数。关键是只需控制跳跃，故 $J$ 可向下移到 $\operatorname{Im} z=-\pi/2$，其余实边主项不用移动。

具体地，对 $|t|\le S$，
$$
                   |J(t-i\pi/2)|\le C_f L^{-c_0},\qquad c_0>0 .
                                                                    \tag{4}
$$
由可和推进稿 (8) 的中线计算，不作快度积分即有
$\|A^l U_{t+i\pi/2} D_L\Omega\|\le C_l L^{-l}e^{l|t|}\le C_l L^{-l/2}$，$l\ge0$。按 $A\le L^{-1/4}$ 和相反能带分开，在前者用[软槽 (9)](summable.md)的 $d^{\gamma_0}$，后者用任意高阶的中线界及固定阶型上盖即可。整个下移矩形中仍有 (2) 的粗界。

## 圆环与两条短竖边

按底边的实性将 $F$ 共轭反射到 $-\pi\le\operatorname{Im} w\le0$，继而在 $e^{-S}<|\zeta|<e^S$ 割去负实轴，取 $F(\log\zeta)$，辐角在 $(-\pi,\pi)$。对实 $|s|\le S/2$ 在 $\zeta=e^s$ 使用 Cauchy 公式。令 $V(s)$ 是外、内圆两项，方向外正内负，则
$$
     F(s)=V(s)+\frac1{2\pi i}\int_{-S}^{S}
                  \frac{e^t}{e^t+e^s}\big(\overline{J(t)}-J(t)\big)\,dt .
                                                                    \tag{5}
$$
确实上唇由外向内，下唇由内向外，故符号如上。主项在两唇相同，逐点消去。极限可从矩形内缩后取，所有边值连续且一致有界。

将 $J(t)$ 的积分下移 $\pi/2$，将 $\overline{J(t)}$ 按 $\overline{J(\bar z)}$ 上移 $\pi/2$。核 $e^z/(e^z+e^s)$ 在这两次移动经过的带内模至多一且全纯。两条新水平段的总贡献由 (4) 上盖于 $C_f S L^{-c_0}$。余下只有四条位于 $\operatorname{Re}z=\pm S$ 的竖直段。它们可以和 $V(s)$ 一起保留，**不要求**在这些竖边已得到小量。

对任意固定整数 $m_1\ge1$，外圆的 Cauchy 核和 $\operatorname{Re}z=S$ 上的核分别按 $e^s/\zeta$ 及 $e^{s-z}$ 展开至 $m_1$ 阶。内圆及左边按 $\zeta/e^s$ 及 $e^{z-s}$ 展开。每次公比的模至多 $e^{-S/2}$。用 (2) 及圆周上的 $d\zeta/\zeta$ 参数，得到某个 Laurent 多项式
$$
 \begin{split}
   P(s)=\sum_{l=-m_1}^{m_1} a_l e^{ls},\qquad
   \sup_{|s|\le S/2}|F(s)-P(s)|
       \le C_f\left(S L^{-c_0}
                      + L^Q e^{-(m_1+1)S/2}\right).
 \end{split}                                                         \tag{6}
$$
所有系数允许依赖 $C,L,R$。固定 $m_1>4Q+4$，则右侧为 $O_f(L^{-c_1})$，某 $c_1>0$。利用整个实段上 $|F(s)|\le\|Z_R\|^2$，$P$ 在此亦有绝对常数上盖。先在 $[-1,1]$ 选 $2m_1+1$ 个互异点，有限 Vandermonde 矩阵给所有系数的常数上盖。再在 $s=S/2-i$，$i=0,\ldots,m_1-1$，减去常数及负次项，所得正次部分有一致上盖。对互异底数 $e^{-l}$ 的同一固定矩阵求逆，得 $|a_l|e^{lS/2}\le C$，$l\ge1$。另一端同理。于是
$$
               \sup_{|s|\le1}|F(s)-F(0)|
                            \le C_f(L^{-c_1}+e^{-S/2}).
$$
由 $Z_R$ 的一阶能量图，在该快度范围撤去平移卷积只付 $O_f(L^{-1})$。一般收缩分为实虚部，负楔反转条带。得 (1) 第一行。

## 单锥真空

按[增长窗口 (1)](interval.md)的几何求和，对 $2\le M\le L$，可将 (1) 第一行的快度区间改为 $|s|\le\log(L/M)$，上盖按 $M^{-c}$ 计，仍是逐 $R$ 的上盖。故[远角锥真空 (6)、(7)](vacuum.md)用 $M=L^{1/20}$ 时，沿 $v$ 平移 $3L$ 的误差为 $O_{K,f}(L^{-c_2})$，$c_2=\min(c/20,1/30)>0$。其后固定推进与二幂求和保留这个幂，得 (1) 第二行。

## 固定旋向与开度

对任意固定 $|e|=1$、$0<\epsilon<1$，设 $\mathcal G_{e,\epsilon}(L)$ 为
$e\cdot\mathbf x>|t|+\epsilon|\mathbf x|+L$ 内局域代数的生成。对主波有
$$
   \boxed{\quad
    \sup_{\substack{\|C\|\le1\\ C\in\mathcal G_{e,\epsilon}(L)}}
    |\langle z_R(f),(C-\omega_0(C)\mathbf1)z_R(g)\rangle|
                          \le C_{e,\epsilon,f,g}(L^{-c}+R^{-\nu}).
        \quad}                                                       \tag{7}
$$
这里 $f,g$ 固定紧支光滑。取 t16w [全角稿 (3)](../../../20261211-conformal-locality/light/angle.md#远角壳拼接)中静止自旋截断的 $z_R^0(n_\theta,f)$，测试 $f$ 本身在共同标架不动。它是二次三角多项式。以同一角参数在两槽上同时替换，所得配对为至多四次的三角多项式。在 $e$ 附近取九个互异方向，使每个转回原轴后的测试区域都落在某个固定 $\Gamma_K(c_\epsilon L)$ 中；方向只需满足与 $e$ 的距离小于 $\epsilon/2$。在这九个角上用 (1)，源换为相应的固定旋转，对不同源用极化。真实波到静止截断波的误差为 $O(R^{-\nu})$。九点插值给原角，最后撤静止截断，得 (7)。这一步不使用整个 Lorentz 群的解析延拓。

对原轴的 (1) 第二行还允许 $1\le K\le L^{1/24}$，常数可不再依赖 $K$。事实上[远角锥真空稿 (3)](vacuum.md#将一个无界锥压向过去光射线)后除以 $r$ 的坐标误差为 $O(K/B)$，在此范围仍为 $o(L^{-13/15})$。后续比较不再依赖 $K$，每次余量加倍后保留原 $K$ 即可。此处没有在 (7) 同时让九个插值角相互靠近。
