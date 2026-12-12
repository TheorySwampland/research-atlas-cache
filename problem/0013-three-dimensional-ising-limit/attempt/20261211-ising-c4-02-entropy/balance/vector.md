# 每枚切线的完整两光线等式

ising-c4-02，Lacia。候选稿。复用 ising-c4-07 的[软极限](../../20261211-ising-c4-07-radial-comparison/metric/soft.md)、[任意输出](../../20261211-ising-c4-07-radial-comparison/global/angle.md)、[逐角余项](../../20261211-ising-c4-07-radial-comparison/global/residue.md)和[完整等式](../../20261211-ising-c4-07-radial-comparison/global/vector.md)。这里将其不变概率换成单枚切线全轨道的平滑有限测度截断。本端所需前提为[有界剖面](ward.md)、[单纤维接触](zero.md)、[变质量有理式](rational.md)、[任意输出的平滑截面](angular.md)及[任意切线的偶零质量排除](massless.md)。以下高自旋和大动量论证无需[能量稿](energy.md)的二重对易子输入。

## 结论

在任意指定的 $X$ 上，取 $b_{\rm null}>0$ 的光向内部表示，限于翻号偶扇区。由零质量排除，可只在 $M>0$ 作静止标架。写 $z=iM$，$R(v)=(v-z)/(v+z)$。记 $\mathfrak r$ 为横反射，$\mathscr R(v)$ 为先作用 $\mathfrak r$ 再在整数静止自旋 $j$ 上乘 $R(v)^j$ 的酉。换标架约定同 07。这个酉只由物理 Poincaré 表示和横反射决定，与质量测度的支配选择无关。令 $\nu(q)=I-\mu(q)$，$P=I-\mu(\{0\})$，略去下标 $X$。则
$$
 \boxed{\quad
      PJ_t=J_t,\qquad PJ_w=J_w,\qquad u_X(M)=0\quad(D_X\text{ 几乎处处}).
 \quad}                                                             \tag{1}
$$
对 $qr\ne0$，$v=q+r$，有整个内部空间中的等式
$$
       \boxed{\quad
      \frac{\nu(q) Z_r}{q^2}
                  -\mathscr R(v)\frac{\nu(r) Z_q}{r^2}
                   =\mathcal E(q,r).
       \quad}                                                       \tag{2}
$$
$\mathcal E$ 只取值于两份真实剪切标号的像之和，按[真实质量测度](dispersion.md)的两行压缩为
$$
     [\mathcal E(q,r)]_+
          =\frac{v z}{(v+z)^2(q-z)(r+z)},\qquad
     [\mathcal E(q,r)]_-
          =\frac{-v z}{(v-z)^2(q+z)(r-z)} .
$$
$v=0$ 只取连续值。由 $q\to0$ 得
$$
 \boxed{\quad
      Y_r^\natural=\mathscr R(r) N_r,\qquad
      Y_r^\natural=\frac{r^2}2\kappa Z_r+
             \frac{r^2}{M^2+r^2}(v_r-2r v'_r),\quad N_r=\nu(r)Z .
 \quad}                                                             \tag{3}
$$
特别地，[余项稿 (2)](angular.md)中的全部 $a_j$ 都消失。等式本身不排除 $N_r\ne0$。

## 时间标签的正规化

在整条轨道 $X_s=\sigma_sX$ 上用 $ds$ 作直积分，保留 $s$ 标签。允许同一切线出现多次。按[有限窗稿](ward.md)，平移、Lorentz 群、增广网、$\mu,\kappa$ 逐纤维给出，实数伸缩经过单位换元后一并平移标签，这在无限总质量的直积分上是强连续酉。$M>0$ 处按[任意自旋稿](angular.md)的 Mackey 约定得到 $dM$ 乘共同重数空间。此处不向 $S$ 推前，也不需 $\int_{\mathbb R} b(X_s)ds<\infty$。

取任意实 $\zeta\in C_c^\infty(\mathbb R)$，以 $\zeta(s)\Omega_{X_s}$ 为真空截面，$\zeta J_j$ 为相应质量嵌入，记 $J_{j,\zeta}$。三列由[有限窗 (3)](ward.md)均有 $L^2(dM)$ 上盖。不妨让两个剪切列对应的共同谱密度为 $w_\zeta(M)$，即采用时间权 $\zeta^2 ds$。令 $h_\zeta(M)$ 为 $P_2J_{t,\zeta}$ 的重数向量，其中 $P_j$ 是自旋投影。$P_2J_{w,\zeta}=i h_\zeta$，$\|h_\zeta(M)\|^2=w_\zeta(M)/2$。在 $w_\zeta=0$ 的部分，后文不除以它。

## 高自旋消去

令 $S(q,r)=r^2\nu(q)Z_r$，以下在直积分中只使用 $S_\zeta=\zeta S$。正质量上的任意自旋输出及逐侧多项式，按[任意自旋稿的有限截面核验](angular.md)和 07 逐角余项稿，给 $j\ne2$ 的正行
$$
 \begin{split}
 &P_j S_\zeta(q,r)-R(v)^j P_j\mathfrak r S_\zeta(r,q)\\
   &=a_{j,\zeta}(M)\left\{(-1)^j(q^2-z^2)R(q)^j+r^2
        -R(v)^j((r^2-z^2)R(r)^{-j}+(-1)^j q^2)\right\}.             \tag{4}
 \end{split}
$$
$j=0,1$ 时右侧零。$j=2$ 时除同样的一项外，加
$$
             h_\zeta(M)\frac{q^2r^2}{(v+z)^2}
                        \left(\frac q{q-z}-\frac r{r+z}\right).     \tag{5}
$$
确实在 07 有理稿的逐侧消去前，真实剪切第一行是 $h_\zeta(M)r/(r+z)$。作同一消去，已定系数给 (5)，未定极点按 07 逐角余项稿中 $j=2$ 的恒等式归到 (4)。负行由横反射给出。没有要求 $a_{j,\zeta}(M)$ 为常数。

使用 07 [完整等式的高自旋段](../../20261211-ising-c4-07-radial-comparison/global/vector.md)时，须有统一的实分布阶数。对总动量紧片固定一次足够阶的 Sobolev 估计，在每个静止自旋行取值。对总动量求导会在相对变量上付同数目的群导数，固定自旋特征标仅改变常数，伸缩导数改为以 $\zeta^{(l)}$ 为中心截面，所有这些向量有限。因此实因果分裂时在相对变量取 Taylor 截断的阶数可在各 $j$ 上统一。对每个正质量紧片可将静止质量限制在二幂段，按伸缩搬运到固定片。伸缩把 $\zeta$ 换为同一函数的时间平移，$\|\zeta^{(l)}\|_2$ 及有限窗的质量上盖都不变。因此在所有正质量上也能选同一阶数。各段用同一个固定阶的光滑分割，或者逐个只在该开段的内核上计算。分裂差的点支撑多项式次数仍有统一界。

于是守恒后点支撑的角动量有共同上限。对超过上限的行，按 [07 软极限 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/metric/soft.md)，第一侧在 $q\to0$ 是 $O(q^2)$。该稿唯一用平均谱的步骤是中间应力真空波在紧带上除去 Cauchy 分母的范数，用 $\zeta$ 所给有界密度上盖即可。其它能带估计对实际切线一致。故可沿用 07 的同余论证，$q=0$ 时 $a_{j,\zeta}(M)(r^2-z^2)$ 被 $(r-z)^j$ 整除，迫使这些 $a_{j,\zeta}=0$。这里只剩有限个 $j$，不要求其重数有限。

对留下的 $j\ge2$ 有
$$
                 \int_0^L\|a_{j,\zeta}(M)\|^2 dM\le C_{j,\zeta} L .
                                                                    \tag{6}
$$
确实在 $L/2<M<L$ 取[任意自旋稿 (4)](angular.md)中的 $r=L$，$|F_j|\ge j^2-2$，而 $\zeta N_L,\zeta Y_L^\natural$ 的范数都至多 $C_\zeta\sqrt L$。这由[零动量稿 (2)](zero.md)及 $W_L$ 的显式系数上盖即可，不用全测度上的能量。按二幂求和得 (6)。

## 大总动量

在 07 完整等式稿中取同一测试 $\varphi$，$g(x)=\int\varphi(q)e^{iqx}dq$ 光滑紧支且支撑避开零点。先固定 $\zeta$，令
$$
  X_v=\int\varphi(q)S_\zeta(q,v-q)dq,\qquad
  W_v^*=\int\varphi(q)S_\zeta(v-q,q)dq,\qquad
  T_v=X_v-\mathscr R(v)W_v^* .
$$
$W_v^*$ 仅为向量名。因[偶零质量排除](massless.md)，(4)–(5) 及负行已经覆盖整份输出。由 (6)，所有原来用 $dM$ 可积性的步骤可改为按二幂求和。具体地，对固定 $j$，$(s^2-z^2)R(s)^{\pm j}$ 减去多项式后的有限部分为 $M^{2+l}/(s\pm iM)^l$ 的常数倍和。$M\le1$ 时上盖为 $C_j M^2$，$M>1$ 时先对 $q$ 扣至二次 Taylor 项，再积 $\varphi$，得到 $C_{j,\varphi}/M$。二者都可乘 $a_{j,\zeta}$ 后在全质量取二次范数。含 $v-q$ 的部分逐质量趋零，故强趋零。(5) 的处理按 07 真实方向的同一分式，$h_\zeta$ 有界即足够。这样 $T_v$ 一致有界，且各行都有所述极限。

另外两项的步骤只用真实 $\zeta$ 波的范数。$\|\zeta v_q\|\le C_\zeta\sqrt{|q|}$，$\|\zeta\kappa\partial_r Z_r\|\le C_\zeta r^{-5/2}$（$r>0$）由[显式尾 (3)](zero.md)对参数求导给出。$G(g)=\int g(x)\mu(dx)$，$|G(g)|\le C_g\min(1,\kappa)$。因此如 07 完整等式稿 (3)–(5)，
$$
 \begin{split}
    \operatorname{av}_{[L,2L]} W_v^*
          &\longrightarrow -\int\varphi(q)q^2P\,\zeta v_q\,dq
                                  \qquad\text{强收敛},\\
    X_v&=-v^2 G(g)\,\zeta Z_v+O_\zeta(v^{-1/2}),\qquad
                         X_v\rightharpoonup0 .
 \end{split}
$$
第一式分出 $G(e^{ivx} g''(-x))\,\zeta Z$，在 $x\ne0$ 上的指数平均和 $Z$ 的正长度尾给出强趋零。$W_v^*$ 有界，故 $X_v$ 由 $T_v$ 的有界性亦有界。再由固定正长度以上 $\Pi_\delta Z_v$ 指数衰减和零长度部分被 $G(g)$ 消去即得弱极限。此处有界性用的是整个向量，不能只由几个应力压缩得出。

## 真实方向和其余角动量

对 $T_v$ 的大动量平均在输出端取 $J_{t,\zeta}^*+iJ_{w,\zeta}^*$，$\mathscr R(v)$ 强趋 $\mathfrak r$，故如 07 稿，
$$
             [P\,\zeta v_q]_{-,\zeta}
                         =-C_{\zeta^2}(-q,M) .
$$
先取 $\varphi q^2$ 测试，利用所有此类 $g$ 说明差乘 $q^2$ 是动量多项式。在任意正质量紧带，该量在无穷处为 $O(|q|^{5/2})$、在原点 $o(q^2)$，故为零。这里 $C_{\zeta^2}$ 使用时间权 $\zeta^2 ds$，因为输出和输入各带一次 $\zeta$。写其第二极点系数为 $u_\zeta(M)$。按横反射取偶、奇部，得到
$$
 \begin{split}
    J_{t,\zeta}^*P J_{t,\zeta}\,\frac{q^2}{M^2+q^2}
             &=(w_\zeta+u_\zeta)\frac{q^2}{M^2+q^2},\\
    J_{w,\zeta}^*P J_{w,\zeta}\,\frac{Mq}{M^2+q^2}
             &=(w_\zeta-u_\zeta)\frac{Mq}{M^2+q^2}.
 \end{split}                                                       \tag{7}
$$
这两条分式族在 $L^2(dM)$ 中分别稠密张成，按 07 稿的 Stieltjes 唯一性即可。左侧为有界算子，夹在零和 $w_\zeta$ 的乘法算子之间。右侧两份乘子初始仅局部平方可积，但极大乘法算子闭，且等式在稠密线性张成上成立。任意 $L^2$ 向量以该张成逼近，左边作用后强收敛，故闭性给乘子全域有界。于是 $0\le w_\zeta\pm u_\zeta\le w_\zeta$ 几乎处处，$u_\zeta=0$。正性又给 $PJ_{t,\zeta}=J_{t,\zeta}$ 和 $PJ_{w,\zeta}=J_{w,\zeta}$。

现在大动量平均的完整极限是 $\mathfrak r\int \varphi(q)q^2\zeta v_q\,dq$，全部由 (5) 的极限给出。因此 (4) 的剩余极限为零。在每一正质量紧带，这使
$$
          a_{j,\zeta}(M)(q^2-z^2)R(q)^j
$$
成为 $q$ 的多项式。对 $j\ge2$，它在 $q=-z$ 有不可消的极点，除非 $a_{j,\zeta}=0$。可先在重数各行作为 $L^2$ 值多项式，再取可数实插值点和共同满测集读出。故在整条轨道直积分中，(4) 的项全部消去，只留 (5) 和相反行。

## 回到指定纤维

$\mu,\mathscr R(v),M$ 均与中心乘法对易。对 $\mathscr R(v)$，在质量静止标架上是小群作用接反射，也可在适配外部表示中用可测分段常值群参数先逼近，故与全部时间标签对易。取一份有非空开区间 $\zeta\ne0$ 的实截面。对可数非零有理 $q,r$，以及 $J_{j,\zeta}$ 的固定可数稠密质量测试，逐纤维拆回 $ds$ 几乎处处。单纤维上 $v_q$ 范数连续，$\nu(q)$ 和 $\mathscr R(v)$ 强连续，$Z_r$ 总在 $\nu(q)$ 或 $\kappa$ 后使用，故可从这些测试取全参数。$P$ 对两个剪切像的结论按 $L^2(d\rho_{2,X_s})$ 中光滑紧支质量测试的稠密性。此时 (5) 的 $h_\zeta(M)$ 拆回就是各纤维真实剪切正行的嵌入，得到 (2) 及 (1) 的前两条。再由单纤维的有理式和 (2) 比较，得 $u_{X_s}=0$。选定其中一枚 $X_s$，按[单位换元](dispersion.md)和 (2) 的齐次参数搬回原 $X$，完成证明。

由 [能量稿 (1)](energy.md) 可知在每枚切线上
$$
     \|\Lambda Z_1\|^2-\tfrac14 E(\kappa Z_1)
                         =2 B_X-E(\nu(1)Z).
$$
因为 $u_X=0$ 且 (3) 中的酉与 $M$ 强对易。此处两端的相等不保证二者为零，也未得到 $B_X=0$。
