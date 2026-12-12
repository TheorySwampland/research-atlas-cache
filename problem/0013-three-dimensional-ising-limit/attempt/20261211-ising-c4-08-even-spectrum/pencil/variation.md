# 两簇的外部动量测度在正象限内按全变差收敛

本端 Lacia。采用[平面投影 (5)](../screen.md#有正欧氏时间间隔的测试)、[局域菱形的楔交 (4)–(5)](../../20261211-ising-kac-fold/modular/wedge.md#菱形的楔交)、[同楔乘积 (1)–(8)](../charge/product.md)、[压力滤波 (1)–(7)](../charge/filter.md)及其上游候选。先在任一实际切线上工作，不要求单切线有伸缩律。坐标及记号沿用压力滤波稿。$b$ 是 $v$ 平移，$G=bY$，$Y=i\partial_k$，$V_R=e^{-iRk}$，$\tau_R=\operatorname{Ad}V_R$，$H=\mathsf M^2=2ab-k^2$，$B$ 为把 $v$ 乘 $e^t$ 的推进生成元，内积右线性。

## 结论

取压力滤波稿的测试
$$
     c_R=Z_1\tau_R(Z_2)\Omega,\qquad x_R=X_1\tau_R(X_2)\Omega .
$$
要求对每个 $j=1,2$，$Z_j,X_j$ 具有**相同**的翻号奇偶性。两簇的奇偶性可以不同。特别允许四枚算子全为翻号奇，也允许 $c_R=x_R$。第二槽的 $X_2$ 保留推进 Gaussian，以使用同楔乘积。写 $E_R$ 为 $(b,G/R)$ 的联合谱测度，在谱空间中写坐标 $(\beta,g)$。置
$$
 \begin{gathered}
    \Phi(s_1,s_2)=(s_1+s_2,s_2),\qquad
           \mathcal O=\{\beta>g>0\},\\
       dn_j=\langle Z_j\Omega,E_b(ds_j)X_j\Omega\rangle,\qquad
       dp_j=\mathcal P(Z_j\Omega,E_b(ds_j)X_j\Omega).
 \end{gathered}
$$
按[滤波稿 (6)–(7)](../charge/filter.md#正紧-b-带的外变量)在正紧 $b$ 带定义外部压力测度 $d\pi_R=\mathcal P(E_R(d\beta,dg)c_R,x_R)$。对任一紧集 $D\Subset\mathcal O$，
$$
   \boxed{\begin{aligned}
   \|\langle c_R,E_R(\cdot)x_R\rangle-\Phi_*(n_1\otimes n_2)\|_{\rm TV(D)}
                                      &\longrightarrow0,\\
   \|\pi_R-\Phi_*(p_1\otimes n_2+n_1\otimes p_2)\|_{\rm TV(D)}
                                      &\longrightarrow0 .
   \end{aligned}}                                                    \tag{1}
$$
第一式不要求 Gaussian，也允许各簇的任意固定阶平移微分。第二式乘 $8\beta$ 即为内部 $\mathcal J$ 的版本。$\mathrm{TV}(D)$ 取限制到 $D$ 后的全变差。因此 (1) 对所有模不超过一、支在 $D$ 的 Borel 窗一致，允许随 $R$ 任意变化。两端为有限和时，只须各个交叉项逐簇同奇偶即可。

## 两端同时利用偶热衰减

设 $A_1,A_2$ 为有界的翻号偶算子，各自局域于半径 $r$ 的标准双锥，时心为零，空间中心横向相距 $R$，$r<R/8$。有
$$
 \boxed{\quad
    |\langle\Omega,A_1 A_2\Omega\rangle
          -\langle\Omega,A_1\Omega\rangle\langle\Omega,A_2\Omega\rangle|
             \le C (r/R)^{2p}\|A_1\|\|A_2\|
                      \qquad\text{某个 }p>1 .
   \quad}                                                           \tag{2}
$$
$p$ 取[平面投影 (5)](../screen.md#有正欧氏时间间隔的测试)中严格大于一的指数。由菱形的楔交识别，中心化后的 $A_j\Omega,A_j^*\Omega$ 都可用该估计，非 Hermitian 算子先拆成两份自伴元。故写 $D_0$ 为普通正时间能量，$A_j^\circ=A_j-\langle\Omega,A_j\Omega\rangle I$，则
$$
     \|e^{-tD_0}A_j^\circ\Omega\|
           +\|e^{-tD_0}(A_j^\circ)^*\Omega\|
                  \le C\min(1,(r/t)^p)\|A_j\|,\qquad t>0 .
$$
对空间中心先各自平移，所用常数不变。取
$$
   F(z)=
     \begin{cases}
       \langle(A_1^\circ)^*\Omega,e^{izD_0}A_2^\circ\Omega\rangle,
                                                   &\Im z\ge0,\\
       \langle(A_2^\circ)^*\Omega,e^{-izD_0}A_1^\circ\Omega\rangle,
                                                   &\Im z\le0 .
     \end{cases}
$$
在 $|\Re z|<R/2$ 的实段，两边由局域性相同，故在该段全纯接合，可直接用 Morera 定理。把热因子各分一半，在 $|z|=R/3$ 上得
$$
       |F(z)|\le C\|A_1\|\|A_2\|
                  \min(1,(r/|\Im z|)^{2p}).
$$
对 $\log|F|$ 用圆周次平均，$\int_0^{2\pi}|\log|\sin\theta||\,d\theta$ 有限，所以 $|F(0)|$ 仍有完整的 $2p$ 次幂。$F(0)=0$ 时直接成立，得 (2)。若直接平均模长，此处会损失所需的严格幂。

## 扩大的联合 Fourier 窗

先证普通测度。暂取四枚算子为紧局域、经小支撑光滑 Poincaré 卷积的有界元，不带 Gaussian，也不要求两槽在同一楔。假设 $Z_j$ 各有一份光向导数，即 $c_j=Z_j\Omega=b\,c_j'$，其中 $c_j'$ 仍是群光滑局域向量。令 $x_j=X_j\Omega$，$U_R(s,t)=e^{isb+itG/R}$，记
$$
    dm_R=\langle c_R,E_R(d\beta,dg)x_R\rangle,\qquad
    m=\Phi_*(n_1\otimes n_2),\qquad
    F_j(r,q)=\langle e^{ir b+iqG}c_j,x_j\rangle .
$$
Fourier 采用负相位。对 $T_0\ge R\ge1$ 且 $T_0/R^2\to0$，一致于 $|s|,|t|\le T_0$，
$$
    \boxed{\quad
     \widehat m_R(s,t)
       = F_1(s,t/R)F_2(s+t,t/R)
                   +O\left((\sqrt{T_0}/R)^{2p}\right).
      \quad}                                                       \tag{3}
$$
确实 $V_R^* G V_R=G+Rb$。故 $U_R(s,t)c_R$ 的第一簇由 $e^{isb+itG/R}$ 共轭，第二簇先由 $e^{i(s+t)b+itG/R}$ 共轭再横移 $R$。每一簇和它在另一槽中的对应算子，扣去各自的横移后共同满足定位上盖
$$
      |u|\le C,\qquad |y|\le C(1+T_0/R),\qquad
             |v|\le C(1+T_0+(T_0/R)^2).
$$
这是零旋转保持 $u$，使 $y$ 产生至多一次参数、$v$ 产生至多二次参数的位移。以同一推进令 $v$ 乘 $T_0^{-1/2}$，$u$ 乘 $T_0^{1/2}$，两簇均落在各自半径 $C'\sqrt{T_0}$ 的标准双锥中，中心相距仍为 $R$。两簇严格类空，故可将两槽中属于同一簇的因子排在一起。所得两个局域算子均为翻号偶，应用 (2) 即给 (3)。

另有
$$
 \begin{aligned}
     |F_j(r,q)|&\le C(1+|q|)/(1+|r|),\\
     |F_j(r,q)-F_j(r,0)|&\le C|q|/(1+|r|).
 \end{aligned}                                                       \tag{4}
$$
对 $|r|\le1$ 用普通范数和 $c_j'\in\operatorname{Dom}bG$。对 $|r|\ge1$ 将 $c_j=b c'_j$ 中的 $b$ 留在指数旁，按 $e^{itB} b e^{-itB}=e^t b$，有 $[B,e^{irb}]=r b e^{ir b}$。在矩阵元将 $B$ 移到两端，$B e^{iqG}c_j'=e^{iqG}B c_j'+q G e^{iqG}c_j'$，由 $e^{itB}G e^{-itB}=e^t G$。两值相减时 $e^{iqG}-I$ 用 $|q|$ 乘一阶 $G$ 图。全部输入只需固定有限阶的群光滑性。

由 $\widehat m(s,t)=F_1(s,0)F_2(s+t,0)$ 和
$$
      \int_{\mathbb R}\frac{ds}{(1+|s|)^2(1+|s+t|)^2}
                          \le C(1+|t|)^{-2}
$$
可得
$$
 \boxed{\quad
   \|\widehat m_R-\widehat m\|_{L^2([-T_0,T_0]^2)}
      \le C\left(T_0^{1+p}R^{-2p}
                  +\frac{\sqrt{T_0}}R(1+T_0/R)\right).
   \quad}                                                          \tag{5}
$$
首项是 (3) 乘面积的平方根。次项在乘积中逐因子使用 (4) 的差，得到分子 $C|t|R^{-1}(1+|t|/R)$，再用上述积分。特别 $T_0$ 可比 $R$ 多一份小正幂。这里需要 $p>1$。

## 由 Fourier 窗控制全部有界窗

取 $\chi\in C_c^\infty(\mathcal O)$，在 $D$ 的邻域恒一。固定 $q\in C_c^\infty(\mathbb R^2)$。推进与横向平移给
$$
 \begin{aligned}
    \left|\int(\beta\partial_\beta+g\partial_g)q\,dm_R\right|
                                    &\le C\|q\|_\infty,\\
    \left|\int(\beta/R)\partial_g q\,dm_R\right|
                                    &\le C\|q\|_\infty .
 \end{aligned}                                                       \tag{6}
$$
第一式微分 $e^{itB}q(b,G/R)e^{-itB}$，第二式微分 $V_h^* q(b,G/R)V_h$。矩阵元把导数留在外面，两端向量的 $B,k$ 一阶图范数对 $R$ 一致，因为推进不改变横距，$k$ 与横移对易。这些微分对紧支光滑窗也可在联合谱演算中直接验证。因 $\chi$ 的支撑上 $\beta$ 离零，换测试并用乘积法则即得
$$
       \|\partial_\beta(\chi m_R)\|_{\rm TV}
              +\|\partial_g(\chi m_R)\|_{\rm TV}\le C_\chi R .
$$
对 $\chi m$ 同样有固定上盖，先在 $s_j$ 上用单簇的推进微分，因 $\chi$ 还使两份 $s_j$ 均离零。上述导数先按分布读，有界泛函即为测度。

取一次积分为一的 Schwartz 函数 $\eta$，Fourier 支撑在 $[-1,1]^2$，用 $\eta_T(x)=T^2\eta(Tx)$。有限测度的平移差由两个导数测度的全变差和乘位移控制，在光滑测试上用线段积分即可。故
$$
     \|(I-\eta_T*)\chi(m_R-m)\|_{\rm TV}\le C_\chi R/T .
$$
对卷积后的部分在 $D$ 用 Cauchy 及 Plancherel。因 $\widehat\chi$ 迅降，$\|m_R-m\|_{\rm TV}$ 一致有界，乘 $\chi$ 后所需的 $[-T,T]^2$ 上二次范数至多是 (5) 在 $T_0=2T$ 的右端乘常数，再加任意次 $O_N(T^{-N})$。确实将 Fourier 卷积按 $\widehat\chi$ 的自变量在 $[-T,T]^2$ 内外分开，内区用一次范数，外区用频率面积的平方根乘迅降尾。于是取 $T=R^{1+\delta}$，得
$$
 \boxed{\quad
       \|m_R-m\|_{\rm TV(D)}=O_D(R^{-\delta}),
          \qquad
                0<\delta<\min\left(\frac{p-1}{p+2},\frac15\right) .
      \quad}                                                       \tag{7}
$$
(7) 限于已指定的紧定位及光向导数，常数可依赖四枚测试。

## 撤去紧支和光向导数

若第一槽的各枚算子居中，仍可按普通范数以一份光向导数逼近其真空向量。用[同楔单侧稿](../charge/side.md#从总光向导数取回单簇)末节的向内平移平均，紧支上取 $I-\int h_L(s)e^{isb}ds$，$h_L$ 为支在正轴的一次积分一的实光滑窗，宽度 $L\to\infty$。每个差可提出一份 $b$，所余是有限区间的平移积分。反楔用负方向。对给定的逼近误差，先固定 $L$，由普通双簇聚类
$$
     \lim_{R\to\infty}\|A_1\tau_R(A_2)\Omega\|
                             =\|A_1\Omega\|\,\|A_2\Omega\|
$$
可将单簇误差传到乘积的上极限。这里也可用 (2) 直接作用于各枚 $A_j^*A_j$。联合谱矩阵元的全变差至多为两槽向量范数的积。故逐端逼近即可。若第一槽有真空项，分离各簇的常数。缺一簇的波是固定波 $w$ 或 $V_R w$，在 $D$ 的联合谱投影范数趋零，由 $(b,G/R)\to(b,0)$ 或共轭后的 $(b,G/R+b)\to(b,b)$ 的共同谱演算即可。极限测度相应项也在 $D$ 外。

有推进 Gaussian 的普通测度先截到有限参数区间，算子范数尾由 Gaussian 的一次范数控制，一致于横移。每个截断后是同一紧区域内的群光滑有界元，或可在固定有限阶导数下用有限和逼近。撤去截断即得 (1) 首行。此处只得到收敛，不给一般逼近的速率。

## 压力的加权反对偶逼近

在 $b$ 的正紧带 $K$ 上，考虑包含 $D$ 的 $\beta$ 投影的情形。令 $\mathscr Z$ 为对于范数
$$
                  \|w\|_{\mathscr Z}
                     =\|(1+a)^{-2}(1+k^2)^2 w\|
$$
的完备空间，初域取有界平移动量带的向量。$a,k,b$ 强对易。它嵌入 $\mathcal H_{-2}(a)$，且
$$
     \|(1+H)^{-2}E_b(K)w\|\le C_K\|w\|_{\mathscr Z}.                \tag{8}
$$
这是[滤波稿 (7)](../charge/filter.md#正紧-b-带的外变量)的谱比较。任意具有至多四阶 $k$ 微分、二阶 $a$ 微分及相应混合微分均有界的算子，在 $\mathscr Z$ 上有界。确实其各 $k$ 导数在 $\mathcal H_{-2}(a)$ 有界，见[对楔代表的平移导数](../charge/product.md#对楔代表的平移导数)，再用 $k$ 的乘积求导法则至四阶。可先在光滑向量上验证再闭包。因此 $X_1$ 和 $\tau_R(X_2')$ 在该图有界，后一界与 $R$ 无关。对楔代表的 $k$ 微分只需将它移过复移的推进 Gaussian，因推进与横移对易。

每个 $P_j=\mathcal P x_j$ 在 $\mathscr Z$ 中。由[同楔乘积稿 (1)](../charge/product.md#结论)中压力的单簇物理定义，$\mathcal P x_j$ 在 $\mathcal H_{-2}(a)$ 中，且所有平移微分后的输入同样成立。又 $V_h^*Q V_h=Q+2hG+h^2 b$，$[a,[a,G]]=0$，所以 $V_h^*\mathcal P V_h=\mathcal P$，按反对偶读。微分至四阶给 $k^l\mathcal P x_j=\mathcal P k^l x_j$。具体可在 $Q a^m$ 的图中微分平移后的 $x_j$，由上述二次公式及 $k$ 的各阶平移图即可。同理 $b$ 可移槽。故所需的加权范数有限。

给定 $\epsilon>0$，可选与 $X_j$ 同楔同奇偶的紧局域有界群光滑算子 $Y_j$，使
$$
                         \|P_j-Y_j\Omega\|_{\mathscr Z}<\epsilon .
$$
先以有界联合动量带截断逼近，每一枚截断目标在 $\operatorname{Dom}k^4$。同楔紧局域有界群光滑元作用于真空在 Hilbert 空间复稠密，见[局域实空间](../net.md#局部实空间)。固定一枚横向小支撑光滑平移平均，可将普通逼近送至 $k^4$ 图逼近，随后将窗缩到点，且横移保持楔。最后作翻号投影，$\mathcal P$ 保持翻号。$k^4$ 图控制 $\mathscr Z$ 图，得所求。

按[同楔乘积 (1)](../charge/product.md#结论)，
$$
   \mathcal P x_R=X_1 V_R P_2+\tau_R(X_2')P_1 .
$$
两端替换为 $Y_j\Omega$ 的误差在 $\mathscr Z$ 为 $O(\epsilon)$，一致于 $R$。由于 $Y_1$ 与 $\tau_R(X_2')$ 对易，$\tau_R(X_2')\Omega=V_R X_2\Omega$，替换后的向量恰为
$$
                  d_R=X_1\tau_R(Y_2)\Omega+Y_1\tau_R(X_2)\Omega .
$$
用[滤波稿 (6)](../charge/filter.md#正紧-b-带的外变量)的外部表示，对任一支于 $D$、模至多一的 Borel 窗 $q$，有
$$
   \left|\int \overline q\,d\pi_R
          -\langle q(b,G/R)c_R,d_R\rangle\right|
          \le C_K\|(1+H)^2 c_R\|\,\|\mathcal P x_R-d_R\|_{\mathscr Z}
          \le C_K'\epsilon .                                      \tag{9}
$$
这里 $H$ 与外部窗强对易，$(1+H)^2 c_R$ 由平移多项式的 Leibniz 展开一致有界。该步骤不要求任意锐窗保持 $a^2$ 图。它正是使用 $\mathscr Z$ 而不只取 $\mathcal H_{-2}(a)$ 的原因。

右侧逼近的两个普通测度已由 (1) 首行在 $D$ 上按全变差收敛。故 $\pi_R|_D$ 在此范数下满足 Cauchy 条件。先在稍大紧片上使用这一结论，再用[滤波稿的光滑窗极限 (5)](../charge/filter.md#先在第一槽作-fourier-测试)辨认内部的唯一极限，得 (1) 第二行。这一步不需要为局域逼近赋予随 $R$ 变化的速率。

**范围。** 每一固定测试，在有限紧中心片上有共同定位及所需导数的一致上盖时，(1) 的全变差误差也按中心一次可积收敛。逐纤维用上面的证明，普通测度及压力测度在给定 $D$ 的范数均有一致上盖，后者由滤波稿 (6)–(7)。可测性可由稍大紧片上的连续测试的可数稠密表取得。未在无限总量上使用真空单位向量，也未对逐簇奇偶性不匹配的交叉测度声称同一估计。
