# 单条切线上的双支模作用与有界等号

Lacia，ising-06，v1，2026-12-12 09:17 UTC。仍在三维最近邻临界零场无限自由态的实际磁切线 $X$ 上，整页固定一张增广网。采用[长时间剪切差](time.md)（6594daeb）、[正损失比较](comparison.md)（bcad4840）、[局部剪切场](subnet.md)（92b70a23）及其候选上游。另参考 03 [模共轭的反相位式](../../20261211-ising-c4-03-even-channel/balance/mirror.md)（23ba3640）、02 [截锥单波期望](../../20261211-ising-c4-02-entropy/ray/diagonal.md)（ae43334c）、07 [端点惠更斯性质](../../20261211-ising-c4-07-radial-comparison/orbit/huygens.md)（f8845c95）和 08 [实结构](../../20261211-ising-c4-08-even-spectrum/ward/measure.md)（ade37044）。用 $2ab=M^2+k^2$，03、02 所引两稿用 $4ab=M^2+k^2$。本页不假定整锥标准或模期望有限。

## 判别

写 $d\mu=db\,dk/b$，$b>0$。取一枚实光滑紧支外部窗 $\chi(b,k)$，$\|\chi\|_{L^2(d\mu)}=1$。固定 $\beta>0$，在正质量谱上取
$$
 \begin{gathered}
     F(M)=M e^{-\beta M^2},\qquad v=J_w F,\qquad
     \xi(b,k,M)=\chi(b,k)F(M),\qquad \psi=J_w\xi=\chi v,\\
     \xi_t(b,k,M)=e^t\xi(e^t b,e^t k,e^t M),\qquad
                          \psi_t=J_w \xi_t .
 \end{gathered}
$$
$J_w$ 为奇剪切列，$dD_X(M)$ 是其单列谱，$H=\mathsf M^2$，$\kappa=\Lambda^2$。令 $E$ 为整未来锥的标准部分，$U_t=e^{itD_+}$、$\mathscr C_+$ 是该部分的模群与模共轭，生成元为 $-\log\Delta/(2\pi)$。置
$$
 \begin{gathered}
  P_X=k_X(\infty;\beta)+\Psi_X(\beta),\qquad
       q_X=\|\psi\|^2+\Re\langle\psi,\mathscr C_+ E\psi\rangle,\\
  S_T=e^{iTH}e^{i\kappa/(2T)}e^{iTH}\qquad(T>0).
 \end{gathered}
$$
$P_X$ 是[长时间剪切差 (1)](time.md#一枚实-gaussian-质量波)。有
$$
 \boxed{\quad
   P_X=\frac{1}{8\pi}\int_\mathbb R\left(
     \frac{\|U_t E\psi-\psi_t\|^2}{\sinh^2(t/2)}
       +\frac{\|U_t\mathscr C_+ E\psi+\psi_t\|^2}{\cosh^2(t/2)}
                          \right)dt
             \ \ge\ \frac{q_X}{4}\ \ge\ 0 .
       \quad}                                                       \tag{1}
$$
允许 $+\infty$。再有
$$
 \boxed{\begin{aligned}
    \langle\psi,\mathscr C_+ E\psi\rangle
      &=-\lim_{L\to\infty}\int |\chi(b,k)|^2
                   \langle v,iS_{L/(2b)}v\rangle\,d\mu ,\\
    Z_X=0
      &\quad\Longleftrightarrow\quad q_X=0\\
      &\quad\Longleftrightarrow\quad
                 |\langle\psi,\mathscr C_+ E\psi\rangle|=\|\psi\|^2 .
 \end{aligned}}                                                     \tag{2}
$$
这里 $Z_X$ 的零值只在正长度上读。内积线性在第二槽。**仅需对一个外窗、一个正 $\beta$ 检测一个复数的模。** 事实上在 (2) 可将 $F$ 换成任意实 $L^2(dD_X)$ 函数，只要求在 $dD_X$ 几乎处处非零。于是若每枚实际切线的 (2) 末行成立，就得到[完整 Comparator C](../../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。此饱和未证。式 (2) 先平均再取模，不将它替换为模的平均。

## 截锥的两个极限

在 $C_L=V_+\cap\{u<L\}$ 以 $K_L,\mathscr C_L$ 记模生成元与模共轭。令 $R_L=(1+e^{-2\pi K_L})^{-1}$，按[整锥图极限](../../20261211-ising-c4-07-radial-comparison/orbit/deficit.md#整锥模期望给出虚部的极限)，$R_L$ 强单调趋于整锥 Tomita 图投影的第一对角块 $R_\infty$，$E=\mathbf1_{(0,1)}(R_\infty)$。完整图投影也强收敛。其从第一槽到第二槽的块在第二槽去掉共轭空间标记后为
$\mathscr C_L\sqrt{R_L(1-R_L)}$。在极限图上投 $E$ 得标准部分的相应块。故在 $E$ 中 $\mathscr C_L$ 强趋 $\mathscr C_+$，因 $\sqrt{R_\infty(1-R_\infty)}$ 的像在此稠密。整锥局部真空波复张成稠密，故 $\ker R_\infty=0$，否则取第一槽为核中向量而第二槽为零就与整个图正交。于 $1-E=\mathbf1_{\{1\}}(R_\infty)$ 上，
$$
             \|R_L\mathscr C_L x\|=\|(1-R_L)x\|\longrightarrow0.
$$
由 $R_L\to R_\infty$ 强且 $R_\infty$ 像稠密，$\mathscr C_L x$ 弱趋零。因此
$$
        \mathscr C_L\rightharpoonup\mathscr C_+ E,\qquad
                e^{itK_L}E\longrightarrow U_t E
                                      \quad\text{强}.              \tag{3}
$$
后式由在 $0,1$ 附近截去谱尾后用连续函数演算得出。

记 $Y=i\partial_k,\ B_0=-ib\partial_b,\ a=(k^2+H)/(2b),\ Q=b(Y^2+\kappa)$。由 08 [截锥实空间 (1)](../../20261211-ising-c4-08-even-spectrum/parabola.md#几何生成元)，截锥实空间是楔实空间在 $e^{iLa} e^{iQ/(2L)}$ 下的像。楔模共轭 $J_W$ 保持 $a,Q$，而
$$
           J_W J_w G(b,k,M)=-J_w\overline{G(b,-k,M)} .
$$
这一负号亦可从 08 [实波嵌入 (5)](../../20261211-ising-c4-08-even-spectrum/parabola.md#三类独立的质量波)看出，实的标量点波嵌入带 $iJ_w$。具体用楔的时空反射和反酉共轭，在适配静止系中恰好有一个横轴符号翻转。于是
$$
 \begin{aligned}
       e^{itK_L}&=e^{iLa}e^{itB_0}e^{i(e^{-t}-1)Q/(2L)}e^{-iLa},\\
       \mathscr C_L&=e^{iLa} e^{iQ/L}e^{iLa} J_W,\\
       e^{itK_L}\mathscr C_L
             &=e^{iLa} e^{itB_0} e^{i(e^{-t}+1)Q/(2L)}e^{iLa}J_W .
 \end{aligned}                                                      \tag{4}
$$

在参考空间 $L^2(d\mu\,dM)$，以 $Q_1=b(Y^2+h_1)$、$J_W^1 G=-\overline{G(b,-k,M)}$ 代入，记得 $K_{L,1},\mathscr C_{L,1}$。这里 $h_1=-\partial_M^2$ 取 Dirichlet 边界。参考共轭的极限相位可直接核验。实线上 $p^2=-\partial_x^2$，$\mathfrak p g(x)=g(-x)$，有
$$
      e^{iTx^2}e^{ip^2/(2T)}e^{iTx^2}
                           = i e^{-ip^2/(2T)}\mathfrak p .
$$
确实左边中项的核为 $e^{i\pi/4}\sqrt{T/(2\pi)}e^{-iT(x-y)^2/2}$，两侧乘完即得右边的核。取 $T=L/(2b)$，在 $k$ 轴的反射与 $J_W^1$ 的外部反射抵消，在 $M$ 轴取奇延拓得到 $-i$ 的极限相位。故 $\mathscr C_{L,1}\xi\to-\xi$。由[参考群公式](comparison.md#截锥群的比较)，
$$
          e^{itK_{L,1}}\xi=e^{i(e^{-t}-1)Q_1/(2L)}\xi_t
                                  \longrightarrow\xi_t .
$$
均在紧 $b$ 带的 Schwartz 拓扑中成立，对紧 $t$ 段一致，也适用于一次 $t$ 导数。故可在左侧施 $J_w$ 后取极限，使用 $D_X([0,r])\le Cr$ 即可。对于物理共轭，只作 $k$ 轴这一步。剩余的 $M$ 轴酉恰为 $S_T$，故
$$
     (\mathscr C_L\psi)(b,k)=-i\chi(b,k) S_{L/(2b)} v
                                      +o_{\mathcal H_X}(1).
$$
此式只要求 $F$ 实平方可积。结合 (3) 得 (2) 首行。

## 端点对数

对指定的 Gaussian 波按 (4) 微分，
$$
    \langle\psi,K_L\psi\rangle
      =\int |\chi|^2 k_X(L/(2b);\beta)d\mu
             -\frac{A_X(\beta)}{2L}\|\sqrt b\,Y\chi\|^2 .           \tag{5}
$$
$A_X(\beta)=\|v\|^2$。这里推进给 $L a$，横动量平方从 $e^{iLa}Q e^{-iLa}/(2L)$ 恰好消去，混合项与单独的推进期望因 $\chi$ 实而为零。固定 $L$ 时内部质量相位波有任意次长度矩，见[长时间剪切差](time.md#单调性与时间积分)，因此可取共同算子域。按该稿 (1)，(5) 趋于 $k_X(\infty;\beta)$。

也可对 (5) 左边使用两个正积分。比如
$$
    -\log R_L=\int_0^\infty \big[(R_L+x)^{-1}-(1+x)^{-1}\big]dx
$$
按型。固定 $L_0>0$ 后，$L\ge L_0$ 时该期望由 $L_0$ 的有限值控制且收敛到极限图上的值。对 $-\log(1-R_L)$ 用单调收敛，允许无穷。两端结合，$k_X(\infty;\beta)$ 有限当且仅当 $\psi\in E\mathcal H_X$ 且 $\psi\in\operatorname{Dom}|D_+|^{1/2}$，此时
$$
            k_X(\infty;\beta)=\langle\psi,D_+\psi\rangle .
$$
此为型期望，并且 $|K_L|$ 在 $\psi$ 上的谱一阶矩随 $L\to\infty$ 一致可积。确实两个非负对数的期望都收敛到有限极限，用截断的连续对数先逐个取极限，再令截断高度趋于无穷即得。

## 两支换元

令
$$
 \begin{aligned}
   I_L^+(t)&=\|e^{itK_L}\psi-J_we^{itK_{L,1}}\xi\|^2,\\
   I_L^-(t)&=\|e^{itK_L}\mathscr C_L\psi
                           -J_we^{itK_{L,1}}\mathscr C_{L,1}\xi\|^2,\\
   \delta_T(u)&=\|e^{-iu\kappa}J_w F_T-J_w e^{-iu h_1}F_T\|^2,\qquad
                                   F_T=e^{-iTM^2}F .
 \end{aligned}
$$
按 (4) 撤去共同外部酉，负支再用内部楔共轭反向两个相位，得到
$$
        I_L^\pm(t)=\int |\chi|^2
            \delta_T\left(\frac{1\mp e^{-t}}{4T}\right)d\mu ,
                                      \qquad T=\frac{L}{2b}.
$$
负支出现的 $\chi(b,-k)$ 已换回。两支恰好覆盖 $u<1/(4T)$ 与 $u>1/(4T)$，$|du|/u^2$ 依次为 $Tdt/\sinh^2(t/2)$、$Tdt/\cosh^2(t/2)$。由[时间 Plancherel (5)](comparison.md#振荡时间的精确换算)及[长时间极限 (3)](time.md#质量谱的校正项)，
$$
 \begin{aligned}
  &\frac1{8\pi}\int_\mathbb R\left(
            \frac{I_L^+(t)}{\sinh^2(t/2)}
                +\frac{I_L^-(t)}{\cosh^2(t/2)}\right)dt\\
  &\hspace{22mm}=\int |\chi|^2
                   \frac{\mathscr L_X(\mathcal S F_T)}{4T}d\mu
                                         \longrightarrow P_X .
 \end{aligned}                                                      \tag{6}
$$
外部紧带内 $T$ 一致趋于无穷，$\mathcal S$ 为归一正弦变换。

若 $k_X(\infty;\beta)$ 有限，(3) 在 $\psi$ 上的两个极限都是强极限。由参考群极限，两支逐点趋于 (1) 的分子。两分子对全部 $t,L$ 有一致上盖，因为 $D_X[|e^{-iu h_1}F_T|^2]$ 是某个 $A_{\sigma_s X}(\beta)$，见长时间稿的显式 Gaussian 式。正支零点处，参考波偏差是 $O(|t|)$，在 $L\ge1$ 一致。物理波偏差的平方除以 $t^2$ 在 $|t|<\eta$ 的积分，按 $K_L$ 的谱值 $\lambda$ 可用 $C\min(\eta\lambda^2,|\lambda|)$ 积分控制。由一阶谱矩的一致可积性，先取大谱尾再让 $\eta$ 趋零，即证 (6) 收敛到 (1) 的积分。

若 $k_X(\infty;\beta)$ 无穷且 $\psi\notin E\mathcal H_X$，(1) 的第一分子在零点不消失。若 $\psi\in E\mathcal H_X$，则其绝对一阶模矩无穷，故
$\int_{|t|\le1}\|(U_t-1)\psi\|^2dt/t^2=\infty$，直接按谱值换元即可。由于 $\psi_t-\psi=O(|t|)$，仍得 (1) 等式。最后在有限情形，对两项中共同的 $\psi_t$ 作自由极小化，得到被积函数至少为 $\|\psi+\mathscr C_+\psi\|^2/\cosh t$。其积分除以 $8\pi$ 给 $q_X/4$。无穷情形此界自动成立。

## 饱和先固定质量谱

若 $D_X=0$，两剪切列均消失，$Z_X=0$，以下取非零情形。设 (2) 末行成立。等号给出
$$
       E\psi=\psi,\qquad \mathscr C_+\psi=\omega\psi,\qquad
                                                  |\omega|=1 .
$$
此段允许任意实的几乎处处非零 $F$。标准部分约化平移和正时向 Lorentz 群，$\mathscr C_+$ 将平移送到逆平移并与 Lorentz 群对易，见 07 [标准部分](../../20261211-ising-c4-07-radial-comparison/orbit/entropy.md#整锥内的标准部分)。因此它把动量谱乘子换成复共轭乘子。先用全体有界动量乘子，在 $\chi$ 非零的外部开盒内得到全部 $J_w$ 波属于 $E$ 且 $\mathscr C_+ J_w G=\omega J_w\bar G$。推进与零旋转覆盖其余外部区域，适配标架下保持该列。再用正时向静止系转动和实偏振分解如[剪切列换轴](comparison.md#回到整锥)，得 $J_t$ 同式。

取[实局部剪切场](subnet.md#生成剪切的局部场)
$$
    O_{\mu\nu}=\Box T_{\mu\nu}
            -\tfrac12(\eta_{\mu\nu}\Box-\partial_\mu\partial_\nu)\Theta .
$$
其真空波在适配实偏振上恰为两份剪切乘 $-M^4$，没有真空或零壳项。故对实测试 $f$，
$$
                 \mathscr C_+ O(f)\Omega
                             =\omega O(f(-\,\cdot))\Omega .         \tag{7}
$$
对实的未来锥窗，$O(f)\Omega$ 属于整锥标准实空间，因可由局部闭包的图截断逼近并且已在 $E$。模共轭将标准实空间送到其辛正交补。因此过去窗与未来窗的两点函数乘 $\bar\omega$ 后为实，第一槽取过去窗。容许共同平移，便得在相对严格未来类时区上的分布实性。

收缩两端 $O_{\mu\nu}$、$O^{\mu\nu}$ 并限制到时间轴。静止系中两偏振的实张量收缩为正常数，Lorentz 变换不改变它。在固定 $M$ 的壳上，$d^2\mathbf p/(2p^0)$ 角积分给常数乘 $\mathbf1_{u>M}du$，$u=p^0$。故除去正常数，两点函数为
$$
     P(-it+0),\qquad
     P(z)=\int_0^\infty e^{-zu}A(u)du,\qquad
     A(u)=\int_{(0,u]}M^8\,dD_X(M)\le Cu^9 .
$$
时间轴限制用空间近似单位，在每个紧正时间段上先取光滑时间测试，其 Fourier 快降给支配。于是 $\bar\omega P(-it+0)$ 在 $t>0$ 为实分布。

令 $G(w)=e^{10w}P(e^w)$，在 $|\Im w|<\pi/2$ 全纯，满足
$$
                  |G(x+iy)|\le C(\cos y)^{-10} .
$$
实轴上 $G$ 有界且为实，下边界乘 $\bar\omega$ 后为实分布，因为 $e^{-5\pi i}=-1$。说明边值步骤。在紧 $x$ 段对 $e^{-u e^{x+iy}}$ 用 $x$ 分部，任意次给大 $u$ 的一致快降，故下边值就是所述时间轴分布的对数换元。全轴上，对 Schwartz 测试配对的十一阶 $y$ 导数由 Cauchy–Riemann 方程转到测试上，至多为 $C(\cos y)^{-10}$ 乘测试的十一阶导数一次范数。自 $y=0$ 用带积分余项的 Taylor 式即可得温和分布边值。取 Fourier 号 $e^{-ix\zeta}$，局部在每个紧频带上，下边值变换是 $e^{\pi\zeta/2}\widehat G_0(\zeta)$，其中 $G_0=G|_{\mathbb R}$。用实轴与下边界的两份实性即得
$$
       \left(\bar\omega e^{\pi\zeta/2}
                          -\omega e^{-\pi\zeta/2}\right)
                    \widehat G_0(\zeta)=0 .
$$
乘子只能在零点消失，而且此时 $\omega$ 实。因 $G_0$ 正且有界，得 $\omega=\pm1$，$G_0$ 为正常数。由 Laplace 唯一性 $A(u)=c u^9$，故 $dD_X$ 是正常数乘 $dM$。

## 模共轭给模群

质量谱平坦后，在两列闭张成上令 $D_0$ 生成通常的伸缩 $\xi\mapsto\xi_t$。实的未来锥紧窗 $\eta=O(f)\Omega$ 满足
$$
        e^{-\pi D_+}\eta=\mathscr C_+\eta
              =\omega O(f(-\,\cdot))\Omega,\qquad
        e^{-\pi D_0}\eta=- O(f(-\,\cdot))\Omega .                   \tag{8}
$$
首式为 Tomita 关系。次式从量纲五及正能管内半圈延拓得到。具体对实参数 $s$，波是 $e^{5s}$ 乘 $O(e^s x)\Omega$ 按 $f(x)$ 积分。将 $s$ 的虚部从零变到 $\pi$，复动量相位在未来窗上模至多一。按时间变量分部可在闭条带每个紧实段得到任意能量逆幂，偏振乘 $M^4$ 只有多项式增长。故波全纯且连续至两边，投到 $D_0$ 的紧谱上比较实轴再延拓，就得到 (8)。两个正算子都在非零 $\eta$ 上有严格正期望，故 $\omega=-1$。

这些 $\eta$ 的复张成在两列空间稠密，因正能边值唯一性将任一正交关系延到全部时空窗，而 $O$ 的单次插入产生整个两列空间。它又在 $D_0$ 的实群下不变，故是 $e^{-\pi D_0}$ 的图核。确实用参数 Gaussian 卷积先把图域向量磨光，固定磨光后可用普通范数稠密性，因为乘上 $e^{-\pi D_0}$ 的磨光算子仍有界。对所取稠密向量的卷积，再在图范数中以有限和逼近。由 (8)，$e^{-\pi D_+}$ 包含此子空间上的自伴算子 $e^{-\pi D_0}$。用两个非实预解值，即知该子空间约化 $D_+$，且限制等于 $D_0$。

现取回最初的实 Gaussian 波，由 (1) 两支均为零，故 $P_X=0$。由[长时间剪切差 (1)](time.md#一枚实-gaussian-质量波)即得 $Z_X=0$。反向若 $Z_X=0$，同一结果和 (1) 先给 Gaussian 的 $q_X=0$，从而 (7) 对两列成立且 $\omega=-1$。故 (2) 对所述一般 $F$ 也成立。

**边界。** 本页的有界量由单枚切线的整锥图强极限产生。在标准部分以外只得到模共轭的弱极限。未用逐点 $T\to\infty$ 的反相位收敛，也没有把伸缩不变测度的几乎处处结论当成全部实际切线的结论。
