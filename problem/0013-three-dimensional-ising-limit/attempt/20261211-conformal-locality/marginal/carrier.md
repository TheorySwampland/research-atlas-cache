# 磁预解波的调制与反向速度

Lacia。三维最近邻临界自由态的一枚任意实际切线，沿用 02 [对楔磁窗 (2)–(5)][aperture]、[有界近似 (3)–(4)][tally]、[磁参数补偿 (5)–(8)][magnetic]，07 [转动的坐标 (2)][spin]和 02 [单磁角零点 (1)][angular]的候选输入。目的在于对一个指定的磁质量波作定量估计，输入为翻号奇。采用 $2ab=M^2+k^2$，$G(l)=\int l(x)\mu(dx)$ 是居中读数，$\mathcal J=MS$。取
$$
        v=J_X[(m^2+z)^{-j}],\quad j\ge1,\quad z\in K\Subset(0,\infty),
       \qquad B_q=\frac{2\mathcal J}{q^2+M^2},\quad q\ge2.
$$
$S$ 为有号静止自旋，$J_X$ 是单磁嵌入。$P_q=\mathbf1_{\{M\le C_0 q,\ |B_q|\le C_1\}}$，两个常数固定。下文 $C$ 可依赖 $K,j,C_0,C_1$。

## 结论

取 $\widehat l$ 光滑，支在足够小的固定零邻域。对任意 $\epsilon>0$，
$$
 \boxed{
      \|P_q(B_q G(e^{iqx}l)-G(xe^{iqx}l))v\|
                    \le C_\epsilon q^{-1/2+\epsilon} p_N(l).
     }                                                              \tag{1}
$$
$p_N$ 为有限个 Schwartz 半范数。只在 $P_q$ 后对含 $B_q$ 的项求范数。并且
$$
     \boxed{\qquad
       \|\mathbf1_{\{M\le C_0 q,\ |S|\ge T q\}}
                            G(e^{iqx}l)v\|
                       \le C e^{-cT}\|\widehat l\|_1,\quad T\ge2 .
           \qquad}                                                  \tag{2}
$$
第二式还允许 $l=1$，将 Fourier 一次范数按有限测度全变差读。第一式与 02 [固定倍数移动 (1)][slice] 的外变量计算相容，但这里不用把预解波声明为一枚固定紧楔测试。对 (1) 只用 $N$ 作用于有限频应力波的直接公式。

## 一块恒值片

先在单位变化的有限中心窗 $X_t=\sigma_t X,\ 0<t<1$ 及其 $dt$ 直积分工作。取 02 对楔磁窗 (2) 的 $\omega,\chi,B_+$，要求 $\chi=1$ 在横频零点一个固定邻域，$\operatorname{supp}\omega$ 在固定正紧段，消去充分多的低阶矩。写
$$
        w=J_{X_t} f_\omega,\quad
        f_\omega(m)=\int\omega(c)(m^2+c)^{-1}dc,\qquad
        u(b,k)=B_+(b)\chi(k)w.
$$
本段 $q$ 可在每个中心取 $q_t=e^t q$，以下省去下标，各谱带相应变动。取 $f(y)=e^{iqy}l(y)$。在 $1\le b\le2,\ |k-q|\le c_*$ 的盒中精确有
$$
       H_f u=bB_+(b)G(f)w,\qquad
       H_{yf}u=bB_+(b)G(xf)w ,                                    \tag{3}
$$
只要 $c_*$ 及 $\widehat l$ 的支撑半径都小于恒值片半径的三分之一。因为外横 Fourier 卷积的全部输入 $k$ 都在该片。$yf$ 的频率支撑不变。此处的 $H_f=b\int f(Y+x)\mu(dx)$ 采用实验室坐标。

## 扣掉 $a$ 乘横位置

令 $\mathsf P$ 是稍大的 $b,k$ 盒及 $M\le 2 C_0 q$ 的投影。用 02 有界近似 (3)–(4)，取 $n=q^\rho$，$\rho>0$ 任意固定小，令 $D_n$ 为该稿两份有界楔窗之差，$j_0(f)$ 为半光线 $T_{vv}$ 真空波。则在 $\mathsf P$ 上
$$
       H_f u=D_n j_0(f)+O(q^{-10}),\qquad
       H_{yf}u=D_n j_0(yf)+O(q^{-10}).                             \tag{4}
$$
消矩阶和磁点近似阶按 $\rho$ 选取。具体该稿 (4) 在改阶跃**以前**的证明只需固定阶窗半范数和输出能量的固定幂。这里 $E\le C q^2$，各个固定阶空间半范数至多为 $q$ 的固定幂乘 $p_N(l)$。远端截断可取 $q$ 的充分大固定幂，之后增大近似阶。$D_n$ 的算子范数及一次反向零旋转导数为 $O(n^2)$。以下先把 $p_N(l)$ 和所需的 $\omega$ 半范数归一化。

为避免对转移支撑的误解，在全实带直接用 $D_n$ 的固定高阶平移及一次 Lorentz 导数。两种 $F_\pm$ 各自具预定有限阶 Schwartz 半范数，故将转移 $\max(|\Delta a|,|\Delta b|,|\Delta k|)>C n$ 的部分平滑去掉，误差在预定固定次平移导数及一次洛伦兹导数的算子范数中为 $O(n^{-A})$，$A$ 预先任意。此后仍以 $D_n$ 记截后算子。$j_0(f),j_0(yf)$ 及其一次反向导数在固定负能量图仅花 $q$ 的固定幂，故 (4) 仍成立。于是测试输出盒时真空一端可只计
$$
        a'\le C q^2,\quad b'\le C n,\quad
        |k'|\le Cq\sqrt{b'},\quad M'\le C q\sqrt{b'}.
$$
在输入坐标里 $j_0(f)$ 的振幅为常数倍 $b'\widehat f(k')c_T$，$c_T$ 是静止自旋 $0,\pm2$ 的固定应力偏振标签，在 $db'\,dk'\,dM'/b'$ 规范中由有限中心窗的质量密度控制平方模。由
$$
         N=i(k'\partial_{b'}+a'\partial_{k'})+\mathcal J'/b'
$$
得到
$$
     |(N j_0(f)-a' j_0(yf))|
            \le C(|k'|+M')|\widehat f(k')|\,|c_T|
$$
按有限行平方和解释。这里 $i\partial_{k'}$ 正是乘 $y$。在上列带上，$M'$ 的有效长度至多 $C q\sqrt{b'}$，$|k'|+M'\le C q\sqrt{b'}$。故残差的范数至多 $C n^C q^{3/2}$，另两份未微分的半光线波至多 $C n^C q^{1/2}$。当 $q_t$ 随中心变化时，先在每个 $k'$ 用 $\widehat f$ 的移位二次积分，$\sup_t\int |\widehat f_t(k')|^2 dk'\le C$，质量密度仍在其后按中心合计。$b'\downarrow0$ 端由这些正幂可积。若先按负图计算，在转移截断以及较大平移带内测试，便可对光滑轨道导数使用这些普通图上盖。由一次算子导数给
$$
       \|\mathsf P(N D_n j_0(f)-aD_n j_0(yf))\|
                              \le C n^C q^{3/2}.                   \tag{5}
$$
这里展开为 $D_n$ 作用于上述残差，再加 $[N,D_n]j_0(f)-[a,D_n]j_0(yf)$。$n$ 的指数绝对有界，不随近似阶增长。

在 (5) 配外部光滑紧窗，支在 (3) 的小盒，内部限 $P_q$。这时 (4) 的第一份误差**不求导**，把 $N$ 移给测试，代价至多 $C q^2$，因 $|\mathcal J|\le Cq^2$ 且外变量导数有界。用 (3) 后 $i a\partial_k$ 消失，$i k\partial_b$ 只花 $C q$，故
$$
       \big\|P_q\{2\mathcal J G(f)-(M^2+q^2) G(xf)\}w\big\|
                          \le C n^C q^{3/2}
$$
在中心直积分成立。具体可将外测试选为 $b,k-q$ 的固定光滑函数，使 $B_+(b)$ 项积分为一。以 $q^2$ 代替 $k^2$ 只多付 $Cq$。除以 $M^2+q^2$ 并取 $\rho$ 充分小。

## 拆中心和补矩

如 02 [磁参数稿 (7)–(8)][magnetic]，取 $\omega_t(c)=\omega(e^{-2t}c)$，$q_t=e^t q$，$l_t(x)=l(e^t x)$，最初的 Fourier 支撑再收小固定倍。该处窗口 $\omega_t$ 可用 $t$ 的光滑 Fourier 展开，在系数上用前一节的不等式，有限阶半范数仍可和。$l_t$ 的处理相同，而 $q_t$ 仅平移外部 Fourier 频率，未对 $t$ 求导。换单位时 $M_t=e^t M,\ x_t=e^{-t}x$，所以 $B_{q_t}=e^{-t}B_q$，两项有同一系数。谱窗取稍大的固定常数，即得指定 $X$ 的估计。

对 $\partial_z^{j-1}(R_z-f_{\Theta_z})$，按该稿补矩。高阶近似单位宽 $q^{-\rho'}$，$\rho'$ 充分小，用于 (1) 的有限半范数代价可吸进 $\epsilon$，再升高矩数使底空间误差任意次小，因 $P_q B_q$ 已有界。补回的第 $A=2^i$ 档是 $\sigma_{-\log A}X$ 中乘 $O(A^{-2j+\delta_+})$ 的固定消矩测试。此时 $q'=q/A,\ x'=Ax$，$B_{q'}'=A B_q$。
对 $A\le\sqrt q$ 把 (3)–(5) 用于频率 $q'$、横窗 $l(x'/A)$，最后分部时限 $|B'_{q'}|\le C_1 A$。为写清宽度的依赖，$\widehat f$ 及其导数的二次范数现在分别至多 $C\sqrt A$ 和 $CA^{3/2}$，都允许乘原来的 $p_N(l)$。故 (5) 右侧改为
$$
     C n^C\big[(q')^{3/2}\sqrt A+(q')^{1/2}A^{3/2}\big]p_N(l),
                    \qquad n=(q')^\rho .
$$
第一项来自反向生成元减去 $a'$ 乘位置后的残差，第二项只来自 $[a,D_n]j_0(y f)$，此处 $A\le q'$。误差 (4) 中真空波的固定负图及其截尾、锐面应力测试的总变差、分部给测试的 $\mathcal J$ 因子新增的损失均至多为 $q'$ 的固定幂。先按这些阶数定大端截断，后增大近似阶和消矩阶，对 $F_\pm$ 的截断仍只多取 $\omega$ 的导数。误差可保持 $O((q')^{-10})$。以 $(q')^2$ 换 $k^2$ 的损失是 $O(q'A)$，亦在上盖内。除以 $(q')^2$ 再除以 $A$，得到
$$
           C (q')^{-1/2+\epsilon} A^{-1/2} p_N(l)
                             \le C q^{-1/2+\epsilon} p_N(l).
$$
乘回各档系数可和。对 $A>\sqrt q$ 直接用 $P_q B_q$ 和 $l,xl$ 的上盖，尾项为 $O(q^{-j+\delta_+/2})$。这就给出 (1)。

同一计算还给一个便于调用的蕴涵。保持原来固定的 $l$，在 (1) 左边改用 $l_H(x)=l(x/H)$，则
$$
     \|P_q(B_q G(e^{iqx}l_H)-G(xe^{iqx}l_H))v\|
                 \le C_{\epsilon,l} q^{-1/2+\epsilon}\sqrt H ,
                        \qquad 1\le H\le q^{1/4}.                   \tag{6}
$$
确实截止于 $A\le\sqrt{q/H}$，在上面主项的 $\sqrt A,A^{3/2}$ 处改为 $\sqrt{AH},(AH)^{3/2}$，仍有 $AH\le q'$，换回时除数仍为 $A$。近似单位误差额外至多付 $H$，由增大其矩阶支付。余档直接付 $C H (q/H)^{-j+\delta_+/2}$，因 $H\le q^{1/4}$ 和 $\delta_+<1/4$，这不超过 $C\sqrt{H/q}$。

## 角尾

最后证 (2)。先按 $l$ 的 Fourier 测度取频率 $Q=q+\xi\asymp q$。在 $M\le C_0 q$、$Tq\le |S|\le L$ 上，标量 $J_X R_{s^2}$ 本身没有这些自旋。取 $0<d<\min(1/4,\sqrt{\min K}/4)$。由 02 [角尾 (1)][angular]，$G(e^{iQx})J_X R_{s^2}$ 在每个这样的行 $m_0$ 可在 $\Re s\ge d$ 除以
$$
  \left(\frac{s-Q+i\operatorname{sgn}(m_0)M}
              {s+Q-2d+i\operatorname{sgn}(m_0)M}\right)^{|m_0|-2}.
$$
分母改变后零点未改，边界模为一。对整段向量再除以 $(1+s)^k$，$k$ 充分大，边界上由磁谱增长和读数的收缩性一致有界。在无穷远先固定 $L,q$，除去的因子一致趋一，故最大模上盖与 $L,q$ 无关。在各 $\sqrt z$ 的共同小圆盘，括号的模至多 $\exp(-c/q)$，因为分子分母的模平方差的绝对值为 $4(Q-d)(\Re s-d)$。乘回因子，用 Cauchy 求固定阶 $z$ 导数，放开 $L$，沿 Fourier 测度积分即得 (2)。负调制取横反射。

[aperture]: ../../20261211-ising-c4-02-entropy/pencil/aperture.md
[tally]: ../../20261211-ising-c4-02-entropy/pencil/tally.md
[magnetic]: ../../20261211-ising-c4-02-entropy/pencil/magnetic.md
[angular]: ../../20261211-ising-c4-02-entropy/front/angular.md
[spin]: ../../20261211-ising-c4-07-radial-comparison/commutator/spin.md
[slice]: ../../20261211-ising-c4-02-entropy/vertex/slice.md
