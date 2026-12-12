# 全部光滑角窗可用同一枚零频双磁波

Lacia，`ising-02`。沿用[二次尺度端点层](thin.md)和[两份角剖面](profile.md)的实际磁切线、规范及候选输入。另用[原测试 (2)–(3)](../ray/pair.md#原测试在单条切线上的输入)（blob `e44d09a18926`），采用 07 [有限传播及转动支撑 (3)–(4)](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md)（`8fe56adaaeac`）的证明方法。这里只对一个有界内部乘子工作，并在 $M$ 而非 $\sqrt{M^2+k^2}$ 上作有限传播。所有结论逐枚成立，不用尺度律或切线平均。与[反向单腿 (1)–(2)](../isolate/phase.md)分别有不同的前提，后者直接用磁点共轭处理一阶。

## 结论

记 $r_-=\inf_{\operatorname{supp}\eta}(z-y)>0$。取固定实二阶 Gevrey 窗 $\chi$，在零附近为一，支在 $(-r_-/2,r_-/2)$，下文只用
$$
            b_{\rm L}=b_\chi(0)
              =\int\chi(Y-y)\eta(y,z)\zeta_{y,z}(Y)\,dY\,dy\,dz .
$$
这是固定的负阶内部测试，与 $R$ 无关。$B_R=2MS/(R^2+M^2)$，$D_R=(1+M^2/R^2)^{1/2}$。对 $h\in C_c^\infty(\mathbb R)$（或任一固定多项式），设 $V_R$ 有以下短长度上盖。对每个 $\epsilon>0$ 可在 $D_R$ 图以任意逆幂小的误差将它换为支在 $\Lambda\le R^{-1+\epsilon}$ 上的向量，且
$$
                          \|D_R V_R\|\le C\sqrt R .
$$
则任给 $C_0$ 和 $\theta<\tau<1/2$，有
$$
 \boxed{\quad
       \sup_{|v|\le C_0 R}
       \left|\langle b_\chi(v)-b_{\rm L},h(B_R)V_R\rangle\right|
                                  \le C_{\tau,h,V} R^{\tau-1/2}.
 \quad}                                                             \tag{1}
$$
多项式在配对中移到双磁波槽后使用。这个替换对 $V_R$ 乘任意固定的偶 Schwartz 质量窗 $m(M/R)$ 仍成立。原来的 $\chi$ 换成另一枚允许的窗，差为任意逆幂小。

取 $U_R=R^2\kappa Z_R/2$，$U_R(g)=R^2G(g)Z_R$，$g\in C_c^\infty(\mathbb R^\times)$。当 $h$ 光滑紧支时有
$$
 \boxed{\begin{aligned}
       \langle b_{\rm L},h(B_R)U_R\rangle
         &=C_X(h,\eta)+O(R^{\tau-1/2}) &&(h(0)=0),\\
       \langle b_{\rm L},h(B_R)U_R(g)\rangle
         &=C_X(h,g,\eta)+O(R^{\tau-1/2}).
 \end{aligned}}                                                     \tag{2}
$$
第二式用[远位置角剖面 (1)](flux.md)及其候选输入，第一式用[整条角剖面 (1)](profile.md)。对固定多项式 $h$，把右侧常数直接按相应积分式读取，(2) 仍成立。特别
$$
 \boxed{\quad
    \left\langle B_R b_{\rm L},\frac{R^2}2\kappa Z_R\right\rangle
       =-\int\overline{\eta(y,z)}\,r\int_0^1P_X(r,w)\,dw\,dy\,dz
                     +O(R^{\tau-1/2}).
 \quad}                                                             \tag{3}
$$
这三式均为普通参数极限，**不取参数平均**，也无需给 $\kappa Z_R$ 假定自旋一阶域。对实 $\eta,h,g$ 可把 $Z_R$ 换成 $(Z_R+Z_{-R})/2$ 而保留右侧和同阶误差。确实楔实结构保持 $M,J=MS,\kappa,G(g),b_{\rm L}$，并交换 $Z_R,Z_{-R}$，在左边取实部即可。

## 只截去一枚离两端都远的波

固定 $\theta<s<\tau$ 和 $0<\epsilon<\tau-s$，令
$$
       \delta=R^{-2+\epsilon},\qquad d=\sqrt\delta .
$$
取另一枚同阶实紧窗 $\omega=1$ 于 $[-1,1]$，支在 $[-2,2]$。取 $R$ 充分大使 $\omega(\cdot/\delta)$ 的支撑落在 $\chi=1$ 处。记
$$
       u=b_\chi(v)-b_{\omega(\cdot/\delta)}(v) .
$$
主张在全部所述参数上
$$
                     \langle u,h(B_R)V_R\rangle=O_N(R^{-N}) .
                                                                    \tag{4}
$$
一旦有此式，对 $v,0$ 分别应用，再对窄层用[角尾 (1)](thin.md)得 (1)，因为
$R^s R\delta\sqrt R=R^{s-1/2+\epsilon}$。多项式角窗在这一步先限在 $|B_R|\le d_*$，余段用该稿 (6)。固定窗之差的说法也随 (4) 得出。

在内部交换谱取 $X_0=G(a^2)$，其中 $a$ 实光滑紧支，$a(x)=x$ 于 $|x|\le r_++1$，$|a(x)|\le |x|$。则 $X_0\le\kappa$，且 $X_0$ 在双磁核上等于
$$
               (1-w)\ell^2+w(r-\ell)^2=\ell(r-\ell).
$$
对内部乘子这一替换沿用[端点稿 (5)](mode.md#把相位消在一端)的 $Y$ 平移与 Fourier 展开，光滑函数演算用位置稿中的乘子图上盖。特别 $u$ 在负阶图中可乘一枚支在 $\sqrt{X_0}\ge c d$ 的光滑 $X_0$ 窗而保持不变，$c>0$ 固定，因为 $\ell\ge\delta$ 且 $r-\ell\ge r_-/2$。这等价于可用支在该区的普通向量在负阶图逼近。这里仅为每个固定 $R$ 取逼近，未要求这枚乘子在 $R$ 上有共同图界。

## 传播及 $J$ 的正整数次幂

由内部质量型的方差公式
$$
       \Gamma_{X_0}\le 4\|a'\|_\infty^2 X_0 .
$$
因此 $\sqrt{X_0+\xi}$ 的速度一致不超过 $\|a'\|_\infty$，$\xi>0$。按 07 传播稿 (3) 的热核证明后令 $\xi\downarrow0$，$\cos(tM)$ 在 $\sqrt{X_0}$ 上有此有限速度。取常数 $c_1$ 充分小。若 $F$ 为偶 Schwartz 函数且其 Fourier 逆像支于 $|t|\le 2c_1 R d$，则
$$
       \mathbf1_{\{\sqrt{X_0}<cd/2\}}\,
                        J^l F(M/R) u=0\qquad (l=0,1,\ldots) .       \tag{5}
$$
每个有限 $l$ 的向量均在 $M$ 和 $J$ 的任意固定幂域。确实[角尾 (2)](thin.md)在任一 $M\le T,\ T\ge R$ 带外给指数尾，带内 $|S|\le C_1 T$ 时用普通的 $D_R^{-1}$ 上盖和 $F$ 快降。$l=0$ 的支撑由上述逼近及有限速度得到。设支撑已对 $l$ 成立，取 $q$ 为在 $\sqrt{X_0}<cd/2$ 内支撑的光滑 $X_0$ 窗，包括零附近的窗。按原测试链式 (3)，$J q(X_0)w$ 是质量一阶图对偶中的和，各项以 $q(X_0),q'(X_0)$ 或 $q''(X_0)$ 为左因子。因 $J^l F(M/R)u$ 在质量一阶图且被这些乘子消灭，配对此和为零。由联合谱截断可移过 $J$。用原测试 $w$ 的稠密性即给 (5)。这里没有对角谱投影或 $|J|$ 直接使用局域性。

## 在增长的多项式阶数内截断传播半径

设 $n\le R^{\epsilon/40}$，$0\le l\le n$。对 $l\ge1$ 写
$$
        B_R^l=(2J/R^2)^l F_l(M/R),\qquad
        F_l(m)=(1+m^2)^{-l}.
$$
$F_l$ 的逆像是 $k_l=(e^{-|\cdot|}/2)^{*l}$，Fourier 约定 $F_l(m)=\int k_l(t)e^{itm}dt$。在时间变量乘二阶 Gevrey 偶窗 $\rho(t/L)$，$L=c_1 R d$，$\rho=1$ 于 $[-1/2,1/2]$，支在 $[-1,1]$。所余 Fourier 变换记为 $E_l$，有
$$
          \sup_m(1+m^2)^l|E_l(m)|
                              \le e^{-L/4+C l\log(2+l)} .           \tag{6}
$$
确实每个 $0\le j\le2l$ 的分布导数 $k_l^{(j)}$ 都是测度，可将 $j$ 次导数分到 $l$ 个因子上，每个至多两次。每个因子连同两阶导数的 $e^{|t|/2}$ 加权变差均有绝对上盖，因 $k_1''=k_1-\delta_0$。卷积后上盖 $C^l$。用 $(1-\partial_t^2)^l$ 作用于所余部分，其变差由 Leibniz 公式、Gevrey 界及 $|t|\ge L/2$ 给出 (6)。

按[角尾 (6)](thin.md)和紧谱上的平凡上盖，
$$
       \|D_R^{-1} B_R^l u\|\le C R^s(1+d_*)^l+O_N(R^{-N})
$$
对 $l\le n$ 一致。因此将 $F_l$ 换为短传播部分，在 $D_R^{-1}$ 图只付 (6) 乘上这个上盖。短部分的时间核不必光滑，在 $t$ 上再卷积任意小半径的偶光滑近似单位。由 (5) 与短长度输出配对为零，解限用谱上的一致有界乘子和 $D_R^{-1}$ 图支配收敛。$l=0$ 直接用支撑，或作同样的近似。$V_R$ 的短长度替代取在 $R^{-1+\epsilon/4}$ 内，故 $\sqrt{X_0}\le\Lambda<cd/2$。若误差需乘指数增长的系数，先在整个 $h(B_R)$ 上换成短长度输出，代价由 $h$ 有界或固定多项式及[角尾 (6)](thin.md)支付。没有把单项替代的任意逆幂误差累加指数多次。

对平滑紧支 $h$，在 $[-d_*,d_*]$ 由次数 $n=\lfloor R^{\epsilon/40}\rfloor$ 的多项式 $P_n$ 逼近，误差 $O_A(n^{-A})$ 对每个 $A$ 成立，系数绝对值和至多 $e^{C(n+1)}$。具体取 $h(d_*\cos t)$ 的余弦级数，逐项用 Chebyshev 递推即可。区间外 $P_n(B_R)$ 及 $h(B_R)$ 作用于 $u$ 的 $D_R^{-1}$ 代价均任意逆幂小，仍由角尾稿 (6)。对多项式的每项使用 (5)–(6)，总误差至多
$$
                C R^{s+1/2}\exp(-L/4+C(n+1)\log(2+n)) ,
$$
为任意逆幂小。若 $h$ 原是固定多项式，直接用相应次数即可。这证明 (4)。

## 应力输入与普通参数极限

[单腿稿 (10)](../isolate/leg.md#实际压力波)所用的调和能量和长度尾给 $U_R,U_R(g)$ 的短长度上盖，二次剖面允许以光滑长度窗取极限。乘偶 Schwartz 质量窗的说法对一般上述 $V_R$ 也成立。确实先在 $R^{-1+\epsilon/2}$ 内截短，用 $\cos(tM/R)$ 的真长度传播把窗的 $|t|\le cR^\epsilon$ 部分送入 $R^{-1+\epsilon}$，其余 Fourier 系数的绝对积分任意逆幂小，在 $D_R$ 图用与余弦对易即可。

对 (2) 的两份 $V_v$，写 $W_v=h(B_v)V_v$，此段先用光滑紧支的 $h$。由[角剖面末节](profile.md#缩窗和符号)及[远位置稿 (7) 后](flux.md#整轴上的端点)，当 $v/R\in[1/2,2]$ 有
$$
            \|D_R\partial_v^j W_v\|\le C_j R^{1/2-j}
                      \qquad(j=0,1,\ldots) .
$$
将相应的原配对 $\langle b(v),W_v\rangle$ 在 $v=R+R^a t$ 上以一枚积分为一、支在 $(-1,1)$ 的光滑窗积分，$0<a<\tau-\theta$。贡献中 $(1-\chi(\ell))b$ 的部分为任意逆幂小。这是[内段稿](mode.md#缩到端点)的固定窗分部，每次多付 $R^{-a}$，起始上盖 $O(R^{\theta+1/2})$。余下 $b_\chi(v)$ 用 (1) 换为 $b_{\rm L}$。最后把 $W_v$ 换成 $W_R$，由 $\|D_R^{-1}b_{\rm L}\|\lesssim R^\theta$ 只付 $O(R^{a+\theta-1/2})$。这就消去了平均。固定多项式时，先用光滑紧支函数在 $[-d_*,d_*]$ 上代替，再用角尾 (6) 换回，加大 $d_*$ 使它也覆盖所有 $[0,r]$。因此 (2)–(3) 成立。

**限制。** (1) 对固定质量窗成立，不直接给出该窗下 (2) 右侧的数值。尚未证明 (3) 的实部极限非负，故 C 仍待证。
