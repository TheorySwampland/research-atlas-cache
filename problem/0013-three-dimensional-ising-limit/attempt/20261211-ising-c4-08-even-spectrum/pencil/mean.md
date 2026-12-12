# 粗格滤子与局域应力的横移平均

本端 Lacia，条件证明。采用[热核宽度稿](window.md)、[实时间局域应力](../operator.md)、[壳与格质量稿](density.md)中的输入、03 [两份双代表](../../20261211-ising-c4-03-even-channel/segment/pulse.md#两份双代表)、[薄剖面分离](../../20261211-ising-c4-03-even-channel/seam/barrier.md)及全部候选上游。这里把谱截断的误差与粗格上的取样概率相乘。只需每枚固定阶的图常数。

## 结论

用[热核宽度稿 (1)](window.md#壳估计)的 $F_s,U(t)$，改取 $0<\alpha<1/3$，其余记号保持。$x=A\Omega=A'\Omega$ 为该稿同侧测试，$A$ 在右楔、$A'$ 在左楔。平移生成元为 $a,b,-k$，$K=\sqrt{2a}$，$R_x=A'-A$。取 $f$ 为光滑实平方，$0\le f\le1$，在 $[-2,2]$ 为一，支在 $[-3,3]$。取
$$
 p(u)=\exp(-(\log u)^2)\quad(u>0),\qquad p(0)=0 .
$$
给定粗格宽 $h$ 及阈值 $\lambda>0$，在 $I_j=[jh,(j+1)h)$ 上取常值乘子
$$
   F_j(z)= f((z-jh)/h),\qquad
      Z_j=\frac{H_{F_j}}{\lambda h},\qquad
   P_y=p(Z_j)\quad(y\in I_j).
$$
$P_y$ 只是一个正收缩。$r=e^{-s}$ 仍为热核宽度，$A_y=H_{g'((y-\,\cdot\,)/r)}$，$g$ 为标准 Gaussian 密度。记 $\|u\|_w^2=\int\omega(y-w)\|u_y\|^2dy$，$\omega(z)=(1+z^2)^{-1}$。固定 $\varphi\in C_c^\infty((0,\infty))$。对任意 $B,D\ge1$ 和 $\epsilon>0$，存在 $C_0,C$，使下列估计成立。取整数 $n\ge1$，
$$
  h=e^{C_0n}r\le e^{-t},\quad t\ge0,\qquad
      |\log\lambda|\le Bn,\qquad |\log(Sr^{3/2})|\le Bn,\qquad
            \tau=\log(Sr^{3/2}\sqrt\lambda).
$$
则有
$$
 \boxed{\quad
  \|P_y\varphi(K/S) A_y x\|_w
     \le C r^{-(1+3\alpha)/2}S^{-1-\alpha}
           e^{\epsilon|\tau|} \big(\sqrt{U(t)}+e^{-Dn}\big).
              \quad}                                                 \tag{1}
$$
与[热宽壳 (2)](window.md#壳估计)比较，在 $\tau$ 固定的带上无需 $n$ 的正幂。这里的代价是 $h/r$ 随 $n$ 增长。以下分步证明，最后用于[粗细两格的递推](block.md)。

## 局域 Hermitian 词的低动量

先在单位坐标。令 $C$ 是局域应力涂抹及其形式伴随在平移光滑域上的固定有限乘积之和，形式 Hermitian。所用窗在两个光向坐标中属共同的 Schwartz 有界集，横窗支在 $[-2,2]$，一次范数有界。允许固定有限阶的横向分布导数作用在涂抹上。以下上盖不要求横窗有一致的一阶导数。每份横导数都可由平移交换子移到两槽，各多花固定能量阶，见 [03 图估计 (2)](../../20261211-ising-c4-03-even-channel/seam/pair.md#不微分横向振幅的图界)。故 $C\Omega$ 的每一固定能量图范数均有共同上盖。一次保持 $u$ 的零旋转 $G$ 的图范数也有共同上盖，因微分窗只多固定坐标幂、平移导数和应力指标变换。这里 $G=bY$，$Y=i\partial_k$。

令 $\xi=(C-\langle\Omega,C\Omega\rangle)\Omega$，$D_0$ 为通常时间能量，$\mu$ 为 $\xi$ 的能动量谱测度。写 $\mathbf p$ 为两个空间动量。则
$$
   \int_{\{\mathbf p\in E\}}D_0\,d\mu\le C_1 |E|,
       \qquad \|\mathbf1_{\{b<z\}}\xi\|^2\le C_1 z^{1/8}
                  \quad(0<z<1).                                    \tag{2}
$$
证明第一式。若 $C$ 局域于半径 $R$ 的时空盒，则
$\Im\langle\xi,e^{i(uD_0-\mathbf v\cdot\mathbf p)}\xi\rangle=0$
在 $|\mathbf v|>C_2R+|u|$ 上成立。确实这是同一 Hermitian 词的真空交换子，两个盒类空时在共同域上逐次交换，闭图理由同[四格稿](soft.md#四份应力的统一上盖)。在 $u=0$ 求导，得
$$
   \int D_0\cos(\mathbf v\cdot\mathbf p)\,d\mu=0
                         \quad(|\mathbf v|>C_2R).
$$
一般窗可在两光向坐标上截到 $R$，保持形式 Hermitian，截尾在上述图上为任意逆幂小量。取 $R$ 为 $|\mathbf v|$ 的充分小固定倍，得到同一余弦变换在无穷远任意逆幂衰减且在原点有界。由 Fourier 反演，$D_0\,d\mu$ 向空间动量的推前与其中心反射的平均有一致有界密度。正性给第一式。

因空间维数二，沿 $0<D_0<z^{1/8}$ 的二倍壳用 $|\mathbf p|\le D_0$，每壳质量至多为上端的常数倍，合计 $O(z^{1/8})$。零能量是真空，已扣掉。$D_0>z^{-1/8}$ 由一次能量矩支付。在所余段的 $b<z$ 上，$k^2\le2ab\le C z^{7/8}$，另一空间动量至多 $z^{-1/8}$，并且 $D_0^{-1}\le z^{-1/8}$。用第一式至多付 $C z^{3/16}$，得 (2)。

设 $V$ 为单位，或为
$$
    V=e^{-i4Q a}e^{iH_\chi},\qquad Q\ge1 ,
$$
其中 $\chi$ 是非负光滑紧支剖面。$V$ 与 $b$ 对易。$H_\chi$ 与 $G$ 强对易，因保持 $u$ 的零旋转在 $u=0$ 只作纵向剪切，亦可用完整位置 $G=bY$ 的共同谱。由 $[G,a]$ 为横动量的常数倍，
$\|GV^*\xi\|\le C(1+Q)$。对任意长度 $M\ge1$ 的区间 $J$ 有
$$
       \left\|\frac1M\int_J e^{-iuk}V^*\xi\,du\right\|
                         \le C(1+Q) M^{-1/64}.                      \tag{3}
$$
确实用 (2) 去掉 $b<M^{-1/4}$，在其余部分 $Y$ 的图半范数至多 $C(1+Q)M^{1/4}$。以 $k$ 为实变量作向量值一维 Sobolev，$|k|\le M^{-1/2}$ 的质量至多 $C(1+Q)M^{-1/4}$。外侧用区间平均的 Fourier 乘子 $2/(M|k|)$。这给 (3)。不要求 $\chi$ 或其导数有共同常数。

## 粗格内的应力尾

取[热核宽度稿](window.md#改在正频率分割)正频率两侧窗 $\eta,\phi$ 的同一单位真空波 $v=B\Omega=B'\Omega$，$B$ 在右楔，$B'$ 在左楔。两份均可用 $T_{yy}$ 或它的一次横导数。单位横窗支在 $[-2,2]$，$\|H\|_1\le1$。取 $Q\ge2$，将 $B$ 在两光向坐标的无穷端截到 $2Q$，$Q$ 内保留，记为 $B_Q$。平坦原点保留。则
$$
       \|(B-B_Q)\Omega\|+\|(B_Q-B')\Omega\|\le C_N Q^{-N}
                    \quad\text{对每个固定 }N .
$$
$b v$ 的范数有共同上盖。以上结论及 (2) 对 $B,B_Q,B',B-B_Q$ 或 $B_Q-B'$ 的任一固定长度 Hermitian 词有共同的图常数，不依赖 $Q$。取[热宽稿单格的分离剖面](window.md#单格的谱截断)，法向位移 $-4Q$，平台高与半宽 $C Q$，对应酉即上文 $V$。$B_Q$ 和 $B'$ 都与 $V\mathcal W V^*$ 对易，$\mathcal W$ 为右楔代数。此处对闭涂抹及伴随取强对易，可按该稿对盒及楔的两次从属分别验证。

搬回原坐标 $(u/\delta,v_{\rm long}/L,(z-c)/\sigma)$，$\sigma=\sqrt{\delta L}$。随中心 $c$ 的真空波写作 $U_c v$，各涂抹及位移仍沿用 $B,B',V$ 等字母。注意 $V$ 搬回后法向位移为 $-4Q\delta$，平台高与半宽分别为 $C Q L,C Q\sigma$。在一枚粗格 $I_j$ 中取 $z_j=P_y x$，$c=y+c_0$，$c_0$ 在该格固定。令 $M=h/\sigma\ge1$。由 [03 双代表稿 (3)](../../20261211-ising-c4-03-even-channel/segment/pulse.md#两份双代表)，有
$$
        z_j=A_j\Omega=A'_j\Omega,\qquad
              \|A_j\|+\|A'_j\|\le C_x .
$$
确实 $p$ 在两个半平面以相应的对数支延拓，边值是 Schwartz，取正、负半轴的 Fourier 核分别作用在两个代表的共轭轨道上。$F_j\ge0$ 使各酉按所需方向保持对应楔。

下面用横线上标 $j$ 表按 $y\in I_j$ 作归一平均。若 $T=B-B_Q$，$T$ 与 $A'_j$ 强对易，故
$$
     \|T z_j\|^2
         =\langle A_j'^*A'_j\Omega,T^\dagger T\Omega\rangle ,
$$
$\dagger$ 表平移光滑域的形式伴随。应用 (3) 中 $V=1$ 的版本，得到
$$
    \overline{\|T z_j\|^2}^{\,j}
       \le \|T\Omega\|^2\|z_j\|^2+C_x M^{-1/64}.                     \tag{4}
$$
公式右侧的 $\|T\Omega\|$ 可取共同上盖，逐标签常数一致。若 $T=B_Q-B'$，改成 $V z_j$。因为 $T$ 与 $V A_j V^*$ 及其伴随对易，
$$
      \|T V z_j\|^2=
            \langle A_j^* A_j\Omega,V^*T^\dagger T\Omega\rangle .
$$
所以 (4) 对 $T V z_j$ 仍成立，余项多一个 $1+Q$。在此应用 (3) 时，$V^* T^\dagger T\Omega$ 的中心 $c$ 是把整份单位向量作共同横移，$I_j$ 的长度在新单位恰为 $M$。对混合两楔之和不要求整个和的本质自伴，先把两项作用于 $V A_j V^*\Omega$ 后分别移序，再在真空上作有限积即可。

另对固定整数 $N\ge1$ 及 $T=B_Q,B'$ 各自有
$$
   \overline{\||T|^{N+1} z_j\|^2+\||T|^{N+1} Vz_j\|^2}^{\,j}
                  \le C_x\big(\|z_j\|^2+(1+Q)M^{-1/64}\big).        \tag{5}
$$
这只是把 (4) 的真空词改为 $(T^\dagger T)^{N+1}$。作用于 $z_j$ 时按两楔分别使用对侧代表，作用于 $V z_j$ 时都用 $V A_j V^*$。共同域上的有限积与闭算子的谱平方在真空上一致，移序到上述向量靠强对易。

对任意 $R\ge2$，将精确差写为
$$
 (A'_j-A_j)U_c v
       =(B-B_Q)z_j+(B_Q-B')(1-V)z_j+(B_Q-B')V z_j .
$$
在中项对 $B_Q,B'$ 分别于 $R$ 作右谱截断，谱尾按 (5) 付 $R^{-N}$。两端按 (4) 和截尾的真空界。又因 $p$ 与位移剖面强对易，
$$
 \|(1-V)z_j\|
   \le 2\sqrt{d_x(c;C Q L,C Q\sigma)}
                        +C_x\sqrt{Q\delta}\,(1+\kappa),
      \qquad \kappa=(\lambda h^3)^{-1/2},
$$
其中 $d_x$ 如[热宽稿 (5)](window.md#单格的谱截断)。确实
$\Gamma(Z_j,Z_j)\le C\kappa^2 Z_j$、$\Gamma(P_y,P_y)\le C\kappa^2$，用 $|f'|^2\le C f$ 和 $\sup_{z>0}\sqrt z|p'(z)|<\infty$。因此 $\|\sqrt a z_j\|\le C_x(1+\kappa)$，再用小平移即可。合并得
$$
 \begin{split}
  \left(\overline{\|(A'_j-A_j)U_c v\|^2}^{\,j}\right)^{1/2}
     \le C_{x,N}\Big[&
       (Q^{-N}+R^{-N})\|z_j\|+
                     (1+Q)M^{-1/128}\\
        &+R\sqrt{\overline{d_x(c;C Q L,C Q\sigma)}^{\,j}}
             + R\sqrt{Q\delta}\,(1+\kappa)\Big].                    \tag{6}
 \end{split}
$$
本页只用固定的 $N$。注意 $\|z_j\|$ 在 (6) 第一项出现，若把它换成一会失去下面的估计。

## 从粗格条件回到壳前乘子

写 $S=\sqrt2 P^{3/2}$、$\delta=P^{-3}$、$l=L/P$，取 $J$ 充分大，再取 $C_0$ 充分大。先看
$$
                     e^{-Jn}\le l\le e^{Jn}.
$$
此时 $|\log(Pr)|\le Bn+1$，$\sigma/r$ 与倒数至多 $e^{C(J+B)n}$。对每枚固定光滑紧支于正轴的乘子 $\psi$，有
$$
 \|[\psi(K/S),P_y]\|\le C_\psi\kappa/S,\qquad
 \|P_yR_xU_c v-(A'_j-A_j)U_c v\|\le C_x(\lambda h L)^{-1}.          \tag{7}
$$
第一式由 $\Gamma(P_y,P_y)\le C\kappa^2$ 得出。将 $K^2$ 用 $e^{iuP_y}$ 共轭，按非负二次式的判别式，
$|\langle v,[K^2,P_y] v\rangle|\le C\kappa\|Kv\|\|v\|$。在两槽代入 $(1+K^2/S^2)^{-1}$ 后极化，给该预解式与 $P_y$ 的交换子上盖 $C\kappa/S$。$\psi(K/S)$ 是预解式的光滑函数，按 Fourier 反演得结论。第二式用 $A_j,A'_j$ 的两份 Fourier 表示，只需将内侧酉对真空波的作用换成恒等。误差按 $p$ 的两份半轴核的一阶绝对矩，乘 $\|Z_j U_c v\|$，后者至多 $C/(\lambda h L)$，因 $H_{F_j}\le b$ 且搬回时 $b$ 除以 $L$。

按 (1) 的权将 (6) 对所有粗格加平方，$h\le1$ 使同一粗格上的权可比。由 $p(u)^2\le C\min(u,1)$ 及 $F_j$ 的有限格支撑，
$$
  \int\omega(y-w)\|P_yx\|^2dy
          \le C\lambda^{-1} F_{-\log h}(\lambda;w)
          \le C\lambda^{\alpha-1}U(t).
$$
位移项按[热宽稿 (7)](window.md#固定宽度窗内合格)用 $C Q\sigma\le e^{-t}$，$c=y+c_0$ 只使权中心平移。故记 $\gamma_0=1-\alpha$，从 (6) 和 (7) 得
$$
 \begin{split}
  \|P_y\psi(K/S)R_xU_{y+c_0} v\|_w
   \le C_{x,N}\Big\{&
   \big[(Q^{-N}+R^{-N})\lambda^{-\gamma_0/2}
                 +R Q^{\gamma_0}(L\sigma)^{\gamma_0/2}\big]\sqrt{U(t)}\\
   &+(1+Q)(\sigma/h)^{1/128}
       +R\sqrt{Q\delta}\,(1+\kappa)
               +\kappa/S+(\lambda h L)^{-1}\Big\}.
 \end{split}                                                         \tag{8}
$$
每一项中 $Q,R$ 均可取至 $e^{C(J+B+1)n}$，只须最后在 $C_0$ 中留足余量。尤其第二行可小于 $e^{-D_2 n}$，$D_2$ 为任何预定常数。确实 $\log(h/\sigma)$、$\log(S/\kappa)$、$\log(\lambda h L)$ 及 $\log S$ 均至少为 $C_0 n-O((J+B+1)n)$。

取充分小的固定 $\eta_0>0$，令
$$
   Q=R=2\exp(\eta_0|\log(\lambda L\sigma)|),
       \qquad N\eta_0>1 .
$$
则 (8) 第一行至多为
$$
    C_{x,N}(L\sigma)^{\gamma_0/2}
                e^{2\eta_0|\log(\lambda L\sigma)|}\sqrt{U(t)} .
                                                                    \tag{9}
$$
这里用的是同一粗格上 $\|P_yx\|$ 的平均。若应用未乘粗格滤子的谱尾，需要按 $U(t)$ 的大小另选截断，不能得到 (9)。

## 两侧都按一次范数

用[热宽稿 (3)](window.md#改在正频率分割)的正频率重写法，取横窗
$$
        f_y(z)=r^{3/2}\zeta(z-y)g'((y-z)/r),
$$
$\zeta$ 为在 $[-1,1]$ 等于一、支在 $[-2,2]$ 中的固定光滑窗。对 $\varphi(K/S)$ 的支撑选足够窄的初始法向窗，使紧支窗的 Fourier 变换在相应紧带离零。把该稿证明中的左端先除以这个非零乘子，再乘 $\varphi(K/S)$，最后在最左边加 $P_y$。因此
$$
 \begin{split}
 P^{5/2}r^{3/2}\|P_y\varphi(K/S) A_y x\|_w
       \le C_x P^{-1/8}
       +C\int_{l\ge P^{-3/2}}
            \|P_y\psi(K/S)R_x J_L(f_y'')\|_w \frac{dl}{l}
 \end{split}                                                         \tag{10}
$$
其中 $\psi$ 为一枚固定光滑紧支于正轴的乘子。确实 $\Pi$ 与 $P_y$ 对易，在右端可去掉，原稿将 $\chi,m$ 两个乘子移过 $R_x$ 的步骤不变。$\zeta$ 所去尾由 $\|bx\|$ 和 Gaussian 支付。所有误差都先在加 $P_y$ 以前估计。

在 $\sigma\le r$ 时按 $c_i=y+i\sigma$ 周围宽度 $\sigma$ 分片，取[热宽稿合格段](window.md#固定宽度窗内合格)的 $e_i=\sigma^{-1/2}\|(f_y'')_i\|_1$。则 $\sum_i e_i\le C(r/\sigma)^{1/2}$。在 $\sigma>r$ 时先分部一次，把 $f_y''$ 改为 $f_y'$，在应力涂抹上多一次横导数。新单位上这多花 $1/\sigma$，故可取 $e_i=\sigma^{-3/2}\|(f_y')_i\|_1$，$\sum_i e_i\le C(r/\sigma)^{3/2}$。两种情况下，$J_L$ 的每一份都是 $e_i l^{-1/4}U_{c_i}v_i$，$v_i$ 满足前节的共同上盖，包括一次横导数的版本。对固定 $i$，单位横窗与 $y$ 无关。两种情况都直接用三角不等式，避免将 $P_y$ 与反向零旋转交换。

置 $z_*=\sigma/r$。中段把 (9) 乘以上述两种系数，$L\sigma=l^{3/2}$，且
$$
        l=(Pr)^2 z_*^2,\qquad
           \lambda L\sigma=e^{2\tau}z_*^3/2 .
$$
故除 $\sqrt{U(t)}$ 外，纵宽积分至多
$$
 C (Pr)^{(2-3\alpha)/2} e^{4\eta_0|\tau|}
     \int_0^\infty z_*^{(2-3\alpha)/2}
           \min(z_*^{-1/2},z_*^{-3/2})
              e^{6\eta_0|\log z_*|}\,\frac{dz_*}{z_*}.
$$
取 $6\eta_0<(1-3\alpha)/2$ 且 $4\eta_0<\epsilon$，两端可积。因 $|\log z_*|\le C(J+B+1)n$，预取 $D_2$ 充分大，(8) 第二行的贡献不超过 $C(Pr)^{(2-3\alpha)/2}e^{-Dn}$。

在大端 $l>e^{Jn}$ 直接用[热宽稿 (3)](window.md#改在正频率分割)付 $O(e^{-Jn/4})$。小端 $P^{-3/2}\le l<e^{-Jn}$ 已有 $\sigma\le r$。此时先去掉 $P_y$ 和 $\psi$，单格用[热宽稿 (5)](window.md#单格的谱截断)取 $m=\lceil|\log l|\rceil,\ D_1=2$ 及粗界 $d_x(c;u,h')\le C_x u h'$。乘 $l^{-1/4}$ 和 $(r/\sigma)^{1/2}$ 后，所得上盖为
$$
       C_x(Pr)^{1/2}(1+|\log l|)^{4d+1}
                                  \big(l^{1/4}+\delta l^{-1/2}\big).
$$
积分至多 $C_x(Pr)^{1/2}(e^{-Jn/5}+P^{-2})$。先取 $J$ 充分大，再固定 $D_2$，最后取 $C_0$，使余项全部进入所需指数误差。除以 (10) 的前因子即得 (1)。

上述证明允许 $w$ 为随标签可测的横移中心。此时在 (10) 令 $y=w+u$，按公共参数 $u$ 积分，粗格的划分和横移平均可在各标签内分别进行。标签加总只用式中共同上盖和 $U(t)$ 中允许的平移。
