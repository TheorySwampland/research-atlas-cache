# 两磁窄条迫使高斯窗的换面角差大于一次

采用[逐面装配 (1)–(3)](slab.md)、[两磁点的正高度核 (4)](magnetic.md)、主端[不变平均 (3)](../../shell/ground/orientation.md)及其候选输入。另用 t16w [窄条测试 (1)–(3)](../../../20261211-conformal-locality/shellflux/strip.md)、05 [质量截断 (3)、(6)](../../../20261211-ising-c4-05/globe/frequency.md)及下文的单条选择、原格回归。取 $1/2<\alpha\le\beta<3/4$ 为严格滑动幂。这里形如 $O(R^{-L})$ 对任意 $L$ 的估计均允许常数依赖 $L$。

## 结论

假设 Comparator C 失败。用主端所取的 02 伸缩不变回归测度 $\pi$，支在非固定集，规范 $\int b_X\,d\pi=1$。在同一个欧氏样本上读出不同方向的 $Q$。固定正交单位向量 $n,e$ 和三维单位高斯 $\gamma$。置
$$
      d(h)^2=\int\|Q_{X,n\cos h+e\sin h}(\gamma)
                        -Q_{X,n}(\gamma)\|_2^2\,d\pi(X).
$$
则每个 $\nu>2\beta-1/2$ 都有
$$
 \boxed{\qquad
       \lim_{h\to0}\frac{d(h)}{|h|^\nu}=\infty .
       \qquad}                                                       \tag{1}
$$
特别是这个高斯窗在回归平均的二次空间中没有一阶换面导数。反过来，只须有某个 $\nu>2\beta-1/2$ 及一列趋零角差满足 $d(h_j)=O(|h_j|^\nu)$ 即可推出 C。**此种角差上盖仍然缺少。** (1) 不用预设白噪或一阶导数存在。

## 回归平均中确有内段缺陷

先说明上游 t16w [选择 (1)](../../../20261211-conformal-locality/light/selection.md)可在这里按几乎处处使用。若 $\pi$ 几乎处处开线段的密度 $\Lambda_{X,a}$ 为零，按该稿第一步及其[对数条带 (1)–(3)](../../../20261211-conformal-locality/light/strip.md)，对这样的每个 $X$ 有三件事。

* 轨道任一端的每枚聚点都有纯幂二点。
* 若 $X$ 本身有纯幂二点，它就是固定点。
* 若两端分别趋于固定点 $p_-,p_+$，则 $d_{\rm mag}(p_-)>d_{\rm mag}(p_+)$。确实等号情形使 $X$ 的二点已是纯幂，而 $X$ 非固定。此处 $d_{\rm mag}(Y)=-\log K_Y(2)/(2\log2)$ 用于固定点。

前两点排除这样的 $X$ 是 $T=\sigma_1$ 的回归点。因此若 02 [测度选取 (1)](../../../20261211-ising-c4-02-entropy/infinite/weight.md)采用有限不变测度，已由回归定理矛盾。另一种选择是 02 [回归稿 (3)–(5)](../../../20261211-ising-c4-02-entropy/balance/return.md)的 $\pi=c\int_0^1(\sigma_t)_*\eta\,dt$，$\eta$ 为 $T$ 不变 Radon 测度，$D$ 为有限正测度的访问集。对 $\eta$ 几乎处处的 $Y$，上述三条可用于某个 $\sigma_tY$。回归性和趋向固定点时的两端极限不受这一步平移影响。

由此 $D$ 中几乎处处向两端均只有有限次访问。为核对这一处，在 $D$ 上的首次返回是 $D\setminus A_+$ 到 $D\setminus A_-$ 的保测双射。向正端无穷次返回的部分映入自身，由有限测度在忽略零集后为该部分的保测自同构。若这部分有正测度，回归定理对可数拓扑基给出 $T$ 的回归点，矛盾。负端同理。故首次到末次访问给 $A_-$ 到 $A_+$ 的保测双射，两者测度为正。由回归稿，首访前、末访后的极限为固定点，且两端同分布。这和第三条严格下降矛盾。这里未把内段密度对 $X$ 的连续性作为输入。

所以在正测度的切线上有非零内段。以下用可数个分离矩形和稠密窗检出它们。相关配对由逐面装配和面磁迹的二次极限可测，如主端不变平均一节。内段是否为零也可等价地按下一节的可数极限判定。

## 一枚沿时间收缩的体窗

写坐标 $(t,x_1,x_2)$，$n$ 为时间轴，$e_1,e_2$ 为面内基。取 t16w 窄条稿的三枚小矩形 $I,U,J$，按第一坐标严格依次分开。取光滑紧支的 $a$ 于 $I\times J$、$\chi$ 于 $U$ 和一维窗 $b$，设
$$
 \begin{aligned}
     g_R(x)&=\chi(x)e^{iR x_2},\\
     P_R&=(\xi_0\otimes\xi_0)
          \big(a(y,z)e^{-iR y_2}b(R(z_2-y_2))\big),\\
     f_R(t,x)&=R\psi(Rt)g_R(x),\qquad
          0\le\psi\in C_c^\infty((1,2)),\quad \int\psi=1 .
 \end{aligned}
$$
取双线性配对。窄条稿给
$$
     \|P_R\|_2\le C R^{2\beta-5/2},\qquad
           2R E_X[w_{I\cup J}(g_R)P_R]\longrightarrow L_X,           \tag{2}
$$
$L_X$ 是该稿 (2) 的内段测试值。按上节及该稿检出性，能固定这组窗使 $L_X\ne0$ 在正测度集成立。测试的连续性只需在每枚切线上单独使用。缩到某个有限正测度集 $E$ 可令 $|L_X|\ge c_0>0$。下列估计中对 $X$ 的上盖可按所引的统一输入取，亦可在固定的有限阶估计下再缩小 $E$。

在原方向上有
$$
 \boxed{\qquad
     R^2 E_X[Q_{X,n}(f_R)P_R]
       \longrightarrow -\tfrac12 L_X\int\psi(s)e^{-s}\,ds .
 \qquad}                                                           \tag{3}
$$
事实上设 $D$ 为能量，$\ell=M^{-2}\Theta$，$W=\chi_0(M)\ell$ 用 05 质量截断稿中 $\chi_0(0)=1$ 的固定迅降乘子。由装配和同侧半空间公式，配对是 $E_X[(e^{-sD/R}\ell(g_R))P_R]$ 按 $\psi(s)$ 的平均。质量稿 (6) 用于正虚时间 $s/R$ 后，可替 $\ell$ 为 $W$，误差为 $O_N(R^{-N})\|P_R\|_2$。这只在固定两片之外作，解析余项可按 $x_2$ 任意分部。而该稿 (3) 给
$$
            E_X[(DW(g_R))P_R]=-E_X[w_{I\cup J}(g_R)P_R].
$$
对 $1\le s\le2$，
$$
    \|(R e^{-sD/R}-e^{-s}D) W(g_R)\|_2
      \le C\|(D-R)W(g_R)\|_2\le C R^{-1/2}.
$$
第一步是实乘子的均值定理。第二步按质量稿频率估计，$D=\sqrt{m^2+|k|^2}$，$|D-R|\le m+|k-Re_2|$，近 $Re_2$ 时平方谱有 $1/(2D)\lesssim R^{-1}$。远端由 $\widehat\chi$ 迅降支付，$k$ 的零点只多可积对数。故在 (3) 中总误差至多 $C R^{2\beta-2}=o(1)$，由 (2) 得证。

## 改变法线后横向高频消失

固定 $0<\delta<1$，取 $h=R^{-1+\delta}$。令 $e_\varphi=e_1\cos\varphi+e_2\sin\varphi$，$n_{h,\varphi}=n\cos h+e_\varphi\sin h$。有固定小弧 $|\varphi|<\varphi_0$ 使得
$$
      E_X[Q_{X,n_{h,\varphi}}(f_R)P_R]=O_N(R^{-N})
                    \qquad\text{任意 }N .                          \tag{4}
$$
确实 $t\in[1/R,2/R]$，而 $hR\to\infty$。由三矩形在 $e_\varphi$ 上的严格分离，两枚磁点相对于穿过装配点的斜面，一在过去、一在未来，高度的绝对值均介于 $c h$ 与 $C h$ 之间。因此用[两磁点稿 (4)](magnetic.md#由另一张面消去内段的对数项)的光滑核。磁点在原零面锐取，可先作正距窄平均，再用面迹二次连续和分离区域乘积上盖收回。

取 $v_\varphi=-e_1\sin\varphi+e_2\cos\varphi$。沿 $x$ 的 $v_\varphi$ 方向微分不动法向高度。对核作 $j$ 次这样的微分有
$$
                           C_j h^{-j-C_*}                           \tag{5}
$$
上盖，$C_*$ 与 $j$ 无关。具体地，在斜面坐标内两份磁预测的水平 $j$ 阶导数分别有 $C_j h^{-\beta-j}$ 上确界，取 t16w [点插入的磁版本](../../../20261211-conformal-locality/local/point.md#外侧条件代表)于半径 $ch/4$ 的球。先取到中间面再用半群，一阶能量图的二次界只多 $h^{-1}$。两份预测乘积在小正阶图的上盖由[单面稿 (6)](current.md)得 $C_j h^{-2\beta-j-1}$，包括任意总阶 $j$ 的水平导数。于是与 $\ell$ 配对时，先按横窗作用所得分布的固定有限阶上盖如上。共同平移把装配点的水平微分送到两枚磁点。再多移固定数目的微分即可由局部 Fourier 反演得到点值，只多固定幂损失。这给 (5)。在 $x$ 的 $v_\varphi$ 方向分部 $j$ 次，因 $v_\varphi\cdot e_2\ge1/2$，得到 $C_j h^{-C_*}(Rh)^{-j}$，其余测试的绝对积分一致有界。取足够大 $j$ 得 (4)。

## 取一段转轴抵消角向集中

记 $\Delta_{h,\varphi}=Q_{n_{h,\varphi}}-Q_n$，按 $\pi$ 的二次直积分取范数。则
$$
 \boxed{\qquad
        \int_0^{2\pi}\|\Delta_{h,\varphi}(f_R)\|^2 d\varphi
                       \le C d(h)^2+O_N(R^{-N}) .
 \qquad}                                                           \tag{6}
$$
为证明此式，按主端不变平均 (3) 及其换元，$\Delta_{h,0}$ 的平移谱测度由 $C|p|^{-1}d^3p$ 控制，且对集合伸缩有次数二。前者由两份装配各自的谱和二次不等式，后者使用两方向在同一条切线换单位时都乘相同因子。故可写作
$$
       |p|^{-1}m_h(p/|p|)\,d^3p,\qquad
           0\le m_h\le C,\qquad
           \int_{S^2}m_h\,d\omega=C_\gamma d(h)^2 .
$$
最后一个等式直接对径向高斯积分。其它 $\varphi$ 的谱只转动此密度。写 $p=(\tau,k)$，固定 $\kappa=|k|$，先限于 $R/2\le\kappa\le2R$。此时
$$
       |\widehat f_R(\tau,k)|^2
          =|\widehat\psi(\tau/R)|^2|\widehat\chi(k-Re_2)|^2 .
$$
在 $\tau,\varphi$ 积分中令 $u=\tau/\kappa$。则 $d\tau/|p|=du/\sqrt{1+u^2}$，球面积元是 $(1+u^2)^{-3/2}du\,d\varphi$。$\widehat\psi(\kappa u/R)$ 的迅降支付两者之比，所得上盖为 $C d(h)^2$ 乘 $|\widehat\chi(k-Re_2)|^2$。对 $k$ 积分即可。$\kappa$ 不在此段则用 $m_h\le C$，$\tau$ 积分至多 $C(1+\log^+(R/\kappa))$，余下由 $\widehat\chi$ 的迅降给任意逆幂。这证明 (6)。

由 (3)、(4) 及 Fatou，沿任意 $R\to\infty$，
$$
 \begin{aligned}
  0<c&\le\liminf_{R\to\infty}\int_E\int_{-\varphi_0}^{\varphi_0}
          R^4|E_X[(\Delta_{h,\varphi}(f_R))P_R]|^2\,d\varphi\,d\pi(X)\\
     &\le C\liminf_{R\to\infty} R^{4\beta-1} d(R^{-1+\delta})^2 .
 \end{aligned}
$$
第二步用 Cauchy、(2) 及 (6)。测试窄条可以取任意实 $R$。若原窄条的极限只按整数给出，同一变量替换 $s=R(z_2-y_2)$ 和平方范数估计原样用于实 $R$。故 $d(h)\gtrsim_\delta |h|^{(2\beta-1/2)/(1-\delta)}$。按任意给定的 $\nu>2\beta-1/2$ 取 $\delta$ 足够小即得 (1)。这一证明所用的角差只针对径向高斯和一对法线。
