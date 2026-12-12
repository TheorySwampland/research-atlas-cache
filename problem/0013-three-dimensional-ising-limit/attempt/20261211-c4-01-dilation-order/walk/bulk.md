# 体积归一热谱与面积误差

`ising-c4-01` · Lacia。固定高斯参考窗方差一的任一实际切线 $X$，写 $P_f(v)=\log E e^{\sqrt v X(f)}$、$Q(v)=\Pi_X(\sqrt v)$，$T_f,\Theta_f$ 用[热迹稿 (1)](heat.md)。依赖 t13s 的[体压 (6)–(9)][bulk]、[面积项 (3)–(4)][area]、[全尺度泡][bubble]、[滑动幂][power]和本端[正窗的超可加 (1)–(4)](addition.md)。上游仍是工作稿。最后一节的高斯窗另用 t13s 的[梯度项 (1)][gradient]。

## 体积极限

令 $D_L=[0,L)^3$，集合下标表示取其指示窗。以下函数在 $x>0$ 存在，实解析，且
$$
 \begin{aligned}
       B(x)&=\lim_{L\to\infty} |D_L|^{-1} T_{D_L}(x),\qquad
       b(x)=\lim_{L\to\infty} |D_L|^{-1} \Theta_{D_L}(x),\\
       -x B'(x)&=b(x),\qquad
       Q(v)=v\int_0^\infty e^{-v x}B(x)\,dx,\qquad
       B(x)\asymp b(x)\asymp Q(1/x).
 \end{aligned}                                                       \tag{1}
$$
常数对全部实际切线统一。对任意有界非负 Schwartz 窗或有界紧支非负体窗定义
$$
    D_T(f,x)=\int_{\mathbb R^3} B(x/f(z)^2)\,dz-T_f(x)
$$
零场处取零。则有
$$
     \boxed{\quad
        D_T(f,x)\ge D_T(f\wedge r,x)\ge0\qquad(r,x>0).
     \quad}                                                          \tag{2}
$$
特别地 $D_T(\mathbf1_D,x)$ 关于 $x$ 非增，且 $\Theta_D(x)\le |D|b(x)$。这里 $D$ 是任意有界可测集。

**体积极限的证明。** 对任意非负窗，
$$
          T_f(x)\le(1-e^{-1})^{-1}P_f(1/x),\quad
          \Theta_f(x)\le P_f(1/x).
$$
第一式在 Laplace 积分中只保留 $[0,x]$，第二式逐根用 $e^{-u}\le1/(1+u)\le\log(1+1/u)$。按超可加和平移不变，在大立方中铺满固定大小的整立方并丢掉余边即可，故两项极限分别是所有 $L$ 的上确界，$|D_L|^{-1}P_{D_L}(v)\le Q(v)$ 同理。正右半平面中，两项整级数由实部处的值上盖，局部一致有界，故极限局部一致解析，相应导数也收敛。Laplace 积分可用 $C Q(1/x)$ 支配，得到 (1) 的前几项。

说明支配和下界。按[体压稿 (6)–(7)][bulk]的同一长度配准，对任意 $v>0,t\ge1$ 有共同常数使
$$
               Q(t v)\le C t^\sigma Q(v),\qquad
                         \sigma=3/(2(3-b_*))<1,                     \tag{3}
$$
这里 $b_*<3/4$ 是滑动幂中 $g_R/g_r\gtrsim(r/R)^{b_*}$ 的指数。具体在一条实现列上对 $v,tv$ 分别选 $A_s\asymp A_R/\sqrt v$、$A_l\asymp A_R/\sqrt{tv}$。可令 $l\le s$，且 $A_s/A_l\gtrsim(s/l)^{3-b_*}$，体压之比至多 $C(s/l)^3$。先固定两个参数再取格极限即可。小自变量还可用 $Q(v)\le\sqrt v\,Q(1)$ 于 $v\le1$，来自 $\Pi_X$ 凸性。这也保证 $B(x/f^2)$ 对所列窗可积。

由 (1) 的积分及 $-x B'=b$ 得 $Q'(v)=\int e^{-vx}b(x)\,dx$，边界项由 (3) 消去。又 $vQ'(v)\ge Q(v)/2$，由 $\Pi_X$ 凸性。在积分的 $[0,\delta/v]$ 上，$v b(x)\le C v Q(v)(v x)^{-\sigma}$，所以取固定充分小的 $\delta$ 后该段至多贡献 $Q(v)/4$。余段由 $b(\delta/v)$ 上盖，因 $b$ 非增。结合固定倍率比较得 $b(x)\gtrsim Q(1/x)$，积分 $[x,2x]$ 得到 $B$ 的下界。这里也有 $B(\infty)=0$。

## 截断层的单调性

令
$$
                D_P(f,v)=\int Q(v f(z)^2)\,dz-P_f(v).
$$
由 (1)，$D_P(f,v)/v$ 为 $D_T(f,x)$ 的 Laplace 变换。证明 (2) 只须证明 $[D_P(f,v)-D_P(f\wedge r,v)]/v$ 完全单调；取空下段时同理。反演虽不必在零点有有限质量，但可以先在 $x$ 上乘 $e^{-x}$，再用[有限测度的初等正性](heat.md#同一条轴上的严格估计)。

先在平移不变的有限周期格上取站窗 $h\ge0$。用 $Q_\Lambda(v)$ 表给全图各站 $\sqrt v$ 场的归一对数配分再除以站数。用 t13s [分层式 (1)][area]的有限图版本，
$$
 \frac{\sum_i Q_\Lambda(v h_i^2)-P_h(v)}v
 =\int_0^\infty\!\!\int_0^1
       \sum_{i:h_i>s}\sum_j(s-h_j)_+
           \Gamma_{\sqrt v[(h\wedge s)+u(s-h)_+]}(i,j)\,du\,ds.   \tag{4}
$$
沿截断层 $h\wedge s$ 对 $s$ 积分，和同站处的全图齐次场比较，再把其余站的缺量线性补上，即得此式。将 $h$ 换成 $h\wedge r$ 刚好只保留 $s<r$。被积协方差关于 $v$ 完全单调，见[删图压差][delete]。故任意截断层段对应的差均完全单调。

固定原格半径和有限支撑后先让周期盒趋于无穷。每站常场压由热力学极限与边界面积上盖得到，局部零源自旋表由临界 Gibbs 态唯一性传递，有限支撑指数权亦然。然后用 $h_i=f(i/R)/A_R$、截断高度 $r/A_R$，沿实现切线的全格半径列取极限。体压项用[体压式 (6)][bulk]及凸函数在紧强度区间的一致收敛。先取连续紧支窗；有限加权站的层差即给极限中的 $[D_P(f,v)-D_P(f\wedge r,v)]/v$。有限步长的交替差分保留符号，故在光滑极限上有完全单调性，光滑性也由上段 Laplace 积分给出。一般有界紧支体窗可在固定大盒内用一致有界的连续窗作几乎处处逼近，Schwartz 尾部可截断，均由零场二点与指数矩上盖、体压单调和可积性传递。于是 (2) 成立。对指示窗，取 $r\le1$ 有 $D_T(\mathbf1_D\wedge r,x)=D_T(\mathbf1_D,x/r^2)$，得所述单调性，微分即有 $\Theta$ 的结论。

## 面积项的双侧界

取非零、非负、有限个轴向长方盒组成的固定阶梯窗 $f$，允许盒接面。则在 $x\downarrow0$，
$$
       \boxed{\qquad D_T(f,x)\asymp_f Q(1/x)^{2/3}.\qquad}          \tag{5}
$$
对单位化实际切线一致。先取这类集合 $D$ 的指示窗。$D_T$ 非负非增，故有
$$
 D_T(\mathbf1_D,x)\le(1-e^{-1})^{-1}D_P(\mathbf1_D,1/x)
                                              \lesssim_D Q(1/x)^{2/3}
$$
最后用[面积稿 (4)][area]。相反，取大 $v$，在 $D_P(\mathbf1_D,v)=v\int e^{-v x}D_T(\mathbf1_D,x)dx$ 中估计 $x\le\delta/v$ 的贡献，刚得上盖和 (3) 给 $C_D\delta^{1-2\sigma/3}Q(v)^{2/3}$。取固定 $\delta$ 充分小，面积稿下界保证剩余部分至少为 $c_D Q(v)^{2/3}$。该部分又由 $D_T(\mathbf1_D,\delta/v)$ 上盖，故由固定倍率比较有下界。一般阶梯窗的下界把窗截到最小正值，用 (2)。上界按支撑分块用 $T$ 的超可加性，把各单盒误差相加。此步没有假定非均匀窗误差也单调。

## 平滑高斯窗的对照

对 $f(z)=e^{-|z|^2}$，进一步采用 t13s [梯度稿 (1)][gradient]及其正场质量隙等前提。则
$$
          0\le D_T(f,x)\lesssim
                    Q(1/x)^{1/3}\big(1+\log Q(1/x)\big)
                                     \qquad (x\downarrow0).         \tag{6}
$$
而在某个固定倍数区间 $[c x,C x]$ 上，对 $D_T(f,\cdot)$ 的平均与 $Q(1/x)^{1/3}$ 可比。这里点态界多一个对数，未断言精确首项或处处同阶下界。

由 (2) 与 $D_P(f,1/x)\asymp Q(1/x)^{1/3}$，在任意固定倍数区间有上述平均上盖。在表示 $D_P(f,1/x)$ 的 Laplace 积分中，$0<s<c x$ 的贡献至多 $ec D_P(f,1/(c x))\lesssim c^{1-\sigma/3}Q(1/x)^{1/3}$。$s>C x$ 的贡献至多 $2e^{-C/2}D_P(f,1/(2x))$。令 $c$ 充分小且 $C$ 充分大，得平均下界。

为得点态上盖，令 $g(u)=D_T(f,x(1+u/4))$。在复圆盘 $|u|\le2$ 上，积分的实部参数至少 $x/2$，故 $|g(u)|\le C Q(1/x)$，由上述右半平面上盖、(1)、$0\le f\le1$ 和 $\Pi_X$ 的凸性得到。取 $m=O(1+\log Q(1/x))$ 足够大，零点处的 $m$ 阶 Taylor 多项式 $p_m$ 在 $[-1,1]$ 上的一致误差不超过一。对任意 $m$ 次多项式 $p$，
$$
                   |p(0)|\le C(m+1)\int_{-1}^1|p(u)|\,du .
$$
确实 $p(\cos t)\sin^2 t$ 是次数至多 $m+2$ 的三角多项式，在 $\pi/2$ 取值 $p(0)$，逐项绝对值上盖其 Fourier 系数即可。对 $p_m$ 使用此式，再用 $g$ 的非负性和刚证的平均上盖，就得到 (6)。

## 与全网格选择的距离

由[体压变换 (9)][bulk]，若用高斯参考单位重标一条切线 $X^a(f)=X(f(\cdot/a))/c_X(a)$，则
$$
                  B_{X^a}(x)=a^3 B_X(c_X(a)^2 x).
$$
因此在每一条实际切线上 $B_X(1),B_X(4),B_X(9)$ 三个读数分别相同，就能推出共同的幂次体压。事实上 $c_X(a)$ 遍及全部正数，故 $B_X(4x)/B_X(x)$ 及 $B_X(9x)/B_X(x)$ 各自为常数，由连续性和两个无理比对数得共同的纯幂，再用 (1) 即可。反向的共同体压也给共同 $B$。该条件与[体压稿][bulk]的二点选择相接，尚未证明三项相同，也没有从共同体压推出全部场律的选择。

[bulk]: ../../20261211-tangent-uniqueness/field/pressure.md
[area]: ../../20261211-tangent-uniqueness/field/interface.md
[gradient]: ../../20261211-tangent-uniqueness/field/gradient.md
[bubble]: ../../20261211-tangent-uniqueness/higher/bootstrap.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md#正实强度的完全单调性
