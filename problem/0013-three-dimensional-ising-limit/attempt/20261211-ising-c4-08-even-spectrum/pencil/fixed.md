# 固定二位置权重的窄管压力

本端 Lacia。采用[负向平移选择 (1)–(8)](oneway.md)、[推进磨光与距离 (1)–(6)](../cluster/distance.md)、[二位置管的真长度外传播](../cluster/tube.md#真长度以外的有限传播)、[质量图分解 (5)](../cluster/graph.md)和[单磁压力 (1)–(3)](../cluster/magnet.md)及其候选上游。这里的模型与[完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)一致。只在给定的实际切线上运行两簇论证，使用其真实抛物线荷。内部位置测度的二阶矩等号和内部速度等号只用于翻号偶的输出。

## 结论

在居中翻号偶的内部空间，$H=\mathsf M^2$，$\Lambda^2=\mu(x^2)$，$p$ 表位置乘法共同谱上的均值零条件概率。记
$$
       p_{R,w}=(1-w)\delta_{-Rw}+w\delta_{R(1-w)},\qquad 0<w<1 .
$$
给定任意 $\gamma>1/2$、整数 $m\ge2$，取
$$
 \begin{aligned}
       U_X(R,w)&=\sup_z \mathcal J_X(z,z),\\
       \mathcal J_X(z,z)&=
         2\Re\langle\Lambda H^2 z,\Lambda z\rangle
                      -2\|\Lambda H z\|^2+8\langle z,H z\rangle .
 \end{aligned}
$$
上确界取所有在各质量幂域内、$\|z\|+\|H^m z\|\le1$、谱支撑满足
$$
                  W_2(p,p_{R,w})\le(\log R)^\gamma
$$
的内部向量。这里 $w$ 在取整个上确界时固定，支撑内不再对每一枚 $p$ 重新选权重。在任一 $I=[w_-,w_+]\Subset(0,1)$ 上充分大 $R$ 时，所给支撑自动有紧正长度，因为 $|\Lambda-R\sqrt{w(1-w)}|\le W_2(p,p_{R,w})$ 在谱点上成立。

若有[单磁压力](../cluster/magnet.md)的 $j_X(q,q)>0$ 对某个 $q>0$ 成立，或已有[负向稿最后一节](oneway.md#一份固定的正下界)所用的严格正压力单磁波，则存在 $c_I>0$ 和可测集 $B_R\subset I$，满足
$$
   \boxed{\qquad
       |B_R|\longrightarrow0,\qquad
             U_X(R,w)\ge c_I\quad(w\in I\setminus B_R).
     \qquad}                                                       \tag{1}
$$
因此对任意预先给出的发散横距序列，都能再取一份共同子列，使几乎每个 $w\in I$ 在该子列上最终有此下界。若 $I$ 退化成单点，这个测度结论没有内容，以下取正长度的 $I$。根号对数乘常数的双极限见[端点稿 (1)](log.md)。

作为充分条件，对每一枚实际切线，若存在正测度的可测权重集、某个 $\gamma>1/2,\ m\ge2$ 和一列共同横距 $R_n\to\infty$，使 $U_X(R_n,w)\to0$ 对该集几乎处处成立，则由 (1) 和[单磁判据](../cluster/magnet.md#式子与量词)得到完整 C。确实可先把该集交一段紧含于正单位区间的闭区间，保留正测度，再取 $|B_{R_n}|$ 可和的子列即可。此推论不依赖 $U_X(R,\cdot)$ 本身的可测性。本页没有从物理网取得这一消项条件。与[任意权重区间的二位置稿 (1)](../cluster/tube.md#结论)相比，这里控制给定的权重，允许一个测度趋零的例外集。

## 两份真实光面荷

按[平台稿](plateau.md#结论)固定 $\phi$，还可令它在 $(-\infty,1/4]$ 恒零、在 $[3/4,\infty)$ 恒一。令
$$
  P_2=H_{\phi(\cdot/R)},\qquad P_1=b-P_2,\qquad
          d_R(y)=\min(|y|,|y-R|),\qquad F=H_{d_R^2}.
$$
$F$ 也可由下方的有界连续截断单调得到。三个算子均非负，强对易，正时间酉的共轭将右楔代数送入自身。对 $F$ 可先用有界截断的向内包含，再由酉的强收敛和代数的强闭性得到。以上用[有界剖面及二次增长的模作用](../ward/profile.md#代数公式)。在 $b>0$ 的偶输出上取
$$
      \Phi_R=P_2/b=\int\phi((Y+x)/R)\mu(dx),\qquad
      L_R^2=F/b=\int d_R(Y+x)^2\mu(dx).
$$
两者都与 $b,Y,\Lambda$ 强对易。$Y=i\partial_k$，$V_R=e^{-iRk}$。选 $h$ 支在 $b\in[b_0,b_1]\Subset(0,\infty)$，采用[负向稿](oneway.md)的 $y_R(t)=X_1V_Re^{itb}x_2,\ t\le0$，$Z_R(w)$。一切固定平移多项式作用后的 $y_R(t)$ 仍是同类波的有限和，$H$ 也与 $b$ 强对易。

给定 $\gamma>1/2$，选常数和时间尺度
$$
    1<d<2\gamma,\qquad
       0<a<d-1,\qquad
       T=R^2/(\log R)^a,\qquad
       D_R=(\log R)^d .
$$
字母 $a$ 在这里仅为指数。取 $\widehat f$ 是 $(-2,-1)$ 内的紧支 Gevrey $s_f$ 窗，$1<s_f<d-a$，如[负向稿 (1)](oneway.md#选择波与结论)归一。第一簇取右楔，第二簇直接取反楔。两簇按[距离稿](../cluster/distance.md#推进平滑与区间端点)用实紧支 Gevrey $s>1$ 推进窗。按[加强平台稿 (1)](sharp.md#结论)，这里 $T=o(R^2)$ 就够。取 $s$ 充分近一，使
$$
                    \sigma=s<d .
$$
保留[负向稿 (3)](oneway.md#选择波与结论)的严格正下界，先固定所有单簇算子和磨光宽度。

## 单簇幂矩与两楔的差分

以 $Q$ 为原点的抛物线荷。对本页的两单簇波以及每份固定平移微分后的波，有
$$
        \|Q^n x_j\|\le C^{n+1}n!^\sigma\quad(n\ge0).                \tag{2}
$$
确实对右楔紧簇，用[距离稿 (2)–(4)](../cluster/distance.md#仿射群的定量估计)于原点的 $Q$，局域支撑紧含于某个固定抛物线楔。$Q$ 谱尾为 $C\exp(-c L^{1/s})$，积分给 $C^{n+1} n!^s$。分解 Hermitian 实虚部分后相加即可。反楔紧簇先用楔反射送到右楔，$Q$ 被该反射保持。固定阶平移微分只改变常数。由谱序
$$
    P_2\le_{\rm sp} C R^{-2}Q,\qquad
       V_R^*P_1V_R\le_{\rm sp} C R^{-2}Q,\qquad
           F,\ V_R^* F V_R\le_{\rm sp} Q ,
$$
故对 $P_2 x_1$、$P_1 V_R x_2$ 的 $n$ 次幂范数有 (2) 右侧再乘 $C^n R^{-2n}$ 的上盖，对 $F$ 作用在这两枚单簇向量的幂范数只用 (2)。$F$ 与 $b$ 对易，所以第二枚单簇向量还可加任意光向平移。

用 $\Delta_h A(t)=A(t+h)-A(t)$，$h>0$。两个有界算子族的乘积有
$$
     \Delta_h^n(AB)(t)=\sum_{j=0}^n\binom nj
         (\Delta_h^j A)(t+(n-j)h)(\Delta_h^{n-j} B)(t).
                                                                    \tag{3}
$$
由一次差分的乘积法则归纳即可。若 $A(t_1)$ 与 $B(t_2)$ 在 $t_1\ge t_2$ 时对易，(3) 的每一对差分均对易。于是作用在真空上时，可将阶数较大的一项移到最右端，另一项只付 $2^n$ 乘算子范数上盖。这一步无需乘积向量预先在任何荷的高阶域中。

先用于 $F$。固定 $t\le0$，用[负向稿](oneway.md#负时间保留了对楔代表)的 $B_R'(t)\in\mathcal M(W)'$，于是 $y_R(t)=X_1B_R'(t)\Omega$。以 $u$ 为差分变量，取
$$
     A(u)=\operatorname{Ad}e^{iuF} X_1,\qquad
                 B(u)=\operatorname{Ad}e^{iuF} B_R'(t).
$$
当 $u_1\ge u_2$ 时，共同退掉 $u_2$ 后由正时间向内包含得交换。各自作用于真空的差分用谱定理及 (2) 控制。若 $C h n^\sigma\le1$，由 (3)
$$
     \|(e^{ihF}-1)^n y_R(t)\|
                     \le C_0^{n+1}(h n^\sigma)^{n/2}.               \tag{4}
$$
常数与负参数 $t$ 无关。第二次用于
$$
                W_R(t)=e^{-itP_2}y_R(t),\qquad t\le0 .
$$
按[负向稿 (6)](oneway.md#普通波的比较)，该波为
$(\operatorname{Ad}e^{-itP_2}X_1)
 (\operatorname{Ad}e^{itP_1}\tau_R(X_2'))\Omega$，
两因子即使用任意两个不同的负时间也分别在两楔中。各自真空上的差分现在多付 $R^{-2}$ 的每阶增益。若 $C h n^\sigma/R^2\le1$ 且 $t+nh\le0$，得
$$
               \|\Delta_h^n W_R(t)\|
                    \le C_0^{n+1}(h n^\sigma/R^2)^{n/2}.            \tag{5}
$$
两式对平移微分后的同类乘积均成立，$C_0$ 可依赖所取固定阶数。

## 两个超幂尾

对固定 $j,l,N\ge0$，有
$$
 \boxed{\quad
    \int_{\mathbb R}
       \left\|\mathbf1_{\{L_R^2>D_R\}\ \cup\
                         \{R^2|\Phi_R-w|>D_R\}}
                (1+L_R)^l H^j Z_R(w)\right\|^2dw
                                =O_{j,l,N}(R^{-N}) .
      \quad}                                                       \tag{6}
$$
先说明用差分取尾的常数。对 $D>0,\ |\lambda|\ge D$，
$$
       D\int_0^{4\pi/D}|e^{ih\lambda}-1|^{2n}dh\ge c
$$
一致于整数 $n\ge1$。在每个整周期内只用模不小于一的固定比例区间即可。故 (4) 取 $h\le4\pi/D$，$n$ 为小常数乘 $D^{1/\sigma}$ 的整数部，得
$$
          \sup_{t\le0}\|\mathbf1_{\{F>D\}}H^j y_R(t)\|
                             \le C_j e^{-c_j D^{1/\sigma}} .
$$
因 $F$ 与 $b$ 对易，用 (1) 的光向 Fourier 积分在 $b$ 谱上作 Plancherel，且 $b\ge b_0$，故 (6) 的第一类尾成立。$L_R$ 的固定幂可通过二幂环求和支付。这里 $d/\sigma>1$。

第二类尾先不带 $L_R$ 幂。取时间函数
$$
           g_R(t)=T^{-1/2}\widehat f(t/T)\,W_R(t)
$$
于负半轴，其余补零。对 $H^j$ 后的情形将 $W_R(t)$ 换成 $e^{-itP_2}H^j y_R(t)$，用 (5) 的有限和版本。设
$$
        D=b_0D_R/R^2,\qquad 0<h\le4\pi/D,\qquad
        n=\lfloor(\log R)^{1+\epsilon}\rfloor ,
$$
其中 $\epsilon>0$ 充分小，使 $(1+\epsilon)\sigma<d$ 及 $(1+\epsilon)s_f<d-a$。于是
$$
         h n^{s_f}/T=o(1),\qquad h n^\sigma/R^2=o(1),
                                  \qquad nh=o(T).
$$
差分涉及窗支撑时所有所需的参数都为负，因原窗支在 $(-2T,-T)$。对窗的 $k$ 阶差分用 $C^{k+1}(h n^{s_f}/T)^k$，对余下 $n-k$ 阶用 (5)，由 (3) 及支撑长度 $O(T)$，
$$
      \|\Delta_h^n g_R\|_{L^2(dt)}
       \le C^{n+1}\max\left(
            h n^{s_f}/T,\ (h n^\sigma/R^2)^{1/2}\right)^n .
$$
右边为任意次 $O_N(R^{-N})$。故由差分取尾及 Plancherel，$g_R$ 的 Fourier 变换在 $|\omega|\ge D$ 的平方积分为任意次 $O_N(R^{-N})$。

在 $P_2,b$ 共同谱上，式 (1) 的 Fourier 变量是 $\omega=bw-P_2$，因为 $y_R(t)=e^{itP_2}W_R(t)$。$b$ 的平方根因子抵消换元，故 $R^2|\Phi_R-w|>D_R$ 时 $|\omega|\ge D$，得到第二类尾。要求带 $(1+L_R)^l$ 时，$L_R\le\sqrt{D_R}$ 的部分仅多付对数幂，其余用已经证明的第一类尾。证 (6)。

## 固定权重的传播函数

在 $b,Y$ 外部直积分中令
$$
                 U^2=L_R^2+R^2|\Phi_R-w|.
$$
对每个 $R,w$，$\cos(t\mathsf M)$ 在 $U$ 上有统一有限速度 $C$。确实先取有界光滑 $l(y)$ 逼近 $d_R(y)$，$|l'|\le1$，且 $l\ge R/8$ 在 $\phi'(y/R)$ 的支撑上。可先在高度大于 $R$ 截去再作小平滑。按[二位置传播](../cluster/tube.md#真长度以外的有限传播)，对内部质量平方的二重对易子记作 $\Gamma$，令 $A_l=\mu(l(Y+\cdot)^2)$，则
$$
       \Gamma(A_l)\le4A_l,\qquad
            \Gamma(\Phi_R)\le R^{-2}\mu(|\phi'((Y+\cdot)/R)|^2)
                                      \le C R^{-4} A_l .
$$
以 $\sqrt{x^2+\delta^2}$ 代绝对值，导数模至多一，故对 $A_l+R^2\sqrt{(\Phi_R-w)^2+\delta^2}$ 的角速度平方上盖为 $C A_l$，由真速度的 Cauchy 不等式及链式法则。再开平方得统一常数。按[内质量余弦传播](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md#质量波的有限速度)用指数热界后给光滑有界截断的传播，去逼近时在任意两带之间先留严格余量，逐点强收敛即可。外部 $Y$ 在整个证明中固定。

此函数直接控制给定权重的 Wasserstein 距离，
$$
        W_2(p,p_{R,w})\le C' U,\qquad \Lambda\le R+L_R .            \tag{7}
$$
确实令 $R A$ 为 $Y+x$ 离零、$R$ 两点中最近的一枚，$w'=\mathbb E_p A$。则
$$
        |w'-\Phi_R|\le C R^{-2}L_R^2,\qquad
            \mathbb E_p |x-R(A-w')|^2=L_R^2-|Y-Rw'|^2 .
$$
第一式因 $\phi$ 与实际的零一分类只可能在离两端都有距离至少 $R/4$ 时不符。第二式用 $\mathbb E_p x=0$。由第一段耦合得 $W_2(p,p_{R,w'})\le L_R$。将两个 Bernoulli 变量以共同均匀变量耦合，再各自减去均值，得
$W_2(p_{R,w'},p_{R,w})^2\le R^2|w'-w|$，合并即得 (7)。因此后续精确支撑中不改变 $w$。

## 取回有符号压力

由[负向选择 (3)](oneway.md#选择波与结论)，在 $I$ 上有严格正密度和有限上盖。取[图分解 (5)](../cluster/graph.md#质量平滑与长度截断)的 $n\ge m+2$，写 $I_{\rm op}=\sum_{j=0}^n F_j H^j$，$F_j=f_j(\mathsf M)$。这里 $I_{\rm op}$ 表恒等。$H^l F_j$ 对 $0\le l\le m$ 均为有界有限传播算子。令
$$
            z_R(w)=\sum_{j=0}^n F_j
                     \mathbf1_{\{U\le\sqrt{2D_R}\}}H^j Z_R(w).
$$
每个 $H^l z_R$ 都有 $U\le\sqrt{2D_R}+C_0$ 的精确支撑。用 $U$ 取等宽带分解，各个有限传播算子也保持 $1+U$ 的图并有一致上盖。因 $0\le w\le1,\ 0\le\Phi_R\le1$，有 $1+U\le1+L_R+R$。故 (6) 及 $U>\sqrt{2D_R}$ 时至少一类尾出现，给出
$$
      \int_I\sum_{l=0}^m
        \|(1+U)H^l(Z_R(w)-z_R(w))\|^2dw=O_N(R^{-N})
                                                       \quad(N>0).
$$
由 (7) 和 $\int_I N(Z_R)^2dw=O(1)$，将这项误差代入压力的原始三项质量图配对及 $8H$ 项，可得
$$
      \int_I|\mathcal J(z_R,z_R)-\mathcal J(Z_R,Z_R)|\,dw=o(1).
$$
具体地 $z_R$ 的每份 $\Lambda H^l$ 图在 $L^2(dw)$ 的上盖为 $O(R)$，误差在同一图为任意次 $O_N(R^{-N})$。双端展开后用 Cauchy 即可。$N(z_R)^2$ 也保持原有的 $L^1(I)$ 极限。

所以除掉测度趋零的一份可测例外集，对每个余下的 $w$，$\mathcal J(z_R,z_R)$ 有统一严格正下界，且 $N(z_R)$ 有统一上盖。在每个给定的 $R,w$ 下，再作传播半径不超过一的小时间余弦磨光，使波落在全部质量幂域且压力、$N$ 的误差任意小。可先取 Fourier 支撑紧的偶 Schwartz 近似单位，$H^l$ 图强收敛，所有波仍在共同的 $U$ 带上，故 $\Lambda$ 权也可带入。由 (7) 和 $d/2<\gamma$，磨光后仍在
$$
                    W_2(p,p_{R,w})\le(\log R)^\gamma
$$
的谱支撑内。最后去掉外部重数。对几乎每个 $(b,Y)$ 固定的内部波，归一化后都是 $U_X(R,w)$ 的可用测试，且
$(\|v\|+\|H^m v\|)^2\le 2N(v)^2$。逐外部坐标积分就给 (1)，常数只损失统一的因子。没有依赖全部质量幂同时具备统一上盖。

**剩余问题。** (1) 是在上游候选成立时，正的单磁压力所强迫的负面后果。尚未取得实际网在正测度权重集上的相反上界。这里得到对几乎所有权重的共同子列结论，未把它替换成每个指定权重上的全距极限。
