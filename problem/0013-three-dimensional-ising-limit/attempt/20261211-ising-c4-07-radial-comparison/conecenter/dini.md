# 次线性模损失下的强极限判据

Lacia，ising-c4-07。取[最速管](tube.md)、[内部耗散 (1)–(2)](../reverse/dissipation.md#结论)、[随机位置的速度 (1)–(5)](../reverse/motion.md#质量型给出速度)、[单迹损失 (1)](../orbit/deficit.md#正算子比较)的候选前提。$J$ 为单位单迹质量嵌入，$H=M^2$，$\sigma$ 为内部位置谱点，$\kappa=\Lambda^2=\sigma(y^2)$。不用 $E$ 的天球极限。本页用质量平方相位。

## 结论

实频损失为 $D(\xi)=1-\|m(\xi+i)\|^2$。给定正紧质量段 $I$，取 $I'$ 为含 $\{t M^2:1\le t\le2,\ M\in I\}$ 的正紧段。置
$$
       d_T=T^{-1/8}+\int_{I'}D(Tx)\,dx,\qquad
       \omega(d)=\sqrt{d(1+\log^+(1/d))}\quad(d>0).
$$
令 $F(\sigma)$ 为有限个 $\sigma(g)$ 的多项式，$g$ 实光滑、导数紧支。定义
$$
         A_T(F)=e^{iT H/2}F(\sigma/T)e^{-iT H/2} .
$$
这里 $\sigma/T$ 表将位置坐标除以 $T$ 的推前。对任意 $f\in C_c^\infty(0,\infty)$ 支在 $I$ 内，$T\ge2$，
$$
 \boxed{\quad
     \sup_{1\le t\le2}\|(A_{tT}(F)-A_T(F))J f\|
                  \le C_{f,F,I}\,\omega(d_T).
     \quad}                                                         \tag{1}
$$
关键是对任意单位测试作强比较。余量没有对该测试的长度半径或自旋取上盖。

若对每个正紧 $I'$ 都有 $\sum_{n\ge1}\omega(d_{2^n})<\infty$，则在全部单迹波及其有限次极限测量生成的闭子空间上，$A_T(F)$ 有共同强极限，$T\to+\infty$，可取任意 $W_2$ 有界连续 $F$。所得测量在正质量标架内为 $M\tau_\infty$，$\tau_\infty$ 是与外部质量无关的形状测量，其每个谱点为质心零、二阶矩一的概率。这里及下文“每个”均可去一份共同零测例外。未采用 $Ev=v$。

例如令 $k(T)$ 为[原模期望稿 (11)](../orbit/deficit.md#整锥模期望给出虚部的极限)取整锥极限前的读数，若某个 $\delta>0$ 满足
$$
                    k(T)=O\!\left(\frac{T}{(\log T)^{2+\delta}}\right),
                                                                    \tag{2}
$$
就够用。事实上该稿的点波计算采用 [02 精确 Mellin 式 (3)](../../20261211-ising-c4-02-entropy/mellin.md#截锥读数)中 $\delta_{\rm Mellin}=5/2$。在 $\xi/T\in I'$ 上以 Stirling 一致下盖，其余都非负，给
$\int_{I'} D(Tx)dx\le C_{I'}(p+Tk(T))/T^2$，$p$ 为该式的固定常数。于是所需级数被常数倍 $\sum n^{-1-\delta/2}\sqrt{1+\log n}$ 及指数尾控制。允许 $k(T)\to\infty$。

## 窄质量片的总量

下文只考虑 $d_T$ 充分小，否则 (1) 由算子范数直接成立。置 $\delta=d_T$。取
$B=(1+H)^{-1}$，以光滑实函数 $P_j=\chi(B/\delta-j)$ 分割，$\sum_{j\in\mathbb Z}\chi(\cdot-j)^2=1$，$\chi$ 紧支。只保留支撑触及 $I$ 对应谱段的 $O_I(\delta^{-1})$ 份。于是
$$
            v_j=P_j J f=J f_j,\qquad
        v_j(t)=e^{-iTtH/2}v_j,\qquad Z=\Lambda^2/T^2 .
$$
每段选一个质量平方 $a_j$ 使 $|H-a_j|\le C_I\delta$ 在该段成立。下文所有求和都在这些片上。记
$$
          W_t=e^{-i\kappa/(2Tt)},\qquad
                     e_j(t)=\|M W_t v_j(t)\|^2 .
$$
有
$$
 \boxed{\begin{aligned}
   \sup_{1\le t\le2}\sum_j
      \langle v_j(t),|Z-t^2a_j|\,v_j(t)\rangle &\le C_f\delta,\\
            \sum_j\int_1^2 e_j(t)\,dt &\le C_f\delta .
 \end{aligned}}                                                     \tag{3}
$$
第一行只用一次绝对矩。这使后面的管半径可以取到损失 $d_T$ 本身。

令 $h_2=-\partial_M^2+2/M^2$，$\zeta_j=e^{-iTtM^2/2}f_j$ 为参考波。对 $l=0,1,2$，
$\sum_j\|f_j^{(l)}\|^2\le C_f\delta^{-2l}$，由有界重叠。于是
$$
        \sum_j\|(h_2/T^2-t^2a_j)\zeta_j\|^2
             \le C_f(\delta^2+T^{-2}\delta^{-2}+T^{-4}\delta^{-4})
             \le C_f'\delta^2 .
$$
确实两次微分同时打到相位的首项为 $t^2M^2$。三半阶参考变换下 $h_2$ 是参考长度平方。由[支撑比较](../orbit/deficit.md#正算子比较)，任何上尾上的真实长度谱概率都不超过相应的参考概率。因此 $Z-t^2a_j$ 的正部期望求和至多 $C_f\delta$，参考的一次带号误差求和亦然。

参考和实际 $Z$ 期望之差为非负，按[单迹损失 (1)](../orbit/deficit.md#正算子比较)求和后等于
$$
       T^{-2}\sum_j \int_{\mathbb R}
            (\xi^2+9/4)D(\xi)
                 \left|\widehat{M^{-1}\zeta_j}(\xi)\right|^2 d\xi .
$$
帽号指 $dM$ 酉换至 $d\log M$ 后的酉 Fourier。以 $T^{-1}(-i\partial_{\log M})$ 作用于 $M^{-1}\zeta_j$，主项 $-tM\zeta_j$，总二次范数误差 $O_f(1/(T\delta))$。$9/4$ 项只付 $O_f(T^{-2})$。再对主项的整列振幅用[定相 (7)](spectrum.md#对整列振幅统一的定相)，二阶 Sobolev 范数至多 $C_f\delta^{-2}$。负相位由共轭，$D$ 为偶。故总差等于
$$
           t^2\int M^2 |f(M)|^2 D(TtM^2)dM
                          +O_f(T^{-1/2}\delta^{-1})
                            \le C_f'\delta .                       \tag{4}
$$
这里所有 $t\in[1,2]$ 共用上盖，因 $Tt/2$ 与 $T$ 可比。由一次带号误差和正部期望得 (3) 首行。按[内部耗散 (2)](../reverse/dissipation.md#结论)，
$$
       \int_1^2 e_j(t)\,dt
          =\left[t\|M v_j\|^2-t^{-1}\langle v_j(t),Z v_j(t)\rangle
             \right]_{t=1}^{2}.
$$
各波在质量与长度的共同型域，由参考支撑与光滑性。用首行及质量分割即得次行。

## 任意测试的分层上盖

对于任意单位测试 $u$，记 $u_j=P_j u,\ u_j(t)=e^{-iTtH/2}u_j$。不要求 $u_j$ 在长度型域。取有限份 $d=\delta,2\delta,\ldots$ 直到首次达到或超过一。构造实光滑平方分割
$$
         \sum_d C_{j,d,t}^2=1,\qquad C_{j,d,t}=\chi_d(Z-t^2 a_j).
$$
最小片支在 $|Z-t^2 a_j|\le C\delta$，中间各片支在该差的绝对值与 $d$ 可比处，最大片允许该差绝对值无上盖。可用一枚角度在零到 $\pi_{\rm c}/2$ 间平滑变化的正余弦，在相邻二幂带过渡。重叠有界，$|\chi'_d|\le C/d$，末片在远端恒一。令
$$
                    e_{j,d}(t;u)=\|M W_t C_{j,d,t}u_j(t)\|^2 .
$$
只在最大片以外使用这个定义。则
$$
                    \int_1^2 e_{j,d}(t;u)\,dt
                                  \le C_I d\,\|u_j\|^2 .            \tag{5}
$$

事实上记 $C=C_{j,d,t}$，取
$R_t(z)=\int_0^z\chi_d(l-t^2 a_j)^2dl$。有 $0\le R_t(Z)\le C_I d$，且
$\partial_t R_t(Z)=-2ta_j C^2+2ta_j\chi_d(-t^2a_j)^2$。最后常数在 $d$ 充分小时为零，非零时也被 $C_I d$ 控制，因 $a_j$ 在固定正紧段。于 $u_j(t)$ 上用[径向式 (5)](speed.md#局域流的速度)，记 $\mathfrak d=i[H,\kappa]/4$，有
$$
 \frac d{dt}\langle u_j(t),R_t(Z)u_j(t)\rangle
          =-2ta_j\|C u_j(t)\|^2+\frac2T\mathfrak d[C u_j(t)]
                              +O_I(d\|u_j\|^2).
$$
先在长度交域计算，由截断支在有界长度段和质量图连续性延拓，见[管估计 (7)](tube.md#任意同带测试经过最速管)。用质量型共轭和
$\Gamma_C\le C_I/(T^2d^2)$ 得
$$
 \begin{split}
 e_{j,d}(t;u)
     &=\|M C u_j(t)\|^2-\frac{2}{Tt}\mathfrak d[C u_j(t)]
                       +t^{-2}\langle C u_j(t),Z C u_j(t)\rangle\\
     &=-t^{-1}\frac d{dt}\langle u_j(t),R_t(Z)u_j(t)\rangle
                 +O_I((d+\delta+T^{-2}d^{-2})\|u_j\|^2) .
 \end{split}
$$
这里质量带给首项 $a_j\|Cu_j(t)\|^2+O_I((\delta+T^{-2}d^{-2})\|u_j\|^2)$，长度带给第三项相同主项。积分即得 (5)。

## 强比较

写 $F_t=F(\sigma/(Tt))$。先取实测试。式
$$
     D_t=\partial_t F_t+\tfrac{iT}2[H,F_t]
$$
按质量型理解，$\|\partial_t F_t\|\le C_F,\ \|\Gamma_{F_t}\|\le C_F/T^2$。由[位置速度 (3)](../reverse/motion.md#质量型给出速度)，在交域上
$$
       D_t(w,z)=\tfrac{iT}2 [H,F_t](W_t w,W_t z).
$$
任两质量图向量间有
$$
       T|[H,F_t](w,z)|\le C_F(\|Mw\|\|z\|+\|w\|\|Mz\|),
$$
由[管估计 (5)](tube.md#在窄质量带比较两个生成元)极化。又因径向和形状的双对易子都是共同乘子，精确有
$$
       D_t(u_j(t),v_j(t))=\sum_d D_t(C_{j,d,t}u_j(t),C_{j,d,t}v_j(t)).
$$
测量的 $t$ 导数是先取完再作分割的，故没有 $\partial_t C$ 项。除最大片外都在右边使用相位共轭式。

先计 $v_j$ 端。由 (3) 首行和分割支撑，
$$
             \sum_{j,d} d\|C_{j,d,t}v_j(t)\|^2\le C_f\delta .
$$
由 (3) 次行及二次型的平方分割恒等式，又有
$$
          \sum_{j,d}\int_1^2 \|M W_t C_{j,d,t}v_j(t)\|^2dt
            \le\sum_j\int_1^2 e_j(t)dt+C_f T^{-2}\delta^{-2}
            \le C_f'\delta .
$$
确实乘子与 $W_t$ 对易，额外项是 $\sum_d\Gamma_{C_{j,d,t}}$，其上盖见 (5) 的证明。$v_j(t)$ 在长度型域上，故此处可以连最大片计入。

在小片和中间片，先把 $M$ 放到 $v_j(t)$ 一侧，积分求和后由 Cauchy 得 $C_{f,F}\sqrt\delta$。再把 $M$ 放到 $u_j(t)$ 一侧，此项的平方受
$$
      C_F
        \left(\sum_{j,d}\int_1^2 e_{j,d}(t;u)\frac{dt}{d}\right)
        \left(\sum_{j,d}\int_1^2 d\,\|C_{j,d,t}v_j(t)\|^2dt\right)
                    \le C_{f,F}\delta(1+|\log\delta|)
$$
控制，其中两和均不含最大片。第一因子用了 (5) 以及 $\sum_j\|u_j\|^2\le1$。对最大片仍用 $D_t$ 的原式。$C=C_{j,d,t}$ 给 $\sum_j\|C v_j(t)\|^2\le C_f\delta$，并有
$$
        \sum_j\|M C v_j(t)\|^2
          \le \sum_j\left(
            a_j\|Cv_j(t)\|^2+C_I(\delta+T^{-2})\|v_j\|^2\right)
                 \le C_f\delta .
$$
$u$ 端同一质量图和只有一致上盖，已足够。综合得
$$
         \sum_j\int_1^2|D_t(u_j(t),v_j(t))|\,dt
                          \le C_{f,F}\omega(\delta).
$$

最后把输入质量片上插入的 $P_j$ 传到测试端。由质量图配对，$[B,F_t]$ 的算子范数为 $O_F(1/T)$，故用 $\chi$ 的 Fourier 积分有
$$
                   \|[A_{tT}(F),P_j]\|\le C_F/(T\delta).
$$
因此任意 $1\le t\le2$，
$$
    \left|\langle u,A_{tT}(F)Jf\rangle
            -\sum_j\langle u_j(t),F_t v_j(t)\rangle\right|
                          \le C_{f,F}/(T\delta^{3/2}) .
$$
用 $\sum_j P_j^2 Jf=Jf$ 及片数。中间和的导数正是上面所估的各 $D_t$ 之和，端点误差因 $\delta\ge T^{-1/8}$ 可吸收。对单位测试取上确界，复剖面分开实虚部，证明 (1)。

## 整份形状的强极限

设所述级数收敛。对柱多项式，由 (1) 在二幂区间逐段比较，$A_T(F)Jf$ 在普通范数 Cauchy。一般 $W_2$ 有界连续函数的扩张还须控制位置的二阶尾。固定单位 $Jf$，(3)–(4) 对原来单个 $f$ 的同一计算及[随机位置运输 (1)](../reverse/motion.md#结论)给
$$
       \sup_{1\le s\le2}
             \mathbb W_2(\mathsf P_{sT},\mathsf P_T)
                           \le C_f\sqrt{d_T}.
$$
$\mathsf P_T$ 指在 $e^{-iTH/2}Jf$ 上 $\sigma/T$ 的律。故这些律在 $\mathcal P_2(\mathbb R)$ 上弱收敛且紧。可不引用二次运输空间的完备性，直接在相邻二幂点取均方距离平方根可和的耦合，按共同边际逐次接合，则实轴概率的分位函数在 $L^2(0,1)$ 几乎处处 Cauchy；非降分位的锥闭合，按相邻距离的二次和上盖也在均方收敛。区间内再一次比较即有同一极限。

令 $\mathsf P_\infty$ 是这个极限。实光滑紧支函数的位置积分用一份可数稠密表分离谱点，加常数和多项式后在 $L^2(\mathsf P_\infty)$ 稠密。确实生成弱拓扑的 Borel 集，二阶矩为有界连续截断的单调极限，故 $W_2$ 的 Borel 集相同。可先用单调类再在有限值域盒上以多项式逼近。给定有界 $W_2$ 连续 $F$，以这样的柱多项式 $G$ 逼近，$\|(A_T(F)-A_T(G))J f\|^2$ 的极限就是 $\mathsf P_\infty(|F-G|^2)$。故 $A_T(F)Jf$ 收敛。由一致算子上盖，把输入扩充到任意 $f\in L^2(dM)$。

记极限为 $A_\infty(F)Jf$，取这些向量的闭复张成为 $\mathcal K_\infty$。由原来的乘法公式和一致有界性，$A_T(G)$ 在整个 $\mathcal K_\infty$ 上强收敛，且
$$
      A_\infty(G)A_\infty(F)Jf=A_\infty(GF)Jf.
$$
极限给该子空间上的含幺星表示。它也给出真正的位置谱测量。具体在上述可数柱函数的共同谱上，先由每个紧质量 $Jf$ 的极限律读出只见质心零、二阶矩有限的概率。取可数稠密的这些 $f$，各自的谱测度共同控制整个 $\mathcal K_\infty$，由其定义即可。对一般有界 $W_2$ 连续 $F$，按上述二次逼近，所得正是它在该谱上的乘法。

## 质量与伸缩

对柱多项式由 $[B,A_T(F)]=O_F(1/T)$ 和 $B Jf=J((1+M^2)^{-1} f)$，$\mathcal K_\infty$ 约化 $B$，且极限测量与 $M$ 强交换。此处仅用柱多项式生成的空间已足，由上节的普通二次逼近可知两个闭包相同。

令 $Z_T=e^{iTH/2}\kappa T^{-2}e^{-iTH/2}$。对每个紧质量光滑 $f$，
$$
              \|(Z_T-H)J f\|\longrightarrow0 .
$$
确实 $\|Z_T J f\|\le\|H J f\|+O_f(1/T)$ 由参考四阶矩上盖。$Z_T$ 在单迹波上的对角型趋于 $H$，由 (4) 的单波版本及参考型；用 $f,Hf$ 极化得到交叉项，遂得范数结论。对 $(1+Z_T)^{-1}$ 先在 $B J f$ 上用刚得误差和预解恒等式，得
$$
             A_\infty\!\left((1+\sigma(y^2))^{-1}\right)Jf=B Jf .
$$
两边都与全形状乘子对易，故在 $\mathcal K_\infty$ 上相等。因此极限谱点的二阶矩就是 $M^2$。

几何伸缩 $U_a$ 满足 $U_a M U_a^{-1}=aM$，且
$$
       U_a A_T(F)U_a^{-1}=A_{a^2T}(F_a),\qquad
                F_a(\sigma)=F((y\mapsto a y)_*\sigma).
$$
取极限即得 $\mathcal K_\infty$ 约化伸缩，按 $M$ 归一的形状测量与伸缩对易。在几何标架 $L^2(dM;\mathcal V)$ 内，对 $M$ 可分解且在所有伸缩下不变的投影和有界算子在几乎处处的 $M$ 上为常值。可先取可数稠密形状表及有理对数位移，以平移不变的矩阵元给出同一代表。遂得所称 $\tau_\infty$。物理中心也与极限测量对易，由原测量的交换性即可，若需在 $\mathcal K_\infty$ 上保留中心，先把该空间再扩为所有有界中心乘法下的闭张成，全部强收敛和归一化仍成立。

## 范围

(1) 即使在 $k(T)/T$ 只沿子列趋零时，仍给该列每个固定倍区间内的强比较。若有级数条件，则无需整锥标准便得到固定的强极限，较[最速管 (2)](tube.md#结论)另有跨任意倍率的相容性。这里未证明 $\tau_\infty$ 的 Lorentz 协变或 Haar 边际，也未从 (2) 排除非标准部分。若 $Ev=v$，标准天球的强极限已有独立证明，本页不需要再把 (2) 加为其前提。
