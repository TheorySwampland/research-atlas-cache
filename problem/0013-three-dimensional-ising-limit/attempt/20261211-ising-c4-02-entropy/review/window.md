# 收缩角窗的局部极限

ising-c4-02，Lacia。候选推导。取 [平方根尺度](chirp.md)、[有号角尾](../tail.md)、[全轨道自旋](../balance/spin.md) 列出的上游条件，尤其 $m$ 是 [全轨道反证](../balance/spin.md) 的 $\sigma$ 有限伸缩不变测度。这里不对单条未平均的切线声称统一的局部密度。所有高自旋读数用 $m$ 的内部直积分。

## 结论

置
$$
       L=-\frac{2MS}{1+M^2},\qquad N_1=\nu(1)Z,\qquad
       E_1(w)=\|(1+M^2)^{1/2} w\|^2 .
$$
自旋 $S$ 的符号同 [总动量平移](../spin.md)。取任意区间 $I\subset\mathbb R$ 有界、$x\ne0$，允许中心 $x_R\to x$，取正宽 $\Delta_R$ 满足
$$
             \frac{\Delta_R}{R}\to0,\qquad
         \frac{R^{1/3}\log^{2/3}(2+R)}{\Delta_R}\to0 .
$$
则
$$
 \boxed{\quad
      \lim_{R\to\infty}\frac{R^2}{\Delta_R}\,
       E_1\!\left(\mathbf1_{\{L\in R x_R+\Delta_R I\}}N_1\right)
                      =\frac{B\,|I|}{\pi x^2} .
 \quad}                                                              \tag{1}
$$
同样可把 $N_1$ 换为 $Y_1^\natural=\mathscr R(1)N_1$。例如固定任何 $1/3<\alpha<1$，可取 $\Delta_R=R^\alpha$。因此按该页候选归约，若 C 失败，则在两个符号的**每一列**这样的缩窄窗中均有正的密度首项。只须对其中一列、一种符号、一段非退化区间证明左侧下极限为零，即排除这一反证输入。尚未取得此消失界。

思路是配对两个动量 $v-h/2$ 和 $v+h/2$。在共同旋转坐标里二次相位严格抵消，第一项相位误差是三次。低阶振幅的误差只需付一个局部谱质量的平方根。

## 真实的平滑增量

记 $Y_v=Y_v^\natural$，
$$
    L_v=-\frac{2MS}{v^2+M^2},\quad r_v=\frac{v^2}{v^2+M^2},\qquad
    A_v=(v^{-1}M Y_v,Y_v),\quad U_v=(v^{-1}M N_v,N_v).
$$
换轴酉 $\mathscr R(v)$ 在两分量同时作用，故 $U_v=\mathscr R(v) A_v$。$U_0=0$。取 $f\in C_c^\infty(\mathbb R^\times)$，写 $f(x)=\int\eta(s)e^{isx}ds$，$\int\eta=0$。令
$$
                         \Xi_v=\int\eta(s)U_{v+s}\,ds .
$$
由 [全轨道内积 (6)](../balance/spin.md#正负参数上的精确内积)，对任意实 $v,h$，
$$
       \langle\Xi_{v-h/2},\Xi_{v+h/2}\rangle
          =\int e^{ihx}d\nu_f(x),\qquad
                  d\nu_f(x)=\frac B\pi |f(x)|^2\frac{dx}{x^2}.      \tag{2}
$$
确实只有 $-B|h+s-t|$ 一项保留，代入 $1-\cos$ 的积分公式即可。使用两分量同时随参数变化，避免把 $v^{-1}M$ 的分母提前冻结。

在整个下文 $v$ 正且充分大，$\ell=\log(2+v)$。有
$$
       \left\|\Xi_v-\mathscr R(v)f(L_v) A_v\right\|
                                       \le C_f\frac{\ell}{v}.       \tag{3}
$$
这一误差阶比直接逐个积分差商所给的 $v^{-1/2}$ 小。先说明用到的图界。由 [全纯界 (4)、固定窗导数 (5)](chirp.md)，对 $k=0,1,2$，实 $3/4\le p\le5/4$，
$$
      \|\partial_p^k A_{vp}\|\le C_k\sqrt v,\qquad
      \|P_v\partial_p^k A_{vp}\|\le C_{P,k}\ell^k ,
                                                                    \tag{4}
$$
其中 $P_v$ 是 $L_v$ 的任一固定离零有界闭集的谱投影。两分量中的 $M/(vp)$ 只需对 $1/p$ 再用乘法法则。两项估计都适用于 $\sigma$ 有限测度，未给不可积的纯剪切波单独取二次范数。

在 $\mathscr R(v)\Xi_v$ 的积分中取 $|s|\le v/4$，余尾由 $\|U_t\|^2=2B|t|$ 快降。相位恰为 $e^{i L_v s_v(s,r_v)}$，其中 $s_v$ 定义在 [平方根尺度](chirp.md)。将 $A_{v+s}$ 换为 $A_v+(s/v)\partial_p A_{vp}|_{p=1}$ 的代价为 $O(v^{-3/2})$，由 (4) 第一式。对 $j=0,1$，在整个联合谱上有
$$
 \int_{|s|\le v/4}s^j\eta(s)e^{iL_v s_v(s,r_v)}ds
   =i^{-j} f^{(j)}(L_v)
      +\frac{i r_v}{v}\,i^{-j} L_v f^{(j+2)}(L_v)+O_f(v^{-2}).      \tag{5}
$$
说明误差按算子范数一致。作换元 $y=s_v(s,w)$，$0\le w\le1$。在 $|s|\le v/4$，伸缩后逆函数有统一的固定阶导数界，且
$$
   s=y+w y^2/v+O(|y|^3/v^2),\qquad
   ds/dy=1+2w y/v+O(y^2/v^2).
$$
设 $\psi(s)=s^j\eta(s)$，新密度与 $\psi(y)+(w/v)(y^2\psi(y))'$ 的 $L^1$ 差为 $O(v^{-2})$，由 $y$ 与 $s$ 同号可比和迅降得出，截断端亦然。取 Fourier 变换即 (5)。因此首个修正项及一次振幅的主项只在固定离零窗上作用，由 (4) 第二式控制，余项用第一式。这给 (3)。

## 对称相位与局部误差

设
$$
        b_v(p)= f(L_{vp})A_{vp},\qquad b=b_v(1),\quad b'=b_v'(1).
$$
$L_{vp}=L_v/(1+(p^2-1)r_v)$，故 $b_v(p)$ 及它的前两阶导数均支在 $L_v$ 的一个固定离零有界谱段，且由 (4) 有
$$
                  \|\partial_p^j b_v(p)\|\le C_f\ell^j,\quad j\le2 .
$$
令 $\mu_v$ 为 $b$ 在 $L_v$ 上的正谱测度。以下 $\mu_v$ 只指这份角谱，不是光面位置的算子值测度。

给定尺度 $H=H(v)\to\infty$，要求
$$
                     H^3\ell^2/v^2\to0 .                            \tag{6}
$$
取 $h=Ht$，$t$ 限在一个固定紧集。把 (3) 用于 (2) 两端，以 $b_v(1\pm h/(2v))=b\pm (h/(2v)) b'+O(h^2\ell^2/v^2)$ 展开。相位乘子为
$$
       P(t)=\mathscr R(v-h/2)\mathscr R(v+h/2)
            =\exp\!\big(iL_v [s_v(h/2,r_v)-s_v(-h/2,r_v)]\big).
$$
由对称性，括号为 $Ht+O(H^3/v^2)$，对 $t$ 求任意固定阶导数后余项仍为 $O(H^3/v^2)$。因此对任意 $\theta\in C_c^\infty(\mathbb R)$，置 $\Phi(u)=\int\theta(t)e^{itu}dt$。对任意中心 $z\in\mathbb R$，在上述固定 $L_v$ 谱段内，
$$
 \begin{split}
   \int\theta(t)e^{-iHzt} P(t)\,dt
      &=\Phi(H(L_v-z))+\mathcal E,\qquad
       |\mathcal E|\le C_N \frac{H^3}{v^2}(1+H|L_v-z|)^{-N},\\
   \left|\int t\,\theta(t)e^{-iHzt} P(t)\,dt\right|
      &\le C_N(1+H|L_v-z|)^{-N}.
 \end{split}                                                        \tag{7}
$$
确实提去 $e^{iH(L_v-z)t}$ 后用分部积分即可。误差对 $r_v$ 的全谱一致。

置 $m_v(z)=\int(1+H|\lambda-z|)^{-4}d\mu_v(\lambda)$。将上述展开乘 $\theta(t)e^{-iHzt}$ 积分得
$$
 \begin{split}
 \left|\int\Phi(H(\lambda-z))\,d(\mu_v-\nu_f)(\lambda)\right|
 \ \le C\left(\frac{\ell}{v}
          +\frac{H^2\ell^2}{v^2}
          +\frac{H\ell}{v}m_v(z)^{1/2}
          +\frac{H^3}{v^2}m_v(z)\right).                           \tag{8}
 \end{split}
$$
第三项来自 $\langle b',P(t)b\rangle$ 及其换槽式，先做 (7) 的积分再用 $\|b'\|\le C_f\ell$ 和 Cauchy–Schwarz。若先取逐点绝对值则损失局部的平方根因子。

## 质量自举与去平滑

取 $Q_v=\sup_z\mu_v([z-1/H,z+1/H])$。分解成长度 $1/H$ 的相邻小段可知 $m_v(z)\le C Q_v$。选 $\Phi\ge0$ 且在 $[-1,1]$ 至少为一，例如用紧频光滑窗的 Fourier 变换取绝对值平方，再作固定放缩。$\nu_f$ 有有界密度，故 (8) 给
$$
         Q_v\le C/H+C'\left(\ell/v+H^2\ell^2/v^2+
                     (H\ell/v)\sqrt{Q_v}+(H^3/v^2)Q_v\right).
$$
由 (6) 最后一项可吸收，根号项用平方配方。得到 $Q_v\le C''/H$。放回 (8)，对每个原来的 $\Phi$ 一致于中心有
$$
        H\int\Phi(H(\lambda-z))\,d(\mu_v-\nu_f)(\lambda)\to0 .
                                                                    \tag{9}
$$
$H$ 倍的重标度正测度在任一单位段上质量一致有界。对任一紧支光滑测试，可先在其 Fourier 变换上乘扩大的光滑紧截断，逆变换按 Schwartz 拓扑趋于原函数。因此 (9) 给在 $z=z_v\to x\ne0$ 时的模糊极限，极限为常数 $B|f(x)|^2/(\pi x^2)$ 乘 Lebesgue 测度。有限区间端点无原子，故可以取其指标。

最后取 $f=1$ 在固定中心 $x$ 邻域成立。由伸缩，$\mu_v$ 在此邻域等于 $v E_1$ 读出的 $Y_1^\natural$ 关于 $L/v$ 的谱测度。取 $H=v/\Delta_v$，(6) 即 (1) 的宽度条件。换轴使 $L$ 反号，因此 (1) 对两个向量均成立。

## 范围

证明不要求任一个角向谱带在质量上紧。若把 $\Delta_R$ 缩到 $R^{1/3}$ 或更小，(8) 的三次相位与振幅余项不再按本证法消失。
