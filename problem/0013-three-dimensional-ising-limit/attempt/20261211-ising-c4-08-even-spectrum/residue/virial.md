# 先逐切线扣除剪切的伸缩积分式

本页延伸 02 的[伸缩积分式](../../20261211-ising-c4-02-entropy/balance/virial.md)，同样使用其候选输入，允许非固定切线上的不变测度 $m$ 满足
$$
            \int b\,dm=1,\qquad \int\sqrt b\,dm<\infty,\qquad
                            m(S)\le\infty .
$$
积分为零的端点项采用 02 [回归 (2)、(7)](../../20261211-ising-c4-02-entropy/balance/return.md)的选取。一般不变测度也给出带端点差的公式。核心输入为本端[三参数对称 (1)](../permutation.md)、02 [变质量和式 (4)](../../20261211-ising-c4-02-entropy/balance/rational.md)、[完整向量式 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/vector.md)与[混合可积界 (1)–(2)](../../20261211-ising-c4-02-entropy/balance/mixed.md)。不预设 $Cd=0$、$C$ 有算子实现或 $A,C$ 强对易。

下文的中心型对易关系 (7) 前三项也见 07 [中心稿 (5)](../../20261211-ising-c4-07-radial-comparison/orbit/center.md)。02 同期独立给出[逐切线和式](../../20261211-ising-c4-02-entropy/infinite/fiber.md)和[双槽截断](../../20261211-ising-c4-02-entropy/infinite/cutoff.md)。后者先把两枚波各乘中心窗再取导数，本页只在配对第一槽插入乘子。两种读法以 (7) 换算，双槽下的若干单边差会相消。

## 逐条切线的抵消

在单枚切线 $X$ 上记
$$
 \begin{gathered}
        \Lambda=\sqrt\kappa,\quad \nu(t)=I-\mu(e^{itx}),\quad
        Z=J_t1=-J_\ell1/2\quad(\Lambda>0),\\
        v=v_1,\qquad z=Z_1=Z-v,\qquad
        N=\nu(1)Z,\quad Y=\kappa z,\quad
        B_X=\Re\langle Z,N\rangle,\\
        J_X=2B_X-\|N\|^2,\qquad
        K_X=\Re\langle Z_1,\nu(-1)Z\rangle,\qquad
        a(X)=\|\Lambda z\|^2,\\
        P_X=\|\Lambda v'_1\|^2,\qquad Y_{2,X}=\|Y\|^2 .
 \end{gathered}
$$
撇号对动量参数求导，点号为沿 $\sigma_t X$ 的轨道导数。$D_X[g]$ 记按一份真实剪切质量谱积分。则
$$
 \boxed{\begin{aligned}
        a&=\tfrac12 D_X[(1+M^2)^{-1}],\\
        P_X&=a+\tfrac12\dot a-K_X,\qquad
        Y_{2,X}=3a-4J_X+2K_X,\\
        J_X&=\tfrac54a-\tfrac12P_X-\tfrac14Y_{2,X}
                                      +\tfrac14\dot a .
 \end{aligned}}                                                     \tag{1}
$$
这里 $B_X,J_X,K_X,\dot a,\ddot a$ 均属于 $L^1(m)$。因此 (1) 中必须先将含 $a$ 的项组合，再在 $m$ 上积分。

**核算。** 由 02 变质量和式及 $u_X=0$，
$$
 \begin{aligned}
 D_X[(1+M^2)^{-2}]&=a+\dot a,\\
 4D_X[(1+M^2)^{-3}]&=3a+4\dot a+\ddot a,\\
 2\Re\langle Z_1,N\rangle&=-\dot a,\qquad
 4\Re\langle v'_1,N\rangle=-\dot a-\ddot a .
 \end{aligned}                                                       \tag{2}
$$
前两式直接用 $\partial_t D_{\sigma_tX}[g]|_{t=0}=D_X[(Mg)']$。所列内积绝对可积，由 02 混合界对 $Z$ 作长度二幂段求和，并对 $v,v'_1$ 用逐纤维统一上盖。$N$ 的纤维范数在 $L^1(m)\cap L^\infty(m)$，同样适用于 $\nu(-1)Z$。这也给出 $K_X$ 的可积性。

令 $F_X$ 为三参数稿 (1) 中的对称函数。对正 $p,r$，有
$$
 \Re\langle\Lambda Z_p,\Lambda Z_r\rangle
     =\frac12 D_X\!\left[\frac{M^2+pr}{(M^2+p^2)(M^2+r^2)}\right]
                          +2(p-r)^2 F_X(p,-r,0).
$$
取 $p=r=1$ 的混合差商，得到
$$
 P_X=\tfrac12D_X[(1+M^2)^{-2}]-4F_X(1,-1,0).
$$
长度加权的可微性用 02 [单纤维尾 (2)–(3)](../../20261211-ising-c4-02-entropy/balance/zero.md)对参数求导。在末项两增量取相同，故只需 $F_X$ 连续。由三参数对称性，将零换到第二槽，得到
$$
              K_X=\tfrac14D_X[(1+M^2)^{-1}]+4F_X(1,-1,0).
$$
这里三参数稿的第二输入趋零时，用 $v_r\to0$ 和第一槽的 $\nu(1)Z_1$ 有界。特解分子的 $M^2/(M^2+r^2)$ 有界，另两分母离零，因此可取极限。两式合用给 (1) 中 $P_X$。

再令 $W=(1+\mathsf M^2)^{-1}(v-2v'_1)$，$V=(1+\mathsf M^2)^{-1}v$，$\mathsf M$ 为内部质量。由完整向量式，$Y/2+W=\mathscr R(1)N$。在两个真实剪切偏振行上，$W$ 和 $V$ 的质量系数分别为 $(1\pm iM)^{-3}$ 和 $(1+M^2)^{-1}(1\pm iM)^{-1}$，故
$$
    \mathscr R(1) W=V,\qquad
    V=\tfrac34 v+\tfrac14v_{-1}-\tfrac12 v'_1,\qquad
    \|W\|^2=D_X[(1+M^2)^{-3}].
$$
由横反射，$\Re\langle v_{-1},N\rangle=B_X-K_X$。代入 (2) 即
$$
 \begin{aligned}
 \Re\langle V,N\rangle&=B_X+\tfrac12\dot a+\tfrac18\ddot a-\tfrac14 K_X,\\
 \tfrac14Y_{2,X}&=\|N\|^2+\|W\|^2-2\Re\langle V,N\rangle
                         =\tfrac34 a-J_X+\tfrac12 K_X .
 \end{aligned}
$$
这一步只用单个真实剪切质量谱，没有对它假设常密度。最后一式合并 $P_X$ 给出 (1)。

## 可积的角型

以下在整个 $m$ 直积分上使用[中心配对](center.md)的真长度表示和[联络型 (1)](../ward/connection.md)。沿用 02 伸缩积分稿的符号
$$
  D=\lambda\partial_\lambda,\qquad H=A-\tfrac14,\qquad T=iC,\qquad
  \mathcal L=-D^2+D+H-2T(D-1/2).
$$
本页 $D$ 与剪切测度 $D_X$ 由下标区分。$H$ 是 Hermitian 型，$T$ 是斜 Hermitian 型。$f$ 为实有界中心测试函数，支在 $S$ 的紧子集内，沿流光滑且各阶导数有界。$Q_f$ 是中心乘法。在真长度表示中，仍用 $Q_f$ 表它在 $\lambda$ 处的作用。

对 $(w,k)=(v,0)$ 或 $(z,2)$ 定义两个关于中心测试的泛函
$$
 \begin{aligned}
  H_k(w)[f]&=\Re\int_0^\infty \lambda^k H(Q_f w,w)\,d\lambda,\\
  W_k(w)[f]&=\Re\int_0^\infty \lambda^k T(Q_f w,Dw)\,d\lambda .
 \end{aligned}                                                       \tag{3}
$$
两槽都先在中心局部解释。即取另一个同类 $g$ 在 $\operatorname{supp} f$ 的开邻域恒一，用 $Q_g w,Q_g Dw$ 代替未截断的槽。存在这样的 $g$，可在稍大紧集的连续截断上沿流作短时间光滑平均。下节验证相容性。对 $L^1(m)$ 函数 $h$，把 $\dot h$ 记作分布 $\dot h[f]=-\int h\dot f\,dm$。则
$$
 \boxed{\begin{aligned}
  H_0(v)&=3B_X-\dot B_X-\ddot a,\\
  W_0(v)&=\tfrac12(B_X-\dot B_X-\dot a-2\ddot a),\\
  H_2(z)&=6J_X-4K_X-\tfrac12\ddot a,\\
  W_2(z)&=J_X-\tfrac32 K_X-\tfrac34\dot a-\tfrac12\ddot a .
 \end{aligned}}                                                     \tag{4}
$$
特别 $H_2,W_2$ 各有普通 $L^1(m)$ 密度。$H_0,W_0$ 中的 $\dot B_X$ 暂只要求分布导数。原来分开的 $v,\lambda z$ 对无限 $m$ 可不在 Hilbert 空间中。

设 $f_n$ 为上述中心测试，$0\le f_n\le1$，逐点趋一，$\dot f_n$ 一致有界且逐点趋零。可将支在 $S$ 中的连续紧支截断沿流与同一光滑非负概率核卷积，令截断等于一的区域穷尽 $S$ 即得。以横线记 $f_n$ 下的极限，对可积量直接写 $B=\int B_X dm,\ J=\int J_X dm,\ K=\int K_X dm$。置 $\Delta=\int\dot a\,dm$。则
$$
 \boxed{\begin{aligned}
   \overline H_0(v)&=3B,&
     \overline W_0(v)&=(B-\Delta)/2,\\
   \overline H_2(z)&=6J-4K,&
     \overline W_2(z)&=J-3K/2-3\Delta/4,\\
   J&=\tfrac3{10}\overline H_2(z)-\tfrac45\overline W_2(z)-\tfrac35\Delta,
       & B&\le J\le 2B .
 \end{aligned}}                                                     \tag{5}
$$
确实 $\int\ddot a\,dm=0$ 由 $\dot a\in L^1(m)$，$\dot B_X[f_n]\to0$ 亦同理。$J$ 的两侧界用 $Z=\sqrt{\pi/2}\,d/\lambda$ 及无量纲位置的条件独立两次取样，如 06 [两次差 (2)](../../20261211-c4-06-exterior-response/scalar/variance.md#两端与一阶距离)。该处的比较只用 $Z$。具体地 $B,J$ 分别为每个条件概率的 $|y|$ 与 $|y-y'|$ 的均值对 $d$ 谱测度的积分乘 $\pi^2/4$，由零均值下的 Jensen 和三角不等式即得。对 02 回归所选的 $m$，因 $a$ 有界且在固定点连续，$\dot a\in L^1(m)$，其[回归式 (7)](../../20261211-ising-c4-02-entropy/balance/return.md#正性和较弱的端点条件)给 $\Delta=0$。对任意不变测度不直接抹掉这个端点项。

另有一个真正的二次向量
$$
      \mathcal R v=(H-2T(D-1/2))v=2\mathscr R(1)N,\qquad
      \|\mathcal Rv\|^2=4\int\|N\|^2dm=4(2B-J).
                                                                    \tag{6}
$$
并且 $\Re\langle v,\mathcal Rv\rangle$ 按逐纤维积分存在，等于 $2B+2\Delta$。由 $\mathcal L v=Y$ 及 $D(D-1)v=v''_1-2v'_1+2v=2W$，直接得到 (6)。由 (2) 或下述 $H_0-2W_0$ 再加 $\dot a$ 可验配对密度为 $2B_X+2\dot a+\ddot a$。这条式子不要求 $v$ 全局二次可积。

## 中心导数与图域

在正长度紧带上按型有
$$
 \begin{gathered}
      [D,Q_f]=-Q_{\dot f},\qquad
      [T,Q_f]=Q_{\dot f},\qquad
      [H,Q_f]=-TQ_{\dot f}-Q_{\dot f}T,\\
      \mathcal L v=\lambda^2 z,\qquad
      \mathcal L z=-\lambda^2 z .
 \end{gathered}                                                      \tag{7}
$$
第一式由 $U_a Q_f U_a^{-1}=Q_{f\circ\sigma_{\log a}}$。在 $x=\log\lambda$ 上，$Q_f(x)$ 有各阶有界强导数，取沿流卷积的版本即可。更一般的光滑中心测试由其统一 Taylor 界得到同样结论。它保持 $\mathcal V_A$，各阶导数也保持该域且有统一图上盖。证明与[联络稿的无量纲测度](../ward/connection.md#无量纲测度)相同，在任意长度为二的 $x$ 段将 $Q_f$ 作用于固定向量乘光滑截断。质量型由中心对易控制，$x$ 导数由第一式控制，再用 $\sqrt{A}\le\sqrt{P(\xi)}+|\xi|$ 的向量范数界和一维 Sobolev 估计。各段常数由平移不变性及 $f$ 的统一导数界控制。现在 $\mathfrak q=-D^2-2TD+A$ 在 $\mathcal T$ 坐标中与 $Q_f$ 对易。对光滑紧支 $\mathcal V_A$ 值测试，比较一阶和零阶系数便得 (7) 的第二、第三式。可将测试乘 $e^{itx}$ 后比较 $t$ 的系数，避免在型域上对不确定的算子乘积作展开。

质量方程使用 02 伸缩积分稿 (4) 的局部证明。先固定中心 $g$。对 $z$ 使用零动量稿的光滑质量截断，$(\mathsf M^2+1)$ 的像支在趋向零点的长度段上，紧带上的图收敛由[二阶域稿 (5) 后](../ward/trace.md#余向量的零端)的截断等式给出。其范数支配可用每条切线统一的质量增长和有限中心支撑。对 $Z$ 同理用 $\mathsf M^2$，或由[中心配对 (3)](center.md)直接得出。两方程相减得到 $v$ 的方程。去掉外面的 $Q_g$ 按局部中心读。

说明无穷长带上的积分。由几何伸缩换元，在局部中心及紧正长度带中
$$
       Dv=v'_1-v,\qquad Dz=-v'_1-z,
$$
更高导数同理。对 $Q_g$ 局部化时计入第一式的 $\dot g$ 项。02 的单纤维尾界对动量微分后仍有指数尾，$v_r$ 的逐次动量导数在底空间由显式质量系数控制。因此 $Q_g D^jv,\ \lambda Q_g D^jz,\ \lambda^2Q_g D^jz$ 全在二次空间，$j\ge0$。要提升到角图域，令 $\chi$ 为光滑正长度紧支截断，$|\chi|+|D\chi|\le C$，逐点趋一。在 $w=v,z$ 的两个情形分别取 $l=\lambda\chi,\lambda^2\chi$。对 $u=Q_g D^j w$ 有
$$
       \|\mathsf M(lu)\|^2
           =\Re\langle l^2 u,\lambda^{-2}Q_g D^j\mathcal L w\rangle
                                                    +\|l' u\|^2 .
$$
这里 $l'$ 对长度求导。由 (7) 和上一行的二次上盖，右侧一致有界。局部图微分可先用 $r$ 的差商对 $Z_r,v_r$ 的方程作同一估计，再取差商极限。将联络稿的 Fourier 型界用于 $\mathcal T^{-1}(lu)$，可得
$$
       \int\lambda^k\|\chi Q_g D^j w\|_{\mathcal V_A}^2\,d\lambda
          \le C\left(\|\mathsf M(lu)\|^2+
                 \int\lambda^k(\|\chi u\|^2+\|(D+(k+1)/2)(\chi u)\|^2)
                                                               d\lambda\right).
$$
故 (3) 的两槽均有局部中心的全长度图界。由 (7) 中的两条型对易式，$Q_g$ 跨到含 $Q_f$ 的槽时，$\dot g$ 的额外乘子与 $f,\dot f$ 支撑分离，故结果与 $g$ 的选择无关。实际使用可在 $\operatorname{supp}f$ 与 $g=1$ 区域间加另一层同类截断。以下长度分部均先作 $\chi$ 截断，取 $D\chi$ 一致有界且逐点趋零，用图可积性去掉边项。

## 逐项核验

记 $\alpha=k+1$，$\partial$ 为轨道分布导数。用同一权 $\lambda^k$ 及第一槽的 $Q_f$ 记
$$
 \begin{gathered}
 G=\|w\|_k^2,\qquad U=\|Dw\|_k^2,\qquad
 L=\Re\langle w,Dw\rangle_k=-\tfrac12(\alpha+\partial)G,\\
 I_1=\Re\langle w,\mathcal Lw\rangle_k,\qquad
 I_2=2\Re\langle Dw,\mathcal Lw\rangle_k,\qquad
                 S_k=H_k(w)-2W_k(w).
 \end{gathered}
$$
这些符号表示中心密度或分布，未对无限 $m$ 取整空间范数。由 (7) 和长度分部，
$$
 \begin{aligned}
    I_1&=U+(\alpha+1+\partial)L+S_k+\tfrac12\partial G,\\
    I_2&=(\alpha+2-\partial)U-(\alpha+1)H_k(w)
                           +(1-\partial)S_k+(2\partial-\partial^2)L .
 \end{aligned}                                                       \tag{8}
$$
核验第二行时，$\Re T(Q_f w,w)$ 的积分是 $-\tfrac12 G[\dot f]$，$\Re T(Q_f Dw,w)$ 的积分是 $-W_k(w)[f]-L[\dot f]$。对 $H$ 的两个混合项，先相加作分部，再相减用 (7) 的第三式。于是
$$
   2\Re\int\lambda^k H(Q_f Dw,w)\,d\lambda
       =-\alpha H_k(w)[f]+H_k(w)[\dot f]
                    -2W_k(w)[\dot f]-L[\ddot f].
$$
代回 $\mathcal L$ 的展开即得 (8)。

将 (1)–(2) 及 $\Re\langle Z,Y\rangle=2 B_X$ 代入，可列出独立于角型的四项，最后这条接触配对用 02 [混合稿 (4)](../../20261211-ising-c4-02-entropy/balance/mixed.md)的逐纤维版。

| $(w,k)$ | $G$ | $U$ | $I_1$ | $I_2$ |
| --- | --- | --- | --- | --- |
| $(v,0)$ | $2a$ | $a+\dot a$ | $2B_X-a$ | $3a+\dot a-4B_X$ |
| $(z,2)$ | $a$ | $3a+3\dot a/2-K_X$ | $-Y_{2,X}$ | $(5+\partial)Y_{2,X}$ |

例如 $2\Re\langle v'_1,Y\rangle=a+\dot a$ 用 02 [变质量和式 (3)](../../20261211-ising-c4-02-entropy/balance/rational.md#两个局部实量) 的零参数极限。将两行分别代入 (8)，先解 $S_k$ 再解 $H_k(w)$，即得 (4)。中间出现的 $K_X,J_X,a$ 的高阶分布导数全部消去。不对不可积的纯剪切量单独指定一个全轨道积分值。

**限制。** (5)–(6) 将有限伸缩积分式搬到允许总质量无穷的轨道测度，并保留了单纤维新项。即使 $\Delta=0$，仍缺由物理约束给出 $3\overline H_2(z)-8\overline W_2(z)<10 B$ 的严格上界。这些抵消本身不排除 $B>0$。
