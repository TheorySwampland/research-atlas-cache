# 最速长度管中的角测量在正时刻间强相合

Lacia，ising-c4-07。采用[长度列正算子比较 (1)](../orbit/deficit.md#正算子比较)、[截锥谱稿](spectrum.md)的光面空间、[内部质量型 (1)–(5)](../../20261211-ising-c4-02-entropy/review/internal.md)及[径向双交换子 (4)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#对数长度上的闭型)的候选前提。最后的自旋推论另用[真迹移动零点 (4)](../orbit/scalar.md#随质量的零点)及其逐中心版本。本文不假设 $K_*<\infty$ 或整锥标准性。

## 结论

在伸缩不变平均中，$J$ 为归一单迹质量嵌入，$H=M^2$，$M$ 是内部质量，$\mu$ 是质心零的内部位置测度，$\kappa=\Lambda^2=\mu(y^2)$。沿任意一列 $N\to\infty$ 假定
$$
           D(Nx)=1-\|m(Nx+i)\|^2
                           \ \longrightarrow\ 0
                   \qquad\text{于 }L^\infty(0,\infty)\text{ 弱星}. \tag{1}
$$
由[真实软窗稿 (7)](../nulljump/window.md#零极限与负极限)，$k(N)/N\to0$ 的子列满足此条件，因为权在各正紧段有正下盖。也可用[原模期望稿 (11)](../orbit/deficit.md#整锥模期望给出虚部的极限)中的同一 Mellin 公式。包括标准部分仅有无穷一阶矩的情形，且未排除次线性增长的非标准分量。

对 $g\in C_b(\mathbb R)$ 和 $t>0$ 令
$$
              A_N(t,g)=e^{iNtM}\mu(g(y/(Nt)))e^{-iNtM}.
$$
对任意固定 $s,t>0$，任意有限个这样的 $g_j$ 及 $f\in L^2(0,\infty;dM)$，
$$
 \boxed{\displaystyle
         \left\|\left(\prod_j A_N(t,g_j)
                         -\prod_j A_N(s,g_j)\right)Jf\right\|
                                      \longrightarrow0 .}           \tag{2}
$$
特别置 $g_k(y)=(1-iy)^{-k}$，$k=1,2,\ldots$，以 $P_{\ge j}$ 表投到静止自旋 $\ge j$ 的全部重数。取真迹移动零点的前提时，
$$
 \boxed{\qquad
    \|P_{\ge k+2} A_N(1,g_k)Jf\|\longrightarrow0,\qquad
    \|P_{\le-k-2} A_N(1,\bar g_k)Jf\|\longrightarrow0 .
       \qquad}                                                       \tag{3}
$$
这里时间群是质量 $M$ 的谱函数。式 (2) 是同一 $N$ 内的强比较，未声称 $N$ 变化时向量本身强收敛。

## 长度集中

取 $f\in C_c^\infty(0,\infty)$，$\zeta(t)=e^{-iNtM}Jf$，$Z=\kappa/N^2$。对任意固定 $t>0$，
$$
             \|(Z-t^2)\zeta(t)\|\longrightarrow0 .                 \tag{4}
$$
确实在对数质量坐标令 $P=-i\partial_{\log M}$，按[损失稿 (1)](../orbit/deficit.md#正算子比较)有
$$
    \|\Lambda\zeta(t)\|^2
       =\langle F_N,(P^2+9/4)(1-D(P))F_N\rangle,\qquad
           F_N(M)=M^{-1}e^{-iNtM} f(M).
$$
采用 $dM$ 到 $d\log M$ 的酉换元。$N^{-1}P F_N$ 在此坐标是换元后的 $-t e^{-iNtM}f(M)$ 加 $O(N^{-1})$ 二次误差。$D$ 偶、界为一。应用[模谱稿定相 (7)](spectrum.md#对整列振幅统一的定相)，此处相位改为 $t e^w$ 的负号，$w=\log M$。在固定支撑上二阶导数离零，原证明对这一相位直接适用，负号用共轭反射。故损失部分除以 $N^2$ 后等于
$$
                  t^2\int |f(M)|^2 D(NtM)dM+o(1)\to0 .
$$
于是 $\langle\zeta,Z\zeta\rangle\to t^2\|f\|^2$。另由三半阶支撑，
$$
      \|Z\zeta\|\le N^{-2}
       \|(-\partial_M^2+2/M^2)(e^{-iNtM}f)\|
                          \le t^2\|f\|+O_{f,t}(N^{-1}).
$$
展开平方即得 (4)，并在任意紧正时间段有一致常数上盖。此处只用 (1)，没有先用标准部分的天球能流。

## 在窄质量带比较两个生成元

先取各 $g_j$ 实、光滑紧支。固定正紧时间区间 $[a,b]$，记 $F_t=\prod_j\mu(g_j(y/(Nt)))$。对 $\chi$ 为实光滑有界函数，常数加紧支光滑函数，亦会用到 $\chi(Z)$。写 $\mathfrak m[u]=\|Mu\|^2$。采用内部质量型和二重交换子，实乘子 $F$ 满足
$$
 \begin{aligned}
     \Gamma_F&=\tfrac12[F,[H,F]],\\
   |i[H,F](u,u)|&\le2\|M u\|\,\|\sqrt{\Gamma_F}u\|,\qquad
      \mathfrak m[Fu]=\operatorname{Re}\mathfrak m(u,F^2u)
                                     +\langle u,\Gamma_F u\rangle .
 \end{aligned}                                                       \tag{5}
$$
其中 $\|\Gamma_{F_t}\|\le C/N^2$，$\Gamma_{\chi(Z)}=4 Z\chi'(Z)^2/N^2$。对乘积用双交换子在各槽的乘法法则，因二重交换子都是共同乘子。第一项上盖由对 $e^{il F}$ 共轭 $H$ 的二次式非负给出。为明确型域，对 $\chi(Z)$ 及 $F_t$ 先在 $\operatorname{Dom}M\cap\operatorname{Dom}\Lambda$ 上用[速度稿 (5)](speed.md#局域流的速度)和内部质量型，再由 (5) 的乘子界延到质量图。该交域在质量图中稠密由[联络稿的核说明](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#对数长度上的闭型)。若从二阶式推导乘子界，可把 $F$ 和 $(4\|F\|_\infty^2-F^2)^{1/2}$ 的图平方相加，大括号根可用光滑函数演算，见[输运稿 (8)](transport.md#去掉中心光滑度)的同一论证。

固定正紧质量段，中心 $m_0$ 在此段，$P_\eta$ 为 $|M-m_0|<\eta$ 的谱投影，$\eta$ 充分小。凡 $F$ 为上述乘子且 $\|\Gamma_F\|\le C/N^2$，有
$$
  \big\| P_\eta\big(iN[M,F]-\tfrac{iN}{2m_0}[H,F]\big)P_\eta\big\|
                                                     \le C'\eta.    \tag{6}
$$
确实按 (5) 得带内 $N[H,F]$ 范数有界。在带内以 $M>c>0$ 的谱，算子 $X\mapsto MX+XM$ 的逆为 $Y\mapsto\int_0^\infty e^{-lM}Y e^{-lM}dl$。故 $N[M,F]$ 带内有界，在 $M[M,F]+[M,F]M$ 的两处把 $M$ 换成 $m_0$ 即得 (6)。常数与 $F$ 的高阶导数无关。

## 任意同带测试经过最速管

取 $0<\epsilon<a^2/8$，令 $\chi$ 为实光滑截断，在 $[-1,1]$ 取一，$[-2,2]$ 外取零，可使 $\bar\chi=\sqrt{1-\chi^2}$ 也光滑。下文
$$
 C_t=\chi((Z-t^2)/\epsilon),\quad
       \bar C_t=\bar\chi((Z-t^2)/\epsilon),\qquad
             W_t=\exp(-i m_0\kappa/(2Nt)).
$$
此处 $W_t$ 只指这个相位。对任意 $\eta$ 带内单位测试 $u_0$，令 $u(t)=e^{-iNtM}u_0$，有
$$
 \boxed{\displaystyle
          \int_a^b \|M W_t C_t u(t)\|^2dt
                      \le C\left(\eta+\epsilon+
                                     \frac1{N^2\epsilon^2}\right).} \tag{7}
$$
这一上盖不要求测试为某种场的真空波，允许它随 $N$ 改变。

令 $R_t(z)=\int_0^z\chi((l-t^2)/\epsilon)^2 dl$，则 $0\le R_t\le4\epsilon$，$\partial_t R_t(Z)=-2t C_t^2$，$\|\Gamma_{R_t(Z)}\|\le C/N^2$。由 (6) 及[速度稿 (5)](speed.md#局域流的速度)，
$$
 \frac d{dt}\langle u,R_t(Z)u\rangle
      =-2t\|C_t u\|^2+\frac2{Nm_0}\,d(C_tu,C_tu)+O(\eta),
                       \qquad d=\tfrac i4[H,\kappa].
$$
$d$ 仅在 $C_t$ 截出的有限长度带上配对。该式先在交域按反交换子计算，$[d,C_t]$ 是乘子，再以质量图逼近。代入[内部型共轭 (3)](../../20261211-ising-c4-02-entropy/review/internal.md#无界抛物线)得
$$
 \begin{split}
  \|M W_t C_t u\|^2
    &=\|M C_tu\|^2-\frac{2m_0}{Nt}d(C_tu,C_tu)
                  +\frac{m_0^2}{t^2}\langle C_tu,Z C_tu\rangle\\
    &=-\frac{m_0^2}{t}\frac d{dt}\langle u,R_t(Z)u\rangle
                         +O(\eta+\epsilon+N^{-2}\epsilon^{-2}).
 \end{split}
$$
末步中 $\|M C_t u\|^2=m_0^2\|C_t u\|^2+O(\eta+N^{-2}\epsilon^{-2})$ 由 (5) 给出，且 $|Z-t^2|\le2\epsilon$。积分后用 $R_t$ 的上盖和 $a>0$，证 (7)。


## 剖面强比较

仍在上述窄质量带内。令 $f$ 支在此带，先取光滑、单位二次范数。任取同带单位测试 $u_0$。由 (6)，
$$
 \begin{split}
   \frac d{dt}\langle u(t),F_t\zeta(t)\rangle
      &=D_t(u(t),\zeta(t))+O(\eta),\\
       D_t&=\partial_t F_t+\frac{iN}{2m_0}[H,F_t] .
 \end{split}
$$
在交域上有精确关系
$$
        D_t(w,z)=\frac N{2m_0}\,i[H,F_t](W_tw,W_tz).              \tag{8}
$$
因为 $i[d,\mu(g(y/(Nt)))]=\mu((y/(Nt))g'(y/(Nt)))$，乘积法则给 $i[d,F_t]=-t\partial_t F_t$。将 $W_t^*H W_t=H-2m_0 d/(Nt)+m_0^2 Z/t^2$ 代入右侧即可。$\partial_t F_t$ 有一致上盖，$\|F_t\|$ 也一致有界。

分割 $C_t^2+\bar C_t^2=1$ 后，
$$
       D_t(u,\zeta)=D_t(C_tu,C_t\zeta)+D_t(\bar C_tu,\bar C_t\zeta).
$$
这是因为 $[C_t,[H,F_t]]$ 和 $[\bar C_t,[H,F_t]]$ 仍为共同乘子，所以对 $i[H,F_t]$ 的二重截断交换子为零。等式由交域推广到质量图。内管用 (8) 以及由 (5) 极化得到的
$$
   N|i[H,F_t](w,z)|
                 \le C(\|M w\|\|z\|+\|w\|\|M z\|).
$$
具体先将两个向量分别单位化，再取四个和的对角配对即可。由 (7)，内管项在 $[a,b]$ 的绝对积分至多 $C\sqrt{\eta+\epsilon+N^{-2}\epsilon^{-2}}$。

管外仍用 $D_t$ 的原式。由 (4)，固定 $\epsilon$ 时，$\|\bar C_t\zeta(t)\|\to0$ 逐时刻成立，且由 (5)
$$
    \|M\bar C_t\zeta(t)\|^2\le
       \|\bar C_t\zeta(t)\|\|H\zeta(t)\|+C N^{-2}\epsilon^{-2}.
$$
另一端 $\|\bar C_tu(t)\|+\|M\bar C_tu(t)\|$ 有一致上盖。故管外绝对积分趋零，一致于 $u_0$，由支配收敛即可。于是对 $s,t\in[a,b]$，
$$
      \limsup_N\|P_\eta (A_N(t)-A_N(s))Jf\|
                  \le C\sqrt\eta\,\|f\| ,
                   \qquad A_N(t)=\prod_j A_N(t,g_j),              \tag{9}
$$
先令 $N\to\infty$ 再令 $\epsilon\downarrow0$。虽从光滑输入推导，但 (9) 两边的常数只用固定质量紧片，故可按普通二次范数逼近。

还须处理带外。由 (5) 极化，$(1+H)^{-1}$ 与 $A_N(t)$ 的交换子范数为 $O(N^{-1})$，因为两侧预解将底空间送入质量图。两闭质量段若相距正数且内段有界，则两端相应预解谱也分开，故交叉块趋零，可在预解谱上插入一枚连续分离窗，再以多项式逼近。在固定正紧质量片按宽度 $\eta/2$ 分成有限个小段，每段的输出只留同心半宽 $\eta$ 的开带，其余在固定 $\eta$ 下趋零。保留的输出带重叠次数有绝对上盖，对 (9) 取平方和，再送 $\eta\downarrow0$，得 (2)。去掉质量紧片用普通范数。对于 $C_b$ 的 $g_j$，在每个紧段一致逼近，尾误差用
$$
     \mu(\mathbf1_{|y|>RNt})\le Z/(Rt)^2
$$
在原始 $\zeta(t)$ 上控制，先取光滑紧质量输入。其它测量都是同时有界的共同乘子，故该估计可逐因子用。复测试用实虚两份即可。

## 从平均零点到固定时刻

由 $g_k(y)=\int_0^\infty t^{k-1}e^{-t}e^{ity}dt/(k-1)!$，在[真迹移动零点 (4)](../orbit/scalar.md#随质量的零点)中令 $q=1/N$，原质量时间为 $Nt$。$\nu(q)=1-\mu(e^{iqy})$ 的恒等项在该自旋窗为零。于是
$$
  \left\|\mathbf1_I(M) P_{\ge k+2}
        \int_0^\infty \frac{t^{k-1}e^{-t}}{(k-1)!}
                           A_N(t,e^{it\,\cdot})J f\,dt\right\|\to0
$$
对任一正紧质量片 $I$ 成立。单切线版的误差在任一固定中心有限片可积分，解除中心片时用 $\|\mu(e^{iqy})\|\le1$ 和归一迹波的二次可积性。$f$ 可先取光滑紧支。由 (2) 对每一固定 $t>0$ 应用到固定函数 $e^{it\,\cdot}$，可将积分内的 $A_N(t,\cdot)$ 换为 $A_N(1,\cdot)$，误差在底空间强趋零。所得就是 $A_N(1,g_k)Jf$。带外用 (9) 后的预解谱分离去掉，横反射给另一符号，证 (3)。

## 范围

(2) 用到角测量的全分布及混合交换子，但没有要求 $Jf$ 在 $E$ 内。因而它可用于[标准能流稿](../metric/celestial.md)暂时看不到的次线性模谱。单个 $g_k$ 的 (3) 只给一侧自旋上界，不能把它当成双侧有限自旋。这里只在上游真迹移动零点也能使用的测度上给出 (3)。
