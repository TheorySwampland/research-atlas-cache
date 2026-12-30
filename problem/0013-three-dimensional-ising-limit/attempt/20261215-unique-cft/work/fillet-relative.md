# 两角的模比与一角的极限

本页从[平面切口][profile]和[有限表余循环][cocycle]出发，替换[去射线][raycut]第 1–2 节涉及无穷远剖面荷的步骤。沿用[平面切口][profile]的坐标、平面费用 (2)、半侧包含与普通楔几何模作用。以下不需证明其 (12)–(13)，也不需引入 $Q_*$。有限表的加权余循环不等式和三维原格恢复这些前件仍需另行证明。

下文实参数 $s$ 为旧模时间的 $2\pi$ 倍，$r=e^s$，$D_A(r)=\Delta_A^{-i\log r/(2\pi)}$。写 $\operatorname{Ad}U(A)=UAU^{-1}$。

## 一侧的模比

记 $M=M_0$。若真空不动的一参数群 $U$ 满足

$$
 \operatorname{Ad}U(1)(M)=A,\qquad
 D_M(r)U(t)=U(rt)D_M(r)\quad(r>0),
$$

则

$$
 D_A(r)=U(1-r)D_M(r),
 \qquad D_M(r)^{-1}D_A(r)=U(r^{-1}-1).
 \tag{1}
$$

只需把 $D_A(r)=U(1)D_M(r)U(-1)$ 中的最后一项移位。若 $V,W$ 对 $B,C$ 有同样性质，并且 $\operatorname{Ad}U(1)(B)=C$，代入 $D_C(r)=U(1)D_B(r)U(-1)$ 得到

$$
 U(-1)W(t)U(1)=V(t)U(t),\qquad t=1-r\le0 .
$$

取 $s,t\le0$ 比较右端在 $s+t$ 和两项乘积。消去首尾，得 $V(t)U(s)=U(s)V(t)$。取逆延伸到独立实参数，再代回得 $W(t)=U(t)V(t)$。在 $B=M$ 时可取 $V=1$，即有路径唯一性。此步无需无界生成元的换序或取强导数。

## 二次包络恢复真实对偶

对有常数下界和正二次上盖的剖面 $f$，设从 $M$ 到 $M_f$ 的单条路径 $E_f$ 满足 (1) 的前提。由[平面切口][profile]的抛物线归约，正二次多项式 $p$ 对每份这样的 $f$ 满足

$$
 \operatorname{Ad}E_p(1)(M_f)=M_{p+f}.
$$

由前节 $E_p$ 与 $E_f$ 对易。用所有正二次多项式的锥覆盖任意开楔，得

$$
 \operatorname{Ad}E_f(1)(M_g)\subset M_{f+g}
 \tag{2}
$$

对任意实剖面 $g$ 都成立。若已知真对偶 $M_f'=J M_{-f}J$，且 $f,-f$ 都有单条路径，则反射给出 $\operatorname{Ad}E_{-f}(1)(M_f)=M$。由前节 $E_{-f}(t)=E_f(-t)$。把 (2) 应用于 $-f,f+g$ 即给等号。由此也得这类 $f$ 的可加与对易结论。

紧支非负折线只需有限个三角帐篷的最大值。对这些函数，真对偶来自[平面切口][profile]的 (1) 及倾斜估计。于是有限个帐篷最大值的两两差 $h$ 已有 (2) 的等号，其负数也一样，故 $M_h'=J M_{-h}J$。

设 $f$ 连续且 $f(y)=o(1+y^2)$。给 $d>0$，写 $p=d(1+y^2)$。存在上述差 $h$ 满足 $|f-h|\le p$。确实对 $f^\pm$ 各选一个紧段，段外对应函数不超过 $p/2$。段内每点放一枚触及该点函数值且全域不越过函数加 $d/2$ 的非负三角帐篷，取足够窄的底即成。其在误差内的开集覆盖紧段，由有限子覆盖取最大值。

一方面 $f\le h+p$ 给出 $M_f'\subset\operatorname{Ad}E_p(1)(M_h')$。另一方面 $-f\le-h+p$ 给出 $J M_{-h+p}J\subset J M_{-f}J$。由正二次加法和反射，$J M_{-h+p}J=\operatorname{Ad}E_p(-1)(M_h')$。合并得到

$$
 \operatorname{Ad}\big(E_p(-1)E_p(-1)\big)(M_f')
       \subset J M_{-f} J .
$$

这里 $E_p(1)$ 只含平直平移与单个锥流在参数 $d$ 处的乘积。令 $d\downarrow0$ 用二者的强连续性，得 $M_f'\subset J M_{-f}J$。反向包含由类空局域性给出。这就证明所有连续次二次剖面的真对偶，同时给出**每份有界连续平移剖面**在任意背景上的 (2) 等号。

## 消去任意运动的背景

连续次二次剖面 $g$ 可以无下界。给 $a>0$，$p(y)=ay^2$，则 $g+p$ 有常数下界及正二次上盖。还满足

$$
 \operatorname{Ad}E_p(1)(M_g)=M_{g+p}.
 \tag{3}
$$

上包含是 (2)。反向包含只需证明 $W_{g+p}$ 被 $W_{h+p}$ 覆盖，其中 $h$ 取所有大于等于 $g$ 的正二次多项式。若 $(q,x,v)\in W_{g+p}$，则 $a<1/q$。事实上稍往过去取点 $(q+\delta,x,v-\delta)$ 留在开域中，按 $|y|\to\infty$ 比较覆盖二次式得 $a\le1/(q+\delta)$。对过去点再用一次严格结论，于是 $v-\delta+(x-y)^2/(q+\delta)-ay^2$ 是所需 $h$。其对应锥包含原点。故 (3) 成立。

因此

$$
 M_g=\operatorname{Ad}\big(E_p(-1)E_{g+p}(1)\big)(M).
$$

对有界连续剖面 $f$，括号中两项都与 $E_f(t)$ 对易。由协变性，$E_f$ 相对 $M_g$ 仍按一次齐次，并且 $\operatorname{Ad}E_f(1)(M_g)=M_{f+g}$。代入 (1)，

$$
 \boxed{D_{M_g}(r)^{-1}D_{M_{f+g}}(r)=E_f(r^{-1}-1).}
 \tag{4}
$$

右端不依赖 $g$。这一步无需 $g$ 与 $f$ 在无穷远的相对估计，也不需对 $M_g$ 再用一次半侧模包含定理。

## 有限表中的距离估计

按[三个角][three]取 $P_j=M_{g_j}'$，$Q_j=M_{g_j+f}'$，$C_j(s)=\Delta_{P_j X_j}^{is/(2\pi)}$，$Y_j(s)=\Delta_{Q_j X_j}^{is/(2\pi)}$。设 $C_j(s)$ 强收敛于已知强连续群 $A(s)$。单独的 $P_j,Q_j$ 模群无需收敛。只需它们的公共内部有固定循环代数，且 $Q_j X_j$ 的共同外部有固定循环代数。后者见[去射线][raycut]第 1 节。前者由 $|g_j(y)|\le C(1+y^2)$ 确保，因 $J M_{C(1+y^2)}J\subset P_j$，前一开锥含小菱形。

对固定 $j$ 取[三个角][three]第 2 节的共同矩阵逼近，逼近指标记为 $m$。四角顺序为 $00=P,10=Q,01=PX,11=QX$。下式暂略 $j,m$，置 $\tau=s/(2\pi)$，

$$
 U=\rho_{10}^{i\tau}\rho_{11}^{-i\tau},
 \qquad V=\rho_{00}^{i\tau}\rho_{01}^{-i\tau},
 \qquad \eta=\|(U-V)\Omega\|.
$$

取内部测试 $b,a\in P$，外部 $e$，令 $y=\sigma_{11}^{\tau}(b)\Omega$，$c=\sigma_{01}^{\tau}(a)\Omega$，$B=\sigma_{10}^{\tau}(b)$，$H=\sigma_{00}^{\tau}(a)$。有 $Uy=BU\Omega,Vc=HV\Omega$，且 $U\Omega$ 在 $10$ 角仍给原态。因此

$$
 \|y-c\|
 \le \|B\Omega-H\Omega\|
       +2\|c-e\Omega\|+(\|H\|+\|e\|)\eta .
 \tag{5}
$$

先在两项都左乘 $U$，第二项换成 $Vc$ 产生的误差由在 $e\Omega$ 处比较 $U,V$ 给出，再把 $HV\Omega$ 换成 $HU\Omega$。此估计甚至不需 $b$ 的一致范数上盖。

取外层几何子列使包含增量可和，固定 $j$ 后令 $m\to\infty$ 时的矩阵条件费用上极限不超过相应增量。[有限余循环][cocycle]给正权 $w(s)$ 下的 $\int w\eta_{jm}^2$ 上界，换时间尺度时计入雅可比。由 Fatou 和 Tonelli，

$$
 \sum_j\liminf_m w(s)\eta_{jm}(s)^2<\infty
 \qquad\text{几乎处处}.
$$

所以对几乎所有 $s$ 和每个 $\delta>0$，充分大 $j$ 时有任意大的 $m$ 使 $\eta_{jm}<\delta$。只要固定 $j$ 后四角的矩阵模向量趋于相应真模向量，并使 $\|a\|$ 对给定测试一致有界，(5) 和 (4) 即给

$$
 \begin{aligned}
 \|Y_j(s)x-C_j(s)z\|
     &\le \|T_s x-z\|+2\|C_j(s)z-e\Omega\|+K\delta,\\
 T_s&=E_f(e^{-s}-1)
 \end{aligned}
$$

对固定内部测试向量 $x,z$、外部测试 $e$ 和充分大 $j$ 成立。给 $x$，先以 $z$ 逼近 $T_s x$，再以 $e\Omega$ 逼近 $A(s)z$，最后取 $\delta$ 小。由酉性和稠密性推得 $Y_j(s)\to A(s)T_s$ 强收敛。固定一份好 $s$，几乎每个 $t$ 同时满足 $t,s+t$ 好，故可取乘法极限。先以强连续性延拓 $t$，再延拓 $s$，得到全部参数的群律。

## 平台极限

群律给 $A(t)E_f(z)=E_f(e^tz)A(t)$。先取 $z=e^{-t}(e^{-s}-1)$，遍历所有非负系数后取逆。给 $0<c\le a/16$，取紧支平台 $f_n(y)=\min(c,\max(0,c+n-|y|))$。反向开楔 $jW_{-f_n}$ 递增至 $jW_{-c}$，因为每个点有一份正二次上盖，在足够远处它非负，有限横段上则平台最终等于常数。由已证对偶和开域加性，

$$
 M_{f_n}\downarrow M_c .
$$

标准代数的递减极限给出 $D_{M_{f_n}}(r)\to D_{M_c}(r)$ 强收敛。由 (1) 两种次序得 $E_{f_n}(t)\to U_v(ct)$ 对所有实数 $t$ 强收敛，从而

$$
 A(t)U_v(z)=U_v(e^tz)A(t).
$$

这正是[去射线][raycut]的 (2)，无须无穷远二次荷。其第 3 节从伸缩到代数等号另有 Tomita 域和局域性证明负担。

## Lean 边界

下游工程在 [Wedge][wedgelean] 中分别给出 (1)–(5) 及平台开域极限。见 Modular、Profile、Unbounded、Ratio、Cocycle、CornerLaw、Ray、Plateau 与 Vertical。强极限在 [Analysis/Modular/Limit][limit]，先用两向量轨道投影证明交换子检验足以传递自伴真空轨道，再由两侧实子空间的逼近得到 $(1+\Delta)^{-1}$ 的强收敛。固定低频窗口后用连续函数演算与指数级数，最后移除窗口。标准递减代数的极限即其特例。[Realized.vertical][vertical] 把平台极限与有限表比较接在一起。这些结论均有明确前件，尚不意味着 Ising 切线已有这些性质。

[profile]: fillet-profile.md
[raycut]: ../../20261214-fixed-point-subtraction/work/raycut.md
[three]: ../../20261214-fixed-point-subtraction/work/threecorner.md
[cocycle]: ../../20261211-ising-c4-02-entropy/cocycle.md
[wedgelean]: https://github.com/TheorySwampland/three-dimensional-ising--lean/tree/main/research/unique-cft-lean/output/UniqueCFT/Geometry/Wedge
[limit]: https://github.com/TheorySwampland/three-dimensional-ising--lean/tree/main/research/unique-cft-lean/output/UniqueCFT/Analysis/Modular/Limit
[vertical]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/unique-cft-lean/output/UniqueCFT/Conformal/Modular/Limit/Plateau.lean
