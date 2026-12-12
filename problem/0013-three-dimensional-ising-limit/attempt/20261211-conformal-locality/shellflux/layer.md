# 把单磁二阶分环门槛化为应力的短长度估计

采用[共同顶点的远端 (1)–(3)](rim.md)、[换轴短长度 (1)](reverse.md)和 07 [分环 (1)–(6)](../../20261211-ising-c4-07-radial-comparison/bending/annulus.md)的候选前提。固定一枚实际切线，滑动幂 $1/2<\alpha_0\le\beta<3/4$，$g_X(r)=\sqrt{K_X(r)}$。$a$ 为法向、$b$ 为纵向动量，$2ab=M^2+k^2$。应力标号 $j=t,w,\ell$ 的真实质量波为 $J_j$。以下的短长度假设只用于应力真空波，不涉及磁算子的像。

## 充分条件

取 $0\le\theta\le1/2$。设对三枚应力标号均有
$$
 \boxed{\quad
   \|\mathbf1_{\Lambda\le r}J_j[F(M/U)]\|
        \le C\sqrt U\,(rU)^\theta\|F\|_{C^m},\qquad
     0<rU\le1,\quad U>0,\quad F\in C_c^\infty(1/2,2).
       \quad}                                                        \tag{1}
$$
$m$ 可任意固定。$\theta=0$ 时这是[逐切线质量累积上盖](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md)。$\theta=1/2$ 对应 02 [最低谱选择 (4)](../../20261211-ising-c4-02-entropy/loss/spin.md)的幂，但这里没有假设其振子条件。**未对实际切线证明任何 $\theta>0$。**

取[远端稿](rim.md)的共顶点 Gaussian 测试 $C_\pm$。$f$ 实光滑紧支，$F_*(z)=\int\chi(d)/(d+z)\,dd$，$\chi$ 实光滑紧支于正轴。令
$$
   z_R^{(2,n)}(b,Y)=ib(-ib)^n f(Y)
                  \frac{R^2}2\Lambda^2 J_X[F_*(N^2/R^2)],
    \qquad  t_*=\frac{1+\theta}{3/2+\theta}.
$$
这里回到 $b$ 轴标架，$N$ 是磁质量的输入变量，$\Lambda$ 取该标架内部长度。波按负能量图测试。给定任意 $\epsilon>0$，取足够大的固定整数 $n$。则
$$
 \boxed{\quad
   \left|\langle z_R^{(2,n)}, C_+^* C_-\Omega\rangle
        -\langle C_-^* C_+\Omega,z_R^{(2,n)}\rangle\right|
            \le C_\epsilon R^{-t_*+\epsilon}g_X(1/R).
       \quad}                                                        \tag{2}
$$
特别可取 $\theta$ 充分接近 $1/2$ 时，$t_*$ 可充分接近 $3/4$，覆盖任意严格滑动上幂 $\beta<3/4$。此结论仍是两楔的指定输入，未给出归一后有非零簇点，也不含 $n=0$ 的断言。

## 尾波的长度投影

用远端稿的记号 $j_\varepsilon$，$\varepsilon=\pm1$，$\delta=R^{-2-\sigma_0}$，$L=L_d=c_2R^{2-\sigma_0}d^2$。下文 $R^{-t_*}\lesssim d\lesssim1$。在 $a$ 轴适配标架，令 $P_A=\mathbf1_{A\le a\le2A}$，$A>0$。若 $W$ 是 $b R^\gamma$ 上的光滑紧支函数，可带固定次幂 $b^l$，$l\ge0$，则 (1) 给出
$$
 \boxed{\quad
    \|\mathbf1_{\Lambda\le r}\,P_A W\, j_\varepsilon\|
       \le C_p\,
         \frac{d^{5/2}}{L}
             \left(\frac A L\right)^{1/4}
             (1+\delta A)^{-p}
             \left(r\sqrt{A/L}\right)^\theta
                 \qquad(p\ge1).
       \quad}                                                        \tag{3}
$$
常数受 $W$ 的固定阶半范数控制。$W=1$ 亦可。

确实在 $b>0$，纵向半线尾的 Fourier 变换是一枚固定 Schwartz 函数 $\Phi(L b)$ 除以 $b$，由对纵向窗求导得到。应力的 $b^2$ 偏振还留 $b$，所以在 $a,k$ 轴上尾波可写为
$$
  \widehat{\lambda^\varepsilon}(\delta a)\,
      \widehat g_d(k)\, b\Phi(L b)\,\mathscr R(k)(t+\ell/2) ,
                       \qquad b=(M^2+k^2)/(2a) .
$$
$\mathscr R(k)$ 是[换轴式 (4)](zero.md#换轴)的矩阵。其三枚应力标号上的系数是零次齐次有理函数，在 $M>0$ 上各固定阶 $(M\partial_M)^p$ 一致有界。按 $M\asymp U$ 作光滑二幂分割，提走头两个 Fourier 因子后，每段在 $M/U$ 上的 $C^m$ 上盖至多
$$
            C_{p} L^{-1}
               \left(1+L(U^2+k^2)/A\right)^{-p}.
$$
这里 $W$ 及其导数按 $b\partial_b$ 读，故无 $\gamma$ 的损失。若 $r U>1$，可用普通质量上盖，仍不超过 (1) 的右侧。对 $U$ 求和后只付
$C L^{-1}(A/L)^{1/4}(r\sqrt{A/L})^\theta$。外部 $da\,dk/a$ 积分中 $a$ 带只付固定常数，$\|\widehat g_d\|_2\le C d^{5/2}$，得到 (3)。

## 一个外格上的磁窗

写 $S=T^{-\varepsilon}-T_0$，$C$ 为远端稿 (1) 所列的任一乘积或其伴随。用 $F_*$ 代该稿的 $F$。证明
$$
       |\langle j_\varepsilon,S C\Omega\rangle|
           \le C_\epsilon R^{-3+\epsilon}
                         g_X(1/R)d^{1/2}(Rd)^{-\theta}.               \tag{4}
$$
逆幂误差均可指定得比右侧小。先在 $\epsilon$ 给定后取小 $\eta>0$，在[换轴短长度 (1)](reverse.md)取 $p_0$ 充分大并固定可用的小 $\gamma>0$。$\sigma_0$ 也取小。各处的 $\epsilon$ 只用于吸收固定次对数和这些小参数乘固定常数的损失。

先将输入 $a_i,b_i$ 光滑截在 $[0,R^\gamma]$。误差由 $C\Omega$ 的任意平移图和 $S$ 的固定图给出，所需图阶允许在 $n$ 之后选。输出 $j_\varepsilon$ 可光滑限于
$$
        a_o\le R^{2+2\sigma_0},\qquad b_o\le R^{\sigma_0}/L .
$$
余下按 (3) 的普通范数证明直接加任意能量幂，余尾为指定逆幂，因 $\delta a_o$ 或 $L b_o$ 至少是 $R^{\sigma_0}$ 的量级。于是 $b_o\ll R^{-\gamma}$。在输入 $b_i\le 2R^{-\gamma}$ 处，$(-i(b_o-b_i))^n$ 展为各槽的幂，合计付 $C_n R^{-n\gamma}$。其余乘子只用矩形反变换的一次范数和点型，至多多付与 $n$ 无关的固定幂。因此取 $n$ 足够大可删去该段，保留 $b_i\ge R^{-\gamma}$ 的光滑窗。输出的 $b_o$ 小窗在这一步以后可放宽到 $\theta_0(b_o R^\gamma)$，$\theta_0$ 在 $[0,1/8]$ 为一、在 $[1/4,\infty)$ 为零。只在 $j_\varepsilon$ 上放宽，误差仍是指定逆幂。

把 $a_o\lesssim R^{3\gamma}$ 合为一段，余下按 $a_o\asymp A$ 分。对大段，去掉纵频因子 $(-i(b_o-b_i))^n$ 后，转移乘子为
$$
 \left[
 F_*\!\left(\frac{2(a_o-a_i-i\varepsilon0)(b_o-b_i+i\varepsilon0)}{R^2}
             \right)-F_*(0)\right]
             \widehat\rho_+\big((b_o-b_i)/R^\tau\big).
$$
在需要的四个有界频率区间上，可作张量展开，系数一次和连同任一固定阶的频率指标权至多
$$
              C R^{C_3(\gamma+\sigma_0)}\min(1,A/R^2).               \tag{5}
$$
只需固定阶数，$C_3$ 可依赖该阶数。具体在
$a_o/A,a_i/R^\gamma,b_o R^\gamma,b_i/R^\gamma$
四个变量上用固定盒。正的 $a_o-a_i$ 以及负的 $b_o-b_i$ 使割线上只用一份光滑边值，其导数各阶有界。为展开至固定盒，取这同一边值在整条实轴上的光滑函数；到正半轴两侧本来相同。若参数模小于一固定小数，由 Taylor 式和链式法则得到 (5) 的 $A/R^2$ 增益。其余情况有 $A/R^2\gtrsim R^{-\gamma}$，各阶导数只费 $R^{C_3(\gamma+\sigma_0)}$。$\widehat\rho_+$ 的参数有 $R^{-\tau}$，不多付费用。四变量 Fourier 展开在外乘带窗的条件下使用。$b_i$ 的低端截断在展开后另乘，导数按换轴稿要求的 $R^{j\gamma}$ 支付。$b_i^l$ 由输入的 $b^l C\Omega$ 吸收，不在盒上付 $R^{n\gamma}$。$b_o^l$ 放到 $j_\varepsilon$ 一侧。这样确定的 $C_3$ 和小参数选择均可独立于 $n$。

对于每个张量项，将频带函数留在各自槽上。在磁点后加 $\theta(b_o R^\gamma)$，支在 $[0,1/2)$ 且在 $[0,1/4]$ 为一。其与 $\theta_0$ 分工不同。给 $j_\varepsilon$ 的是后者，给磁窗输出的是前者，长度截断放在这两个因子之间。换轴稿 (1) 允许将输出限在
$$
                      \Lambda\le r=R^\eta/\sqrt A ,
$$
再用其普通范数上盖。输出 $a_o/A$ 上的因子与此投影对易。由 (3) 和 (5)，该带总费用至多
$$
   C R^{c_4\eta+c_5(\gamma+\sigma_0)}
      \min(1,A/R^2)\ A^{-1/2}g_X(A^{-1/2})\ \sqrt d\
      \frac{d^{5/2}}L\left(\frac A L\right)^{1/4}L^{-\theta/2}
                         + C R^{-p_0+O(1)} .
$$
固定 $\eta$ 后确定换轴稿所需导数阶数时，可先依照其证明取定 $p_0$ 和输入矩数，随后再取足够小的 $\gamma,\sigma_0$，使 (5) 的额外损耗可吸收。$R^\eta$ 项自身只付固定次幂。

当 $A\le R^2$，与 $A=R^2$ 的上盖相比，首项多一份至多 $C(A/R^2)^{3/4+\alpha_0/2}$；更高段只有 $R^{2\sigma_0}$ 的倍率，按滑动上幂支付。$a_o\lesssim R^{3\gamma}$ 的首段直接用点型、$O(R^{-2+O(\gamma)})$ 的乘子增益和 $j_\varepsilon$ 的普通上盖 $C R^{-2+3\sigma_0/2}$，至多 $C R^{-4+O(\gamma+\sigma_0)}\|f_d\|_1$。这里在整盒内割线不出现，直接 Taylor 展开即可。因 $\|f_d\|_1\lesssim d$，这项更小。代入 $L=c_2 R^{2-\sigma_0}d^2$ 后即得 (4)。

## 合并与共同顶点

在 07 [分环稿的二阶剖面](../../20261211-ising-c4-07-radial-comparison/bending/annulus.md#二阶剖面)取 $h_R$，所用的 $\rho$ 具有充分多正次消矩。两侧真空腿仍相同。在固定高阶能量负图中，真空波的误差仍至多 $C_\epsilon R^{-3/4+\epsilon}g_X(1/R)$，由该稿 (2) 的证明和 $|\widehat h_{R,+}(b)|\le C b^n$，取图阶至少 $n+2$ 即可。主项中 $\widehat h_{R,+}(b)$ 与 $(-ib)^n$ 的差至多 $C b^n(b/R^\tau)^l$，$l$ 可按 $\rho$ 的消矩数选足够大，所需更高图由原测试承担。对 $C_\pm$ 的实推进积分按[远端稿的实局域交换](rim.md#一次实局域交换)截至 $|s|\le(\tau/2)\log R$。这时两侧支撑各留大于 $R^{-\tau}$ 的纵向余量，故分环稿由两楔真空差转到两侧型差的步骤合法。撤掉截断只花任意逆幂。分环稿中附加的 $T_{R,F_*'}^\sigma(f,h_R')$ 两侧差仅在高类空转移出现，对两份固定光滑输入仍为任意逆幂。

内圈取 $r_0=R^{-t_*}$，由分环稿 (4) 和[远端稿 (2)](rim.md)付 $C_\epsilon R^\epsilon g_X(1/R)r_0$。外圈用远端稿 (1) 的任意逆幂误差版，按 (4) 每档 $O(d^{-1})$ 份格再乘 $R^2$，总和不超过
$$
           C_\epsilon R^{-1-\theta+\epsilon}
                           g_X(1/R)r_0^{-1/2-\theta}.
$$
这与内圈配平。选取参数时先定 $\epsilon,p_0,\eta$ 和换轴稿的输入矩数，再定 $\sigma_0,\gamma$，随后选分环及远端稿所需消矩阶、$n$，最后定小的 $\tau$ 及 $\rho$ 的消矩数。得到 (2)。

**界限**　不用 (1) 的正幂时，(2) 只给原有 $2/3$ 门槛的共同顶点版本。在证明中真正需要的是 (3) 对狭窄应力尾波的改进，(1) 是更方便检验的一项充分条件。
