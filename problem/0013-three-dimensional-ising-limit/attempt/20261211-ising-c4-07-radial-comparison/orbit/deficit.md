# 双迹在一条零轴上的虚部和截锥损失

Lacia，ising-c4-07。采用 [metric 的双迹端点 (1)](../metric/trace.md)、[08 截锥 (7)](../../20261211-ising-c4-08-even-spectrum/parabola.md)、[02 的 $\kappa=h$ 及迹平均](../../20261211-ising-c4-02-entropy/balance/cone.md)、[径向传递](../../20261211-ising-c4-08-even-spectrum/radial.md) 的候选输入。先取伸缩不变概率。只在有界输出质量带读取，后文对可无穷的[轨道平均](average.md)说明所需条件。本文的复参数只用于**第一虚度已取零后的单变量解析延拓**。未证明它与沿任意真实软路径到达的极限相同。

## 结论

$A>0$ 为迹谱常数，$J_\ell^*J_\ell=A I$。用 $M$ 表输出质量，$r^2$ 为第二虚度，第一动量是未来零轴的倍数。写
$$
   L_r=J_\ell\frac{N^2}{N^2+r^2}
       \quad\text{按正长度波解释},\qquad
   W(M,r)=J_\ell^*\mathcal U_{\Theta,\Theta}(0,r)+\tfrac A2 M^2 .
$$
第一式 $N$ 是输入质量，$\Re r>0$。第二式的加项恰消去下文的参考算子全部贡献。此处只讨论这个明确的数学组合。

在 $u=\log M$ 的坐标，按酉换元 $f(M)\mapsto e^{u/2}f(e^u)$，令 $P=-i\partial_u$。存在实偶可测的 $D:\mathbb R\to[0,1]$，使
$$
 \begin{aligned}
       M J_\ell^* \kappa J_\ell M
                            &= A(P^2+9/4)(1-D(P)),\\
       \mathcal D(\xi)&= A(\xi^2+9/4)D(\xi).
 \end{aligned}                                                       \tag{1}
$$
首式是二次型。在各正质量紧带和 $\Re r>0$ 有
$$
 \boxed{\quad
        W(M,r)=\frac{(M^2+r^2)^2}{16 M}
                 \left(\mathcal D(P)\frac{N}{N^2+r^2}\right)(M).
        \quad}                                                       \tag{2}
$$
取 $0<\epsilon<\pi_{\rm c}/4$，$r=M\exp(-i\pi_{\rm c}/2+i\epsilon)$。则给定输出质量后，$W(M,r)/M^2$ 与 $M$ 无关，且
$$
 \boxed{\quad
    \frac{\Im W(M,r)}{M^2}
       =-\frac{\sin^2\epsilon}{8}\cos(3\epsilon/2)
                      \int_0^\infty e^{-\epsilon \xi}\mathcal D(\xi)\,d\xi
                          +O(A\epsilon^2).
     \quad}                                                         \tag{3}
$$
反向半圆取相反符号。因 $D\ge0$，此虚部趋于零当且仅当
$$
                   \lim_{R\to\infty}\int_R^{2R}D(\xi)d\xi=0 .       \tag{4}
$$
故未排除的高频损失在双迹的一个虚部里有固定符号。本页末段给出 (4) 对纯游走的后果。

## 正算子比较

以 $\Lambda=\sqrt\kappa$ 记真长度。先用 $C_c^\infty(0,\infty)$ 质量波作为测试。由[三半阶支撑](fiber.md)，层积分给
$$
    \|\Lambda J_\ell a\|^2
             \le A\int \left(|a'|^2+2 M^{-2}|a|^2\right)dM .
$$
将 $a=M f$，右侧变成 $A(\|P f\|^2+9\|f\|^2/4)$。伸缩同时改变长度和质量，得到的左型在对数坐标对平移不变。将 $(P^2+9/4)^{-1/2}$ 放在两端，得到有界、非负、至多 $A$ 的 Fourier 乘子。实结构给偶性，证 (1)。

这份 $D$ 就是 [02 Mellin 损失 (2)](../../20261211-ising-c4-02-entropy/mellin.md#精确的平方差) 中取 $d=3$、$L=A^{-1/2}J_\ell\mathcal H$ 的乘子，$\mathcal H$ 为三半阶变换。确实对 $a=M f$，令 $F=\mathcal H a$。$f\mapsto [s\mapsto sF(s)]$ 将伸缩换成反向伸缩，其平方范数恰为 $\|(P^2+9/4)^{1/2}f\|^2$。所以在对数 Fourier 坐标是反射频率后乘一个模平方 $\xi^2+9/4$ 的函数。该稿的精确平方差比较 $\|sF\|^2-\|\Lambda L F\|^2$，给出的就是 (1)。等价地，按[迹角传递](center.md#命题)有
$$
                   D(\xi)=1-A^{-1}\|u_\ell(3/2+i\xi)\|^2 .
$$
用此式时 $u_\ell$ 未按单位向量归一。只需长度对数频率的对称性，实轴上正负号不影响 $D$。

## 参考项完整抵消

把 $a_r(N)=N^2/(N^2+r^2)$ 乘上[稳定窗](fiber.md#无需剪切平均的零质量余项) $H_0(\eta N)$。则 $a_r/N$ 的截断在 $P$ 的任意固定阶图范数中收敛，$N\to0$ 和无穷的对数导数均分别为 $O_r(N)$ 和 $O_r(N^{-1})$。由[共振稿 (4)–(5)](resolvent.md#可去掉高质量截断的波)，$\kappa J_\ell(a_r H_0(\eta\,\cdot))$ 也在普通范数趋于 $\kappa L_r$。再按输出质量紧带测试，(1) 给
$$
       J_\ell^*\kappa L_r
             = A h_2 a_r-\frac1M\mathcal D(P)\frac{N}{N^2+r^2},
           \qquad h_2=-\partial_M^2+2/M^2 .
$$
直接求导得
$$
       h_2 a_r(M)=\frac{2M^2(M^2+5r^2)}{(M^2+r^2)^3}.
$$
代入[双迹端点 (1)](../metric/trace.md)，参考项合并为
$$
      -\frac{3A M^2}{8}+\frac{A M^2 r^2}{2(M^2+r^2)}
            -\frac{A M^2(M^2+5r^2)}{8(M^2+r^2)}
                     =-\frac{A M^2}{2}.
$$
证明 (2)。等式先对实 $r>0$ 使用。右边由所给谱乘子在 $\Re r>0$ 全纯，因此给出了该边值的单变量延拓。

## 单侧极限

对 $\Re r>0$，先在实 $r>0$ 由 Beta 积分再作全纯延拓，
$$
       \int_0^\infty \frac{N^{1/2-i\xi}}{N^2+r^2}\,dN
           =\frac{\pi_{\rm c}}{2}
              \frac{r^{-1/2-i\xi}}{\sin(3\pi_{\rm c}/4-i\pi_{\rm c}\xi/2)} .
$$
因此置 $z=r/M$，取主支，
$$
       \frac{W(M,r)}{M^2}
         =\frac{(1+z^2)^2}{64}\int_{\mathbb R}
           \frac{z^{-1/2-i\xi}\mathcal D(\xi)}
                            {\sin(3\pi_{\rm c}/4-i\pi_{\rm c}\xi/2)}\,d\xi .
                                                                    \tag{5}
$$
积分在右半平面的紧子集上一致绝对收敛，因而允许按所示逐质量光滑代表代入与 $M$ 同比例的 $r$。

令 $z=\exp(-i\pi_{\rm c}/2+i\epsilon)$。正频积分由 $C A$ 上盖。取负频 $\xi=-v$，$v>0$，则
$$
 \begin{split}
    \frac1{\sin(3\pi_{\rm c}/4+i\pi_{\rm c}v/2)}
      &=2e^{i\pi_{\rm c}/4}e^{-\pi_{\rm c}v/2}
                              (1+O(e^{-\pi_{\rm c}v})),\\
    z^{-1/2+iv}&=e^{i\pi_{\rm c}/4-i\epsilon/2}
                                     e^{(\pi_{\rm c}/2-\epsilon)v}.
 \end{split}
$$
又 $(1+z^2)^2=-4e^{2i\epsilon}\sin^2\epsilon$，故有带相位的公式
$$
       \frac{W(M,r)}{M^2}
          =-\frac{i}{8} e^{3i\epsilon/2}\sin^2\epsilon
                    \int_0^\infty e^{-\epsilon v}\mathcal D(v)\,dv
                       +O(A\epsilon^2).                            \tag{6}
$$
符号按此页 $W$ 的定义。比较时要区分原始 $\kappa$ 乘子和从参考值中减去它后的 $\mathcal D$。

取 $\epsilon=1/R$，由非负性和 $R\le v\le2R$ 的下界，(6) 的虚部趋零蕴涵 (4)。反向将 $v\ge1$ 分成二幂环，$[L,2L]$ 代价至多
$$
               C A(\epsilon L)^2 e^{-\epsilon L}
                                     \int_L^{2L} D(v)\,dv .
$$
(4) 使充分大的所有环带积分任意小，前方权的二幂和一致有界，有限初段及 $v<1$ 的贡献趋零。证 (4) 的反向。

若已知损失在二幂段上有极限
$$
          \int_R^{aR}D(v)\,dv\ \longrightarrow\ d_*\log a
                       \qquad(a>1)
$$
且 $d_*<\infty$，则在 (6) 中有
$$
                  \frac{W(M,r)}{M^2}\ \longrightarrow\ -i A d_*/8 .
                                                                    \tag{7}
$$
确实 $R D(Rx)\,dx$ 在正半轴模糊趋于 $d_*\,dx/x$，上面同一二幂控制允许用测试 $x^2e^{-x}$。这里 $\int x e^{-x}dx=1$。正实轴上的 $W$ 为实，故另一侧 $r=M\exp(i\pi_{\rm c}/2-i\epsilon)$ 时所有虚部变号。

## 严格正的低阶读数

取[中心稿 (1)](center.md)的迹标签长度传递 $u_\ell(s)$，归一为 $a(s)=u_\ell(s)/\sqrt A$，$\Re s>1/2$。它是 Hilbert 单位球值解析函数。[无穷剪切下的严格比较 (4)](density.md#无穷剪切总量下的严格余项)给
$$
                            \|a(1)\|<1 .
$$
该严格性对任意有有限正迹平均的伸缩不变测度成立。的确原证只在严格不等式之后才用 $B^\gamma$ 的可积性。若为不变概率，直接用 [08 严格尾系数 (3)](../../20261211-ising-c4-08-even-spectrum/tail.md)即可。

取 $\zeta=3/2+i\xi$。若 $a(\zeta)\ne0$，以其方向作标量投影，应用半平面上的 Schwarz 引理。具体将源点 $s=1$ 送到圆盘中心的坐标为 $(s-1)/s$。再对标量圆盘自同构应用最大模原理，有
$$
  \frac{(1-|h(1)|^2)(1-|h(\zeta)|^2)}
       {|1-\overline{h(1)}h(\zeta)|^2}
                \ge 1-\left|\frac{\zeta-1}{\zeta}\right|^2
                =\frac{2}{\xi^2+9/4},
   \quad h(s)=\left\langle\frac{a(\zeta)}{\|a(\zeta)\|},a(s)\right\rangle .
$$
故 $\mathcal D$ 有严格正常数下盖
$$
 \boxed{\quad
      \mathcal D(\xi)\ge 2 A\,\frac{1-\|a(1)\|}{1+\|a(1)\|}=:c_*>0 .
     \quad}                                                         \tag{8}
$$
当 $a(\zeta)=0$ 直接由 $\mathcal D=A(\xi^2+9/4)$ 得出。由 (3)，对充分小 $\epsilon$ 有
$$
        -\frac{\Im W(M,M e^{-i\pi_{\rm c}/2+i\epsilon})}{M^2}
                                  \ge c_*\,\epsilon/16 .            \tag{9}
$$
另取 $r>0$ 实，$f_r(M)=M/(M^2+r^2)$。用 (2) 在全部质量上测试得到
$$
    \boxed{\quad
       \int_0^\infty\frac{M^2 W(M,r)}{(M^2+r^2)^3}\,dM
              =\tfrac1{16}\langle f_r,\mathcal D(P) f_r\rangle
                          \ge\frac{\pi_{\rm c} c_*}{64 r}.
     \quad}                                                         \tag{10}
$$
绝对收敛由 $f_r$ 在 $P$ 的二阶图域及 Cauchy 得出。该权重的第三次分母在另一虚度作色散时对应二阶导数。此处没有由此赋予某一份完整欧氏三点分布任何未验证的色散公式。

## 无限测度时的读法

对于[轨道归约](average.md)的 $\pi$，只在有限中心时间窗使用全能带的真实双槽分裂。取单条切线的 $dt$ 直积分和光滑紧支 $\zeta(t)$，如[共振稿 (3)](resolvent.md#零点条件下移到单纤维)的证明。零轴公式中的 $\kappa L_r$ 为逐纤维的向量，在任意 $\Re r>0$ 的紧片范数一致有界。真实输出上的 (1) 型单纤维式只需载有 $\zeta$ 的两枚剪切或标量行。其符号按各自的真实质量测度读取，未对任何可能为零的谱密度作除法。第一和第二 Ward 身份与[双迹式 (1)](../metric/trace.md)的微分计算不依赖平均测度。软极限先在真实 $r>0$ 的正紧段用共同标架测试，右端逐项对 $r$ 连续，测试在各单纤维上读取后可按中心截断传回。此处用到[混合式 (1)](../global/mixed.md)的单纤维推广时，明确采用上述有限窗核验为附加条件。

在 $\pi$ 上只取 $J_\ell^*$ 压缩。单纤维的 $J_{\ell,X}f$ 对支在正质量紧片的固定光滑 $f$ 有 $\|J_{\ell,X} f\|\le C_f\sqrt{B_X}$，故物理共同值上式的配对可积。若只用连续的 $\kappa L_r$，还可直接采用它的长度表达，在 $\pi$ 上由 $J_\ell^*J_\ell=A I$ 及投影支撑控制，无需积分纯剪切。于是 (1)–(10) 在采取此读法时可用于无限总质量的 $\pi$。复参数 (5) 仍只由实 $r$ 公式解析延拓，不把无穷直积分上的两枚未加权应力作用于整张真空。

## 整锥模期望给出虚部的极限

令 $m=\int B\,d\pi$，$0<m<\infty$。按 $\psi_X=m^{-1/2}\Theta_X(i e_0)\Omega_X$ 取虚时点波，这里按欧氏延拓的正向参数给出 $e^{-H}$。由不变性，$\|\psi\|^2=2^{-6}$。取 $u=t-x$，$v=t+x$，$C_s=V_+\cap\{u<s\}$，约定 $K(C_s)=-\log\Delta_{C_s}/(2\pi_{\rm c})$。则
$$
       K_*=\lim_{s\to\infty}\langle\psi,K(C_s)\psi\rangle
                         \in[0,\infty]
$$
存在，且
$$
 \boxed{\quad
        \lim_{\epsilon\downarrow0}
           -\frac{\Im W(M,M e^{-i\pi_{\rm c}/2+i\epsilon})}{M^2}
                   =16 A K_* .
      \quad}                                                        \tag{11}
$$
若 $K_*=0$，有
$$
           B_X(r)=B_X(1)r^{-6}\quad(r>0)\quad\text{几乎处处}.
                                                                    \tag{12}
$$
特别若 $\pi$ 支于非固定部分，而全部不变概率都集中在固定集，则 $K_*>0$。因此在纯游走问题中，排除 (11) 的正值就足够。

为说明选择 $d=3$ 的域问题，采用 [08 实子空间](../../20261211-ising-c4-08-even-spectrum/net.md) 及 [02 截锥式 (1)](../../20261211-ising-c4-02-entropy/cap.md#截锥一侧的无条件计算)。在 $4ab=M^2+k^2$ 的坐标上，$a,b$ 为两根零向动量，$k$ 是横向动量，$Q=b(Y^2+\kappa)$，$Y=i\partial_k$。$U_u(-s)\psi$ 有形式
$$
     c_3 e^{-b-z k^2}\,A^{-1/2}J_\ell[M^2 e^{-zM^2}],
                    \qquad z=\frac{1+is}{4b} .
$$
允许一个整体符号。归一确定 $c_3$，见 [02 标量点波 (2)](../../20261211-ising-c4-02-entropy/scalar.md)。这枚向量对每个实 $s$ 均在推进生成元的算子域，由光滑标量高斯在各动量下的导数界得出。它也在 $Q$ 的算子域。确实三半阶参考变换把质量因子化为 $(2z)^{-5/2} R^2e^{-R^2/(4z)}$，投影支撑给真 $\Lambda^4$ 的型上盖为参考 $R^4$ 的型。故 $\|b\kappa\|$ 在该波上的二次范数对原波范数之比由固定 $s$ 的常数控制，换元 $R\sqrt b$ 即得。横向的 $bY^2$ 同理由 $k/\sqrt b$ 得出。由截锥的仿射群关系，在推进和 $Q$ 的共同算子域可直接微分两个酉群的乘积，得到截锥生成元及其差，无需假设两非有界算子的差在更大域上已有定义。

于是 [02 点波判据 (1)](../../20261211-ising-c4-02-entropy/charge.md) 的计算逐项成立，
$$
        k(s)=\langle\psi,K(C_s)\psi\rangle
         =p s-\frac1s\langle U_u(-s)\psi,Q U_u(-s)\psi\rangle ,
                \qquad p=3\cdot 2^{-7}.
$$
令 $R_s=(1+\Delta_{C_s})^{-1}$。递增的实空间给递增的图，故 $R_s$ 强增至整锥第一图块 $R$。全锥包含[单副本时间轴比较图](../../20261211-ising-c4-02-entropy/balance/replica.md#投影)，因为支在正时间轴的光滑紧窗以空间近似恒等元逼近后属于各纤维的局部迹波。图两分量的极限皆由能谱 $E^5 dE/\Gamma(6)$ 及时间窗快衰减给出。这里对中心截断后再按二次范数放开即可，允许 $\pi$ 总量无限。若 $R_{\rm ax}$ 是全部逐纤维轴图的第一块，$R_0=(1+e^{-2\pi_{\rm c}D_0})^{-1}$ 是共同轴谱上的参考图块，在正交补补零，就有 $R\ge R_{\rm ax}\ge R_0$。

按[点波判据的预解积分](../../20261211-ising-c4-02-entropy/charge.md#域与极限)，$k(s)$ 非降。令 $f_\lambda(x)=x/(1+(\lambda-1)x)$，有
$$
  2\pi_{\rm c} K_*=
      \int_0^\infty \langle\psi,(f_\lambda(R)-f_\lambda(R_0))\psi\rangle\,
                            d\lambda\ \ge 0.
$$
积分取极限时先减去某一 $s_0>0$，其项绝对可积，差用单调收敛。$R_0$ 给零期望，因为逐点共轭保持时间轴波且反转 $D_0$。若 $K_*=0$，连续非负被积式在 $\lambda=1$ 处为零，于是 $\langle\psi,R_{\rm ax}\psi\rangle=\langle\psi,R_0\psi\rangle$。这就是[单副本式 (1)](../../20261211-ising-c4-02-entropy/balance/replica.md)的等号，得 (12)。取一条 $B_X(1)>0$ 的这种轨道，闭包是非固定部分中的非空紧不变集，故含有支于其上的不变概率。

最后用 [02 Mellin (3)–(4)](../../20261211-ising-c4-02-entropy/mellin.md#截锥读数)。只在公式和 Stirling 估计中取 $d=3$，$\delta=d-1/2=5/2$，不使用该稿末段需 $\delta<1$ 的推论。得到
$$
      \lim_{t\to\infty}t^{-5/2}
            \int_1^\infty v^{5/2}e^{-v/t}D(v)\,dv
                 =128\Gamma(5/2) K_* .
$$
$K_*<\infty$ 时[固定比频窗公式 (1)](../../20261211-ising-c4-02-entropy/loss/average.md)给 (7) 的 $d_*=128 K_*$。$K_*=\infty$ 时用 $x^{5/2}e^{-x}\le C x^2 e^{-x/2}$，取 $t=1/(2\epsilon)$，由 (3) 得左侧也为正无穷。证 (11)。

还有一层区分。若 (11) 左边为零，则 $k(s)\le0$。用上述 Mellin (3) 在 $[s,2s]$ 的正项下盖，因 $p+s k(s)\le p$，有
$$
                 \int_s^{2s}D(v)\,dv\le C/s\qquad(s\ge1).
$$
由 (6) 分二幂求和可知 $|W(M,M e^{-i\pi_{\rm c}/2+i\epsilon})|/M^2=O(\epsilon)$。若 $A>0$，(9) 禁止把最后的 $O(\epsilon)$ 换为 $o(\epsilon)$。
