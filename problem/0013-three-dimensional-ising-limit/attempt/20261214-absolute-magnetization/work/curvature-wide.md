# 首尾半径任意远的原格锐比较

本篇只估计真实临界格点量，沿任意两个实半径 $S\ge R$，允许 $S/R$ 以任意速度趋于无穷。以下 $o_R(1)$ 均对这样的 $S$ 一致。先得低频二次型的常数一，再把两宽之间的严格余量分给本窗的一阶绝对矩。在证明中只取[同题频率稿](../../20261211-critical-magnetic-path/paper/scale.tex)的 Fourier estimates 一节和 [Qiu 预印本 Theorem A](https://arxiv.org/pdf/2611.35889#page=3) 的二点旋转，不需点态 Yukawa 余项或严格的临界指数界。

## 原格量

令 $Q_R(f)=E M_{1/R}(f)^2$，$A_R(f)=E|M_{1/R}(f)|$。对任一固定非零实 Schwartz 窗 $f$，
$$
 \boxed{\quad
 (1-o_R(1))(R/S)^3\le \frac{Q_S(f)}{Q_R(f)}
                      \le(1+o_R(1))R/S .\quad}                    \tag{1}
$$
还可让窗随 $R,S$ 变化，只要 $\widehat f$ 支在 $|p|\le\epsilon_R R$ 内，其中 $\epsilon_R\downarrow0$ 任意给定。此时余量与窗无关，所以 (1) 是整份低频子空间上的二次型序，允许任意带号抵消。

对于固定 $f$ 有更精确的三宽上盖。写
$$
 v_R=\frac{2Q_{2R}(f)}{Q_R(f)},\qquad \lambda=S/R.
$$
当 $\lambda\ge2$ 时，
$$
 \frac{\lambda Q_S(f)}{Q_R(f)}
 \le 1-\frac43(1-\lambda^{-2})(1-v_R)+o_R(1).                       \tag{2}
$$
当 $1\le\lambda\le2$ 时不等式反向。两段都允许带限变窗。

最后令 $f$ 为固定非负非零 Schwartz 窗。只在两宽上加一阶磁化，置
$$
 B_R(f)=Q_R(f)\exp\left\{\alpha(1-v_R)_+(v_R-1/4)_+
                 \frac{A_R(f)}{\sqrt{Q_R(f)}}\right\}.             \tag{3}
$$
有 $\alpha_f>0$，对每个 $|\alpha|\le\alpha_f$，
$$
 \boxed{\quad
 (1-o_R(1))(R/S)^3\le \frac{B_S(f)}{B_R(f)}
                         \le(1+o_R(1))R/S.\quad}                    \tag{4}
$$
即在两端幂次同时保留常数一的条件下，允许确定的、随场形状变化的正负扰动。严格余量由 $v_R$ 决定，退到两端时扰动也退到零。这里没有把 (4) 直接推给未加权的 $A_R$。

## 从动量比较到角向相对误差

记格点协方差的谱密度为 $g(k)$，$k\in[-\pi,\pi]^3$，记 $\omega(t)=2-2\cos t$。在[频率稿的原轴与斜面比较](../../20261211-critical-magnetic-path/paper/scale.tex)中，所需的是以下几条。

* $g$ 可取在开卦限上连续，随每个坐标绝对值非增。固定另外两个非零坐标时，$g$ 是余下一个坐标 $\omega(k_i)$ 的 Stieltjes 函数。
* 低频有 $H_0(|k|_1)-C\le g(k)\le H_0(|k|_\infty)$，其中 $H_0$ 是亚临界原轴函数的一条子列极限，$H_0(r)\asymp\chi_{1/r}\to\infty$。另外 $g(k)\le C|k|^{-2}$，$g(k)\asymp\chi_{1/|k|}$ 于低频成立。

这里的 $H_0$ 可换成由临界态本身给定的
$$
 H(r)=\lim_{s\downarrow0}g(r,s,s)=F(\omega(r)),\qquad
 F(z)=a+\int_{[0,\infty)}\frac{\xi(du)}{z+u},\quad a\ge0,\quad
 \int\frac{\xi(du)}{1+u}<\infty .                                 \tag{5}
$$
单调性给极限，$H\le H_0$，故下界仍成立。上界用 $g$ 的坐标序。$H_0(r)-C\le H(r)$ 由取极限得到。Stieltjes 积分在此极限下封闭，因为用 $(1+u)^{-1}$ 加权后总质量有界，允许 $\infty$ 处原子贡献常数。

**角向估计**　以下是[第二期相对动量剖面 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/relative-momentum-profile.md)所用的角向输入。为说明它为何可同时用于两个无界分离的尺度，给出推导。有
$$
 \lim_{\eta\downarrow0}\operatorname*{ess\,sup}_{0<|k|\le\eta}
         \left|\frac{g(k)}{F(|k|^2)}-1\right|=0 .                    \tag{6}
$$
取任意 $R\to\infty$，考察 $g(p/R)/H(1/R)$。在任一避开坐标面的紧集上它们有共同上、下界和连续模。事实上 $F_1(x)$ 为正 Stieltjes 函数时，$F_1(x)$ 非增而 $xF_1(x)$ 非减，可逐个坐标使用。故在开卦限上可抽取局部一致极限。空间测度
$$
 \kappa_R=H(1/R)^{-1}\sum_x G(x)\delta_{x/R}
$$
是盒磁化率单位乘一个有界正倍数，沿进一步子列收敛到旋转不变的温和测度，使用 Qiu 的 Theorem A 及滑动红外的多项式尾。实半径换整数部分只使缩放参数改变 $o(1)$，可用同一整数分母再乘有界正倍数。$\widehat\kappa_R$ 在扩大的主频胞上为所考察的密度。因此开卦限中的极限是同一个正连续径向函数 $g_*(|p|)$。这里无须识别原点或坐标面上的谱质量。

取固定 $r>0$，$0<\varepsilon<r/3$。原轴与斜面的两个方向给
$$
 g((r,\varepsilon,\varepsilon)/R)
   \le H(r/R)
   \le g((r-2\varepsilon,\varepsilon,\varepsilon)/R)+C.
$$
除以 $H(1/R)$，先送 $R$ 再送 $\varepsilon$，故 $H(r/R)/H(1/R)\to g_*(r)$，特别 $g_*(1)=1$。要转到接近坐标面的方向，取任意单位向量列 $p_R$，各坐标非零，反射后设 $p_R\to p\ge0$。把 $p_R$ 的各坐标从上方用严格正的 $p_i+\varepsilon$ 控制，得到 $g(p_R/R)$ 的下界。上界在所有坐标为正时直接成立。若有零坐标，不能只用 $H(|p|_\infty/R)$ 处理两个非零坐标的情形。此时将小分量折入某个非零坐标即可从卦限内逼近，具体如下。

设 $p=(p_1,p_2,0)$，$p_1,p_2>0$。则
$$
 g(p_R/R)\le g((p_1-\varepsilon,p_2-\varepsilon,0^+)/R)
 \le g((p_1-2\varepsilon,p_2-\varepsilon,\varepsilon)/R)+C.
$$
最后一步是[频率稿](../../20261211-critical-magnetic-path/paper/scale.tex)折面比较的单次形式 $g(a+b,c,0^+)\le g(a,c,b)+C$，其中 $0^+$ 表从卦限内的单调极限。该不等式直接在临界密度上由亚临界式传递，左边内极限至多为相应亚临界子列的面值极限上界，右边角落项由红外界一致控制。若仅有一个非零坐标则用刚证的轴极限。各式再送 $\varepsilon\downarrow0$，均得 $g(p_R/R)/H(1/R)\to1$。最后 $\omega(r)=r^2(1+O(r^2))$，用 (5) 吸收相对误差。由于起始序列任意，这证明 (6)。

## 单一谱积分控制整条尾

以 $d_*p=(2\pi)^{-3}dp$，令
$$
 W_R=R^{-2}\int_{\mathbb R^3}|\widehat f(p)|^2 F(|p|^2/R^2)\,d_*p .
$$
由 (6)，
$$
 R Q_R(f)=(1+o_R(1))W_R.                                          \tag{7}
$$
带限情形最直接。Poisson 求和在主频胞上只有 $\widehat f(Rk)$ 一项，$S\ge R$ 时支撑条件继续成立。固定 Schwartz 窗的其余频胞项为 $O_N(R^{-N})$，在 $L^2(g)$ 中可略。主项在换元后用 $H(1/R)$ 作比较单位，低频比值由 (5)、(6) 上盖为常数乘 $1+|p|^{-2}$。其余频带由 Schwartz 尾及红外界略去。在使 $\widehat f$ 不为零的一小段固定频带上，(5) 给正的统一下盖。这样得到相对误差，且 $S\ge R$ 时至多取误差在整条尾上的上确界。

每个 $W_R$ 是常数项 $a/R^2$ 与正分量 $(|p|^2+u R^2)^{-1}$ 的固定加权积分。它单调非增，$R^2W_R$ 单调非减，(7) 给 (1)。按对 $W_R$ 的贡献取概率，设
$$
 y=\frac{u R^2}{|p|^2+u R^2},\qquad v=\frac1{1+3y}\in[1/4,1]
$$
在 $a/R^2$ 项取 $y=1$。于是
$$
 \frac{W_{\lambda R}}{W_R}
   =E_R\frac{1}{1+(\lambda^2-1)y}
   =E_R\frac{3v}{3v+(\lambda^2-1)(1-v)},\qquad
 E_R v=\frac{W_{2R}}{W_R}.                                         \tag{8}
$$
末个分式在 $\lambda\ge2$ 时关于 $v$ 凸，故有两端连弦上盖。$1\le\lambda\le2$ 时反向。连弦为 $1-\tfrac43(1-\lambda^{-2})(1-v)$，系数有界，带回 (7) 即得 (2)。

## 把严格余量分给一阶绝对矩

以下 $D=\partial_{\log R}$。令 $m=E_R y$、$v^*=W_{2R}/W_R$，则 $D\log W_R=-2m$，$0\le m\le1$。又 $Dy=2y(1-y)$，期望中的权导数为 $-2(y-m)$。由 (8) 得
$$
 0\le1-v^*\le3m,\qquad
 0\le v^*-1/4\le\tfrac34(1-m),\qquad
 |D v^*|\le C\min(m,1-m).
$$
最后一式只需 $E_R|y-m|\le2\min(m,1-m)$。令 $h(v)=(1-v)(v-1/4)$，则 $|h(v^*)|+|D h(v^*)|\le C\min(m,1-m)$。

记 $K_R=A_R(f)/\sqrt{Q_R(f)}\le1$，它关于 $\log R$ 局部 Lipschitz 且几乎处处 $|D K_R|\le C_f$。这是因为两种范数的增量均由移动测试之差的二范数控制，[铺盒上盖](absolute.md#格点输入与紧性)除以当前正窗给出一致常数。因此
$$
 W_R^*=W_R\exp\{\alpha h(v^*)K_R\}
$$
在 $|\alpha|\le\alpha_f$ 时满足
$$
 -2+m_0\le D\log W_R^*\le-m_0,
 \qquad m_0=\min(m,1-m).
$$
$W_R^*$ 非增，$R^2W_R^*$ 非减。(7) 又给 $R B_R=(1+o_R(1))W_R^*$，在首尾两处分别使用即得 (4)。没有把每一档的小误差跨无穷多档相加。

这给出跨任意相隔半径的单向限制。它没有给定两个内点尺度上 $K_R$ 自己的顺序，也未证明 $v_R$ 有极限。保留的两个端点幂次之间仍容许不同的尺度轨道。

## 固定一枚探针，统一给全部绝对磁化分配余量

现在固定一枚非零非负 Schwartz 探针 $p$。只对它取
$$
 Q_R=Q_R(p),\qquad v_R=2Q_{2R}/Q_R,\qquad
 h_R=(1-v_R)_+(v_R-1/4)_+.
$$
对任意非零实 Schwartz 窗 $f$，令
$$
 M_f=\sup_x(1+|x|)^5(|f(x)|+|x|\,|\nabla f(x)|),\qquad
 U_R(f)=\frac{A_R(f)}{M_f\sqrt{Q_R}},\qquad
 D_R(f)=Q_R\exp\{\alpha h_R U_R(f)\}.                               \tag{9}
$$
另设 $D_R(0)=Q_R$。下面 $\alpha$ 的阈值和所有 $o_R(1)$ 的上盖**对全部 $f$ 一致**，只依赖 $p$ 和所定余量比例。

任给 $0<\eta<1$，存在 $\alpha_p>0$ 使所有 $|\alpha|\le\eta\alpha_p$ 都满足
$$
 \boxed{\quad
 \left|\log\frac{D_S(f)Q_R}{D_R(f)Q_S}\right|
 \le\eta\min\left\{
        \log\frac{R Q_R}{S Q_S},\quad \log\frac{S^3 Q_S}{R^3 Q_R}
             \right\}+o_R(1),\qquad S\ge R .
 \quad}                                                           \tag{10}
$$
特别，$D_S(f)/D_R(f)$ 逐窗服从 (1) 的双边锐比较。$S$ 和 $f$ 都可在给出 $R$ 后再选。这里比较 $D_S,D_R$ 时使用同一窗。

事实上铺盒给 $|U_R(f)|+|D U_R(f)|\le C_p$，导数几乎处处成立。把 $K_R$ 换为 $U_R(f)$，对 $p$ 使用 (8) 及其后的导数界，得到
$$
 |D[h(v^*)U_R(f)]|\le C_p' \min(m,1-m).
$$
将两份上盖分别从 $R$ 积分到 $S$，右边给 $C_p'/2$ 乘 $\log(W_R/W_S)$ 与 $\log(S^2W_S/(R^2W_R))$ 中较小者。首尾两处由 (7) 恢复 $h_R,h_S$ 和 $Q_R,Q_S$，即得 (10)。

若要求在每个有限 $R$ 精确可逆，可将 $h_R$ 换成
$$
 h_R^+=h_R+\frac{Q_R(p)}{(R^{-3}\sum_x p(x/R))^2}.                \tag{11}
$$
对 $p$ 所需仅有一倍、二倍两个实尺度。这里取充分大 $R$，分母严格正。上式末项为对全正配置所测磁化平方的比，换磁场单位不变。由滑动红外界是 $O_p(R^{-1})$，不改 (10)。取 $\alpha\ne0$，用 $h^+$ 的版本有
$$
 \frac{A_R(f)}{A_R(p)}
 =\frac{M_f}{M_p}
   \frac{\log(D_R(f)/D_R(0))}{\log(D_R(p)/D_R(0))}.                \tag{12}
$$
不加 (11) 时，(12) 在 $1/4<v_R<1$ 的每个半径也精确成立。由此可逐点恢复每个 $A_R(f)$，只需再用已知 $Q_R,h_R^+$ 或 $Q_R,h_R$ 定标。

**全尾的逆向结论**　接入 [Ising I 的同一枚欧氏、反射正、分离四窗严格亏损的切线](https://github.com/ACACIA0047/research-release/blob/989d7b7bd5e78193fcdd4581ea7bd5ba724ba4d1/manuscript/three-dimensional-ising/non-gaussian-qft/v3/en/paper.tex#L39-L81) 后，无论选 $h_R$ 还是 $h_R^+$，只要 $\alpha$ 固定非零，对同一 $p$ 都有
$$
 \limsup_{R\to\infty} h_R>0,\qquad
 \mathrm C\ \Longleftrightarrow D_R(f)/D_R(0)\text{ 对每个 }f\in\mathcal P\cup\{p\}\text{ 收敛}.  \tag{13}
$$
这里 $\mathcal P$ 是所有非零紧支非负光滑窗。初始无需全尾余量有下界。右边若成立，$f=p$ 的对数比在有余量的子列上绝对值有正下界，因为 $A_R(p)/\sqrt{Q_R}\ge1/\sqrt3$。故其全尾极限非零，(12) 给所有相对绝对矩的收敛，接[绝对矩判据](absolute.md#判据)即得 C。必要性由 C 给出的换格距比例与混合矩收敛直接得到。

## 为什么同一枚非高斯切线留下两宽余量

下面证明 (13) 第一项。只在 Ising I 给出的那条序列上取极限，记场为 $X$。沿这条序列的 $v_R$ 趋于
$$
 v_X=2\,E X(2^{-3}p(\cdot/2))^2 / E X(p)^2 .
$$
按[二点旋转和频率正谱 (5)](curvature-shear.md#同一尺度上的两个球矩)，协方差的 Fourier 密度为 $a+\int (|k|^2+s)^{-1}\rho(ds)$，其中 $a\ge0$，$\rho$ 为正测度。对倍率 $b>0$，
$$
 b\, E X(b^{-3}p(\cdot/b))^2
 =\int |\widehat p(k)|^2
  \left[\frac{a}{b^2}+\int\frac{\rho(ds)}{|k|^2+b^2s}\right]d_*k.
$$
因此 $v_X=1/4$ 只可能是纯接触协方差，$v_X=1$ 只可能是纯库仑协方差。前者在分离四窗上每个 Wick 配对都为零，与四点非负及严格亏损矛盾。下面给出排除纯库仑的四点直接论证，避免把一枚子列的性质用在全部切线上。

### 库仑二点时，四点亏损在三角形外调和

假定 $K(x,y)=c/|x-y|$。记 $U=-\kappa_4$ 为四点亏损。由 Wick 上盖和 GKS 的两组乘积下界，在互异点上对任意排列有
$$
 0\le U(x_1,x_2,x_3,x_4)
   \le K(x_1,x_3)K(x_2,x_4)+K(x_1,x_4)K(x_2,x_3).               \tag{14}
$$
这里可先按分离的非负乘积窗测试，再在任意互离的四个小球内分别作非负卷积，得分布被右边局部可积密度控制，故有几乎处处定义的密度。固定三个互异点，它们的最小距离为 $d$，把第四点与这三点中最近的一点的配对从上盖省掉，得 $U\le C/d^2$。第四点去无穷远时上盖趋零。

对于第四点在前三点闭凸包之外的构形，取一张严格分离平面。可稍微转动平面，使另三点在法向投影上两两不同。缩小四个测试窗后，反射正性 (E2) 的三个测试槽有严格时间序。对单独一侧的 $-\Delta f$，反射范数为零，因为库仑二点在分离支撑间调和。由反射正性的 Cauchy 不等式，其与另外三个槽的乘积配对为零。平移与任意平面所需的旋转用同一个 $X$ 的欧氏对称。Wick 项同样为零。故 $\Delta_{x_4}U=0$ 于这片开集。用可数个小盒和测试稠密族，Fubini 后知对几乎处处的前三点，$U$ 在它们所张三角形之外有调和代表。(14) 给出的非负性、一致上盖及无穷远衰减均保留。四个变量可交换。

### 压扁三角形后用极小值原理

固定几乎处处的三个非共线点 $x_2,x_3,x_4$，令 $z$ 为直线 $x_2x_3$ 上越过线段一端的一个点。$z$ 在 $x_2,x_3,x_4$ 的闭三角形外。第一变量的调和代表在 $z$ 连续。

令 $x_1$ 在 $z$ 的 $\epsilon$ 邻域，三角形 $x_1,x_2,x_3$ 位于一条固定有限线段 $I$ 的 $\epsilon$ 管内，三点最小距离有正下界。对第四变量，在 $I$ 的 $2\epsilon$ 管外用势函数
$$
 P_\epsilon(y)=\frac{C_0}{\log(1/\epsilon)}\int_I\frac{d\ell(w)}{|y-w|}
$$
作上盖。管边界上由最近线段点起至少可沿一侧积分到固定正长度，故积分至少为 $c\log(1/\epsilon)$。取固定大 $C_0$ 后由 (14) 压住边界值。两者在管外调和且趋零，故由极大值原理 $U(x_1,x_2,x_3,y)\le P_\epsilon(y)$。在 $x_4$ 处这给 $O(1/\log(1/\epsilon))$。

最后一步不需要把密度直接限制到共线构形。可固定 $z=2x_2-x_3$ 和略长于 $[x_3,z]$ 的线段 $I$，只用可数个 $\epsilon\downarrow0$。由 Fubini，几乎处处的 $x_2,x_3,x_4$ 均允许在每个小球内选 $x_1\to z$ 使第四变量的上盖与第一变量的调和代表同时适用。故第一变量的非负调和代表在 $z$ 为零。三角形的外部连通，由强极小值原理，该代表处处为零。三角形本身无三维测度，故 $U$ 在互异构形上几乎处处为零。这与 Ising I 同列的分离四窗严格亏损矛盾。于是 $1/4<v_X<1$，证明 (13)。

## 同一个估计的范数形式

(9) 中的校正也可直接加到一个一次齐次的单位上。取固定 $\alpha>0$，在实 Schwartz 空间置
$$
 \mathcal N_R(f)=M_f\sqrt{Q_R}+\alpha h_R A_R(f).                   \tag{15}
$$
这是范数，因为 $M_f$ 是范数，第二项为非负倍的半范数。$h_R$ 亦可用 (11)。对任意 $0<\eta<1$，选仅依赖于 $p,\eta$ 的足够小 $\alpha$，则
$$
 \left|\log\frac{\mathcal N_S(f)^2 Q_R}{\mathcal N_R(f)^2 Q_S}\right|
 \le \eta\min\left\{\log\frac{RQ_R}{SQ_S},\log\frac{S^3Q_S}{R^3Q_R}\right\}
          +o_R(1)\qquad (S\ge R,\ f\ne0).                          \tag{16}
$$
在 (10) 的证明中，把 $\alpha h(v^*) U_R(f)$ 改为 $2\log(1+\alpha h(v^*)U_R(f))$ 即可，取导后只损失至多两倍。因此即使 $S/R$ 无上界，仍有
$$
 (1-o_R(1))(R/S)^{3/2}\le\frac{\mathcal N_S(f)}{\mathcal N_R(f)}
                    \le (1+o_R(1))(R/S)^{1/2}.                     \tag{17}
$$
若只在[同心正高斯混合](curvature-gaussian.md#只问一条轴上的瞬时斜率)上使用比较，可把 $M_f$ 换为保序的 $\sup_x(1+|x|)^5 |f(x)|$，仍有 (16)–(17) 且系数对全部混合统一。因为此锥上 $|x\cdot\nabla f(x)|\le C f(x/2)$，伸缩求导所需的半范数仍受控制。这时 (15) 还保留原始正窗的逐点序。

就 (15) 原来的 $M_f$ 而言，甚至可只给出 $\mathcal N_R(f)/\mathcal N_R(p)$ 的全表。取非负非零光滑紧支 $f_0$ 和固定平移 $f_1=\tau_y f_0$，使 $M_{f_1}\ne M_{f_0}$。格平移逼近 $y$ 及窗梯度上盖给
$$
 \frac{\mathcal N_R(f_1)-\mathcal N_R(f_0)}{\mathcal N_R(p)}
  = (M_{f_1}-M_{f_0})\frac{\sqrt{Q_R}}{\mathcal N_R(p)}+O_{f_0,y}(R^{-1}).
$$
故若全表比值收敛，则 $\sqrt{Q_R}/\mathcal N_R(p)$ 收敛到正数。扣掉已知的 $M_f$ 项后，以 (13) 的同一枚切线保证 $p$ 处余量有正极限，遂恢复全部 $A_R(f)/A_R(p)$。反向在 C 下各比值均收敛。这里的恢复使用 (13) 所列 Ising I 输入，(16)–(17) 本身不用。

这个范数专为跨尺度比较而设。若 (17) 左右两端都留有按 $\log(S/R)$ 增长的余量，它仍容许 $A_R(f)/A_R(p)$ 往返运动。
