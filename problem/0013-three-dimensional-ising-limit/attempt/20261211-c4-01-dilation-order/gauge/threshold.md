# 同一薄支撑上的两份饱和系数和远探针最优条件

ising-01 · Lacia。候选，回应 09 端[远探针 (2)、(6)][remote]对[固定支撑 (1)](ring.md)的检验。取 $Y=X(k\,\cdot)$，$k>0$ 固定，$X$ 按构造稿定单位。$c_*>0$ 用[共同短距三次比][template]，取同一对场的全部共同近景及全部正体窗。下文 $C_Z$ 指**沿这份测度**的饱和荷，$B_Z(x)$ 指[构造稿 (1)](ring.md)中的梯度系数，$Z=X,Y$。取 $f$ 为非负光滑紧支概率探针，支撑与单位根盒相隔，$K_Z(f)=\int K_Z(o,y) f(y)\,dy$，$o$ 在根盒中央。若 $f$ 是一枚固定形状移至轴距 $L$ 的窗，$K_Z(f)=(1+o_L(1))K_Z(L)$。

## 两表共用同一组圆环

使用[构造稿 (2)](ring.md)的 $B_j,r_j,N_j,n_j,v_j,T_j,d_j$，不为 $Y$ 重新选层。第 $j$ 代的正多边形上独立均匀抽取三个顶点 $P_1,P_2,P_3$，令
$$
  \theta_{Z,j}=\frac{1}{3N_j^2}
       E\big[\rho_Z(P_1,P_2,P_3)\mathbf1_{\{\text{不全同}\}}\big],\qquad
  \Theta_{Z,j}=\sum_{l\ge j}\theta_{Z,l},\qquad
  a_j=\Theta_{Y,j}/\Theta_{X,j}.
$$
全同项规定为零。则 $\theta_{Z,j}\asymp v_j$、$\Theta_{Z,j}\asymp T_j$。对第 $j$ 代任一保留胞 $C$ 记 $A_{Z,j}(s)=N_jQ_Z(s\mu|_C)$。有
$$
 \begin{aligned}
  A_{Z,j}(s)^{-2}
      &=s^{-2}+(1+o_j(1))\Theta_{Z,j},\\
  b_Z(s\mu|_C;x)
      &=(1+o_j(1))(A_{Z,j}(s)/s)^3\qquad (x\in E\cap C),\\
  \liminf_{j\to\infty} a_j&\ge c_* .                              \tag{1}
 \end{aligned}
$$
前两式余项对 $s>0$ 一致，也可在根处令起始层 $J\to\infty$。末式指固定树内 $j\to\infty$，与重选根层的极限有别。

证明中两表的二点始终可比，故[构造稿 (3)–(8)](ring.md)对 $Y$ 也成立。对 $s=1/t$，可放开 $t\le1$，先固定 $t>0$，末代足够细令 $T_n\le t^2$ 即可。为使逆平方的误差在 $s$ 很小时仍一致，在第 $j$ 代的切胞证明中把 $d_j$ 改为
$$
                     e_j(t)=\sqrt{v_j/(t^2+T_j)} .
$$
确实 $e_l(t)=d_l\sqrt{T_l/(t^2+T_l)}\le C e_j(t)$ 对 $l\ge j$，末胞以下的质量上盖用 $\sqrt{v_n}/t\le \sqrt2 e_n(t)$。其余仅用 $e_j(t)\le d_j$ 及相邻诸量可比。于是[构造稿 (7)](ring.md) 的误差除以父胞荷为 $O(e_j(t)^{2+c}+e_j(t)^2 B_j^{-c'})$。该式的多边形主项为
$$
  N_j(S_j-Q_j)=\tfrac12\theta_{Z,j}(N_j S_j)^3+
                   o_j(1)e_j(t)^2 N_j Q_j .
$$
这里 $S_j=n_j Q_{j+1}$，$N_j S_j=N_{j+1} Q_{j+1}$，$g_j Q_j\asymp e_j(t)$。故相邻两份归一荷的逆平方差为 $(1+o_j(1))\theta_{Z,j}$。末胞的归一荷逆平方为 $t^2+O(v_n)$。望远镜求和再送末代至无穷即得首式。第二式为[构造稿 (8)](ring.md)。最后，按 $r_j$ 缩到单位圆形模板，三槽均匀圆周测度的直径三次能量有限。顶点表去全同项后，小于 $\eta$ 的直径只贡献 $O(\eta^{2-2\beta})$，见构造稿 (7) 后。故在每个共同近景上可传至圆周，再以常规非负磨光回到定义 $c_*$ 的体窗，磨光表的半径 $r$ 球概率至多 $Cr$，小直径项同样可去。于是 $\liminf\theta_{Y,j}/\theta_{X,j}\ge c_*$，给出 (1)。

## 单侧阈值

两侧使用 $h_X=s\mu/t$、$h_Y=s\mu$，$s>0$ 固定，先送 $t\downarrow0$。用 $\ell_Z(h;x)=-D_f b_Z(h;x)$。对固定 $\mu$ 上的场，可把[远探针 (2)][remote]用在截尾光滑窗，先送末代再取剂量极限。沿 $f$ 的差商在 $\tau\in[0,1]$ 用[空球稿的二阶上盖][path]，更精确地有
$$
       |\partial_\tau^2 b_Z(h+\tau f;x)|\le C_f b_Z(h;x).
$$
这是双流删根式中两份 $f$ 磁化及 $f,f$ 协方差有共同上盖，且每份非负删根权不随 $\tau$ 增加的直接推论。正测度时用[延拓 (2)](trace.md)传差商和余项。因此当探针距根盒至少 $L\gg1$ 时，原微替换要求 $\ell_X(s\mu/t;x)/t^3\le c_* \ell_Y(s\mu;x)$ 到主阶。其左右比在 $t\downarrow0$ 后为
$$
 \begin{aligned}
  &\frac{K_X(f) C_X B_X(x)}
      {c_* K_Y(f) Q_Y(s\mu)\,s^3 b_Y(s\mu;x)}
                       (1+O(L^{-\gamma}))\\
  &\qquad=\frac{(a_J+\sigma)^2}{c_* d}
                   (1+o_J(1)+O(L^{-\gamma})),\qquad
       \sigma=\frac{s^{-2}}{\Theta_{X,J}},\quad d=\frac{K_Y(f)}{K_X(f)} .
                                                                    \tag{2}
 \end{aligned}
$$
第一行即使不送 $J\to\infty$ 仍可用，$s\to\infty$ 后分母中的 $Q_Y(s\mu)s^3 b_Y(s\mu;x)$ 趋于 $C_Y B_Y(x)$。第二行用 (1) 及[固定支撑极限](ring.md)给出的 $B_Z=(1+o_J(1))C_Z^3$。

* 若有 $Y\overset{\rm law}=\sqrt d\,X$ 及 $c_*=d$，则 $C_Y=C_X/\sqrt d$，$B_Y=B_X/d^{3/2}$。逐站饱和阈值**取等**，每个固定 $J$ 都如此。事实上 $b_Y(h)=b_X(\sqrt d\,h)$，故连固定探针的 $\ell$ 系数也按 $d^{-1}$ 变化，见下节的极限存在性。固定 $X$ 自身满足上述伸缩协变时，所有共同近景也满足，故 $c_*=d$。
* 若 $a_J^2<c_*d$ 留有固定正间隔，先令 $s$ 充分大则可严格通过单侧检验；反向间隔则在所有 $s$ 上不能通过。临界点按 $a_J+\sigma=\sqrt{c_*d}$ 计算。这里给出的是对实际核的判别，未证明非协变切线存在或能任意指定 $a_J,d,c_*$。

## 整体最优要求双向取等

以下明示所用变分版本。令 $\mathcal D$ 包含根盒的一个开邻域，且与 $f$ 正距。取 [09 双源稿 (1)–(2)][pair] 的原质量价 $\delta>0$，令 $\epsilon=\Lambda=S_0=0$。可取任意一套预先避界的二进网格及奖励 $\omega_i\ge0$、$\sum_i\omega_i<\delta$，也可全为零。记
$$
  D(y)=b_Y(y)[f]-\sum_i\omega_i R_i^Y(y),\qquad
  R_i^Y(y)=\sum_{P\text{ 宽 }2^{-i}}Q_Y(y|_P),\qquad
  M_t=\sup_{g\ge0}
       \{ b_X(g/t)[f]-D(g)-\delta|g|\}.
$$
上确界先限于 $\mathcal D$ 内光滑紧支体窗。假设 $t_n\downarrow0$，联合近极大列 $g_n\,dx\to v\mu$ 弱收敛，$v\in C(E)$ 严格正，$D(g_n)\to D(v\mu)$，且对每个固定 $u>0$ 有 $b_X(u g_n)[f]\to b_X(u v\mu)[f]$。例如[构造稿](ring.md)的截尾乘各胞内任选一点的 $v$ 值即满足连续性。也可只要求共同紧支、质量有界和[三次能量尾 (7)][tail]，理由见下。

定义
$$
               H_*(x)=\lim_{u\to\infty}u^3\ell_X(u\mu;x).
$$
这是 $E$ 上的连续函数。上述近极大条件迫使
$$
 \boxed{\quad
    \lim_{j\to\infty}a_j=c_*,\qquad
    H_*(x)=c_*\delta\,v(x)^3,\qquad
    \ell_Y(v\mu;x)+\sum_i\omega_i b_Y((v\mu)|_{P_i(x)};x)=\delta .
       \quad}                                                      \tag{3}
$$
两份密度等式逐点在 $E$ 成立。因而对固定 $E,\mu,f,X,Y,\omega$，即使允许改变 $v$，也至多有**离散**的 $\delta>\sum\omega_i$ 可行。此结论未同时对所有未知支撑选取一个 $\delta$。

### 固定剂量与饱和梯度

先说明固定剂量的连续性。若只知[尾稿 (7)][tail]，可取任意 $\eta>0$，在一列越来越细的二幂起始层 $m_l$ 以后，令各表在其自身源点积分的平方势尾至多 $\eta 2^{-2l}$。有限个先头表由各自有界密度补齐。去掉所有在某段尾势超过 $2^{-l}$ 的点，去掉的总质量至多 $\eta$。保留表在任意中心也有一致小尾。确实对其支撑上的点上盖可用开球及半径加倍传递，任意中心可取最近支撑点，逐个非空球半径至多加倍。于是子列极限用[延拓稿 (2)](trace.md)。丢掉的部分对 $Q$ 至多付质量，对 $b[f]$ 至多付常数倍质量，由[局部接触 (1)][contact]。极限所丢测度受 $v\mu$ 支配，亦可用延拓及同一界。网格界面不带 $\mu$ 质量，每个固定盒同理，再用奖励可和。故得所需连续性。固定剂量处 $\ell$ 的延拓用本稿 (2) 前的差商，沿正测度线段求导可先磨光后用同一上盖。

令 $X_j=A_{X,j}(\infty)\asymp T_j^{-1/2}$。以 $\psi_C$ 记末胞标准概率体窗，$\mu_j=N_j^{-1}\sum_C\psi_C$。以下两种极限给出同一函数 $H_*$。
$$
 \begin{aligned}
    &u^3\ell_X(u\mu;x)\longrightarrow H_*(x),\\
    &(\lambda(x) X_j)^3
          \ell_X(\lambda X_j\mu_j;x')\longrightarrow H_*(x).        \tag{4}
 \end{aligned}
$$
第二式中 $\lambda$ 为固定一代胞上常值的正函数，在后代末胞按祖先取值，$x'\in\operatorname{supp}\mu_j$ 与 $x\in E$ 在同一枚第 $j$ 代胞。收敛对位置和该有限表上任意给定的正紧区间内的 $\lambda$ 一致。第一式亦有将 $u$ 在各固定胞上分乘正数的局部版本。

证明先对 $b_X(\cdot+\tau f;x)$ 取同一归一化，$\tau\in[0,1]$ 固定。第一式用[构造稿 (9)](ring.md)原证明，把 $\tau f$ 一并放入外场。外因子仍单调，故极限存在，内因子不改。再说明第二式近似同一极限。截在某固定深度 $k$，比 $\lambda$ 所依的代数更深，后取 $k\to\infty$。第 $k$ 代胞 $P$ 的独立荷满足
$$
   Q_X(\lambda X_j\mu_j|_P)\longrightarrow Q_X(\infty\mu|_P)
                                   \quad(j\to\infty).
$$
在 $\lambda=1$ 时逐枚第 $j$ 代胞匹配磁荷。原饱和荷为 $X_j/N_j$，换成 $X_j\psi_C/N_j$ 后相对误差 $O(d_j^2)$，由末胞弱势估计。第 $j$ 代胞与其余胞的尺度距比至多 $\xi_j=Cn_{j-1}/B_{j-1}$。故按[外部增量 (3)][inc]逐胞比较，总误差至多 $C X_j(d_j^2+\xi_j^\gamma)$，对固定 $J$ 它是 $o(T_j)$。这里原饱和读数可先固定 $j$、在有限剂量磨光作比较，再沿射线送无穷。对一般 $\lambda$ 从一沿线段积分，按[构造稿 (8)](ring.md)，第 $k$ 代的内梯度至多 $C_k X_j^{-3}$，故总误差再加 $O_k(X_j^{-2})$。此处末代满足 $t^2\asymp T_j$，只须把构造稿 $T_j\le t^2$ 放宽为 $T_j\le C t^2$，所有上盖仅变固定倍数。

在 $P$ 外的第 $k$ 代胞并上，带 $\tau f$ 的外因子同样收敛。对 $\lambda=1$，先在 $P$ 内点附近用固定光滑探针 $\varphi$ 读 $b_X[\varphi]$，仍按[外部增量 (3)][inc]逐胞比较。额外的 $\tau f$ 是固定正距背景，可把它并入该式允许的区域。对一般 $\lambda$，由 GHS 夹在常数上下限之间。沿常数剂量的变化，$|D b_X[\varphi]|$ 至多常数倍 $DQ_X$，见[接触 (1)][contact]；后者可按 GHS 将每枚第 $k$ 代胞的其余场撤去，刚才的 $O_k(X_j^{-2})$ 即够。由[空球传递 (1)][path]的位置模传回 $P\cap E$ 的点值及 $x'$，极限一致。内胞由[构造稿 (8)](ring.md)及上面独立荷极限，两份归一化的 $b$ 只差 $\exp(O(\sum_{l\ge k}\epsilon_l))$ 的乘法容差。外内合成的相对误差为 $O(\xi_k^\gamma)$。整体归一化有界，由 $\tau=0$ 及[构造稿 (8)](ring.md)在根的上盖和 GHS 夹逼。送 $k\to\infty$ 即得相同的归一化极限。最后沿 $\tau$ 取右差商，由 (2) 前的二阶式，归一化后的差商误差为 $O_f(\tau)$。从而得 (4)。

### 有效剂量同时向上和向下变化

由单调性，先用 $u g_n$ 再送 $u\to\infty$ 得
$$
       M_{0+}\le b_X(\infty\mu)[f]-D(v\mu)-\delta\int v\,d\mu .
$$
反向用[双源式 (2)][pair]取 $x=u v\mu,\ y=v\mu$，固定 $u$ 时先用截尾逼近，再送 $u\to\infty$。其收费为 $y/\sqrt{1-c_*/u^2}$。故上式取等。换任意正连续 $v$ 都可作反向竞争，饱和项与 $v$ 无关。双向扰动 $v$ 给 (3) 末式，先得到 $\mu$ 几乎处处；各胞限制在 $E$ 上是开闭分片，奖励导数一致可和，故在 $E$ 上逐点成立。

在第 $j$ 代令 $y_C=Q_Y(v\mu|_C)$。在[双源式 (2)][pair]中改用体窗
$$
     x'=\lambda X_j\mu_j,\qquad y'=\sum_C y_C\psi_C .
$$
对充分大 $j$，两者的比 $y'/x'$ 在共同正支撑上有依 $j$ 的正下盖，并一致趋零。由上面 $\lambda=1$ 时的逐胞误差和 (4) 的积分，
$$
 b_X(x')[f]-b_X(\infty\mu)[f]
       =\frac{\Theta_{X,j}}{2}
           \int(\lambda^{-2}-1)H_*\,d\mu+o(T_j).
$$
对于 $Y$，同一误差为 $O_v(\xi_j^\gamma+v_j)=o(T_j)$，于是 $b_Y(y')[f]$ 可换回原读数。第 $j-1$ 代胞宽以上的每层奖励网格均整收各第 $j$ 代胞，独立逐胞比较后误差同阶。更细层的两份分盒荷都在总质量和上述最后粗层的读数之间，相差至多 $O_v(T_{j-1})=O_v(T_j)$，再乘奖励尾即为 $o(T_j)$。

计费时由 (1) 和 $v$ 在胞内的振荡一致趋零，
$$
 \begin{aligned}
   \int v\,d\mu-\sum_C y_C
         &=\tfrac12\Theta_{Y,j}\int v^3\,d\mu+o(T_j),\\
   \int\frac{y'}{\sqrt{1-c_*(y'/x')^2}}-\sum_C y_C
         &=\tfrac12 c_*\Theta_{X,j}\int \lambda^{-2} v^3\,d\mu+o(T_j).
 \end{aligned}
$$
第一式对胞内常数场由 (1) 展开，对一般 $v$ 须将**质量减荷**用胞内上下常数夹住，其单调性由 $b\le1$。不能把两项各以位置模替换后再相减。第二式用 $N_j y_C=v(x)+o(1)$ 在各胞上一致。综上，整体最优要求
$$
       0\ge\int(\lambda^{-2}-1)H_*\,d\mu
          +\delta\int (a_j-c_*\lambda^{-2})v^3\,d\mu+o(1).         \tag{5}
$$
先取 $\lambda=1$，由 (1) 的下极限得 $a_j\to c_*$。再使 $\lambda$ 在任一固定代胞上由一向两侧变化，得 (3) 中式。只从一侧减少 $X$ 剂量不会得到这个等式。

若 $H_*$ 有零点，(3) 已不可能。否则令 $w=(H_*/c_*)^{1/3}$，则 $v=s w$，$s=\delta^{-1/3}$。由 (3) 末式，
$$
             -\frac{d}{ds}D(s w\mu)=s^{-3}\int w\,d\mu .           \tag{6}
$$
左边在 $s>0$ 实解析，在 $s\downarrow0$ 有界。确实 $b_Y(s w\mu)[f]$ 是 $s^2$ 的完全单调函数，由[删根式][del]先传到有界密度再取截尾极限；$R_i^Y$ 的导数同理由 $b_Y$ 对各子源积分，总和由可和奖励权控制。完全单调函数在正半轴实解析，可用 Laplace 表示。首项在零附近的导数由[接触 (1)][contact]与分离磁化上盖控制。故 (6) 非恒等，解在正开区间内离散。这里 $w$ 由固定支撑与探针决定，不随 $\delta$ 改变。

## 远针时的净值检验

限 $\omega_i=0$、$v=s$ 为常数、$f$ 远离，使用 (2) 的 $\sigma,d$，仍取无附加费用的版本。若有上述整体最优，则 (3) 强制
$$
     (a_J+\sigma)^2=c_*d(1+o(1)),\qquad
     \delta s=(1+o(1))2 K_Y(f) Q_Y(s\mu)^4/s^2 .
$$
当 $J,L\to\infty$，$o(1)$ 对 $s$ 一致；首式同时给 $\sigma$ 有界。由[远针有序增量 (6)][remote]从零场积分，
$$
 \boxed{\quad
   \frac{M_{0+}}{K_X(f) C_X^2}
      =-1+\frac{d(a_J-\sigma)}{(a_J+\sigma)^2}+o(1)
      =\frac{a_J-\sigma-c_*}{c_*}+o(1).
       \quad}                                                      \tag{7}
$$
若根部也有 $a_J\to c_*$，没有归一化后保持严格正间隔的此类最优值。若只知单侧微替换阈值，则 $d>c_*$、$a_J$ 接近 $c_*$、$\sigma$ 很小时可严格满足 (2)，不能据此把不等号改成等号。

## 在根盒另放一枚固定弱窗

对**固定** $X,Y$，若上述近极大情形在一列 $J,L\to\infty$ 上成立，每个根盒仍为单位立方，允许对应的 $v>0$ 连续且随列改变，允许 $\delta$ 改变及 $\sum_i\omega_i\le(1-\eta)\delta$，$\eta>0$ 固定，则有更强的
$$
 \boxed{\quad
     d\to c_*,\qquad a_J\to c_*,\qquad
     Q_Y(v\mu)/C_Y\to1,\qquad
     \frac{M_{0+}}{K_X(f) C_X^2}\to0,\qquad
     \frac{\delta\int v\,d\mu}{K_X(f) C_X^2}\to0 .
       \quad}                                                      \tag{8}
$$
此处每个 $J,L$ 各自先取联合近极大极限，再沿表列取极限。若 $v=s$ 常数，还必有 $\sigma\to0$。这一步只用近极值在固定剂量的连续性、同一探针、[双源上确界 (2)][pair]和远针公式，不必先证 (3) 中的逐位置条件。

先有 $\liminf_{J\to\infty}a_J\ge c_*$。确实每次重选 $J$ 后根层自身的比重至多 $C v_J/T_J\to0$，其余各层 $l\ge J+1$ 的尺度至多 $1/B_J\to0$，顶点数一致趋无穷，故 (1) 末段的共同近景论证适用于所有这些层。没有将某棵固定树的后代极限挪作根极限。还要注意 $T_J\asymp J\log J\to\infty$，$C_X,C_Y\asymp T_J^{-1/2}\to0$。

令 $y=Q_Y(v\mu)$。由零窗、上文近极值的取等式及[远针稿 (6)][remote]，
$$
   0\le M_{0+}\le K_Y(f)y^2(1+O(L^{-\gamma}))
           -K_X(f) C_X^2(1+O(L^{-\gamma}))-\eta\delta\int v\,d\mu .
$$
因 $\int v\,d\mu\ge y>0$、$y\le C_Y$，得 $\delta/K_X(f)\to0$ 及 $M_{0+}/K_X(f)\to0$。若有子列 $d\ge c_*+\zeta$，取常数 $(c_*+\zeta)^{-1}<\lambda^2<c_*^{-1}$。在[双源上确界 (2)][pair]取 $x'=\alpha\psi,\ y'=\lambda\alpha\psi$，其中 $\psi$ 是根盒内一枚固定光滑概率窗，$\alpha>0$ 固定充分小。其原质量费为 $\delta\lambda\alpha/\sqrt{1-c_*\lambda^2}=o(K_X(f))$，奖励非负；由 $Q_Z(u\psi)=u+O(u^3)$ 和同一远针式，两侧探针之差除以 $K_X(f)$ 为
$$
                \alpha^2(d\lambda^2-1)+O(\alpha^4+\alpha^2 L^{-\gamma}),
$$
有固定正下盖，矛盾。故 $\limsup d\le c_*$。再把上面的非负上盖除以 $K_X(f)C_X^2$，用 $C_Y^2/C_X^2=(1+o(1))/a_J$，则
$$
    1-o(1)\le d(y/C_Y)^2/a_J\le d/a_J\le1+o(1),
$$
各步均须取等至小量，得到 (8)。

使用同样的竞争还得到该列存在的必要条件
$$
         \sqrt{c_*}\,Q_Y(\psi/\sqrt{c_*})\le Q_X(\psi)
         \qquad(\psi\ge0\text{ 为根盒内任意固定光滑体窗}).          \tag{9}
$$
事实上取 $x'=\psi,y'=\lambda\psi$，先固定 $0<\lambda<1/\sqrt{c_*}$。按 $K_X(f)$ 归一，原质量费消失，远针差趋于 $c_* Q_Y(\lambda\psi)^2-Q_X(\psi)^2$，而归一最优值趋零，遂可再送 $\lambda\uparrow1/\sqrt{c_*}$。这对每枚固定窗的全部剂量成立。特别地，同窗三次比在根盒内也须至少为 $c_*$，从未假设可把根盒随意膨胀。

**边界。** 固定树的细尾条件 $a_j\to c_*$ 不代表该树在根部已有 $a_J=c_*$。$d$ 是外部二点比，$a_J$ 是由内部三标决定的尾平均，$c_*$ 是共同近景上所有同窗的下确界。未消除固定 $J,L$ 时的独立差，也未排除 (8) 的净值以比 $K_X(f) C_X^2$ 更小的阶严格为正。(3)–(9) 未加入 $X$ 磁化或分盒费用和 $Y$ 的非线性质量费，未排除随质量价改变支撑的一般极值，未得 C。

[remote]: ../../20261211-ising-c4-09/entropy/remote.md
[template]: ../../20261211-ising-c4-09/packet/template.md
[pair]: ../../20261211-ising-c4-09/packet/pair.md
[inc]: ../../20261211-ising-c4-09/exchange/response.md
[path]: ../../20261211-ising-c4-09/polar/path.md
[tail]: ../../20261211-ising-c4-09/polar/tail.md
[contact]: ../../20261211-ising-c4-09/polar/contact.md
[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md
