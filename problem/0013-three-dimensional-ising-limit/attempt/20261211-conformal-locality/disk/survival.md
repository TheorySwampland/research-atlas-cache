# 单轴存留迫使内部磁系数有连续延拓

Lacia。题定三维最近邻单位耦合、精确临界、零场无限自由态。沿用[逆权 (1)–(5)](inverse.md)、[共同角空间 (1)–(2)](degree.md)、03 [定向压缩 (1)–(2)][row]、t16x [推进极限 (1)–(4)][ray]、t16y [有限传播 (1)–(5)][tube]、[方向系数 (1)–(6)][charge]及各自候选输入。内部另用 06 [短长度首项 (1)][short]、12 [有限自旋真交稠密 (1a)][finite]及原质量余弦传播。只在二点逆权 $\tau$ 下的翻号奇直积分工作。所有系数投影都按 $\tau$ **先积分**取一份标量，再取全部次数的闭张成。

## 两个递增空间

用物理空间 $\mathcal L$，$P$ 为全方向共同上谱，$P_R=\mathbf1_{P\le R}$。$Q$ 为第一轴单荷，$U_t$ 为 $U_t Q U_t^*=e^tQ$ 的纵推进，$\mathscr U_t$ 为几何换单位的逆权酉。设
$$
 \begin{aligned}
    W_t&=\mathscr U_t U_t,\quad \mathcal B=P_1\mathcal L,\qquad
       \mathcal Z=\{v\in\mathcal B:\ c_{j,m}(v)=0\ (j\ge |m|)\},\\
    c_{j,m}(v)&=\int c_{j,m}^X(v_X)\,d\tau(X),\qquad
    \mathcal H=\mathcal B\ominus\mathcal Z,\qquad
       p=\operatorname{proj}_{\mathcal H},\qquad T_t=P_1 W_t|_{\mathcal H}.
 \end{aligned}
$$
各 $c_{j,m}$ 还在 $\mathscr B=\bigcup_R P_R\mathcal L$ 上相容定义。记
$$
       \mathcal Z_Q=\overline{\bigcup_{t\ge0} W_t\mathcal Z},
       \qquad \mathcal H_Q=\mathbf1_{Q\le1}\mathcal L\ominus\mathcal Z_Q,
                      \qquad p_Q=\operatorname{proj}_{\mathcal H_Q}.
$$
则
$$
 \boxed{\quad
     W_t p W_t^*\longrightarrow p_Q\ \text{强},\qquad
       \lim_{t\to\infty}\|T_t^* v\|=\|p_Q v\|
                                     \quad(v\in\mathcal H).
       \quad}                                                       \tag{1}
$$
并且 $p_Q\ne0$ 当且仅当某个 $v\in\mathcal H$ 有正存留。

确实 $W_t\mathcal B$ 的投影为 $P(t)=e^{-t}U_t P U_t^*$ 的单位低谱，递增到 $\mathbf1_{Q\le1}$，由[推进极限][ray]。系数全零在实 Lorentz 变换和 $\mathscr U_t$ 下双向保持，见下节。因此 $W_t\mathcal Z$ 正是 $W_t\mathcal B$ 中系数全零的部分，亦递增。两投影相减得首式。$T_t^*=pW_t^*|_{\mathcal H}$ 给次式。最后 $W_t\mathcal H_Q\subset\mathcal H_Q$ 且为满射，因为 $W_t$ 保持 $Q$、把递增并送到共尾段。若 $p_Q$ 消去 $\mathcal H$，就消去全部 $W_t\mathcal B$，从而为零。

## 零质量锥上的欧拉式

写 $4ab=M^2+k^2,\ E=a+b,\ p_1=a-b,\ p_2=k$。在适配标架
$$
     \mathcal L=L^2(db\,dk/b;\mathcal K),\qquad
     Q=b(Y^2+\Lambda^2),\quad Y=i\partial_k .
$$
$\mathcal K$ 是逆权内部直积分。用反厄米导数
$\mathscr D=\partial_t\mathscr U_t|_{0}$、
$D_{\rm int}=\partial_t U_t^{\rm int}|_0$，
后者是[内部酉](schur.md)的导数。几何换单位在外变量给 $e^{t/2}v(e^t b,e^t k)$，故
$$
      \mathscr D=D_{\rm int}+\tfrac12+b\partial_b+k\partial_k .
$$
$L_b=b\partial_b$ 与 $N=b\partial_k$ 是纵推进、绕本轴的零旋转，参数可选相应符号。它们与内部因子无关。对共同有限谱且相应光滑的 $v$ 有
$$
 \boxed{\begin{gathered}
     M^2v,\quad
     [\,b(\mathscr D-d)-b L_b-kN\,]v=b(D_{\rm int}-\delta)v
                       \qquad\text{全部 }c_{j,m}\text{ 为零}.
 \end{gathered}}                                                    \tag{2}
$$

详证。令 $c_j(v)(\theta)=\sum_{m=-j}^j e^{im\theta}c_{j,m}(v)$。按[零质量方向 (5)–(6)][charge]及逆权换元，
$c_j(\mathscr U_t v)=e^{(j+d)t}c_j(v)$。实 Lorentz 群作用就是把光锥上 $j$ 次齐次函数以同一动量代换拉回。故两种变换保持系数全零。物理平移生成元中任一线性函数 $p^\sharp$ 则使系数升一次，
$$
    c_{j+1}(p^\sharp v)(\theta)=p^\sharp(1,\cos\theta,\sin\theta)
                                      c_j(v)(\theta),\qquad
                c_0(p^\sharp v)=0 .
$$
这是把 $p_+p_-=E^2-M^2$ 在首项中换成 $E^2$，与[方向稿 (3)–(4)][charge]的误差估计相同。具体在固定行，额外的 $M^2$ 乘至多固定阶的 Taylor 系数，在 $M\le\epsilon$ 上的平均代价至多 $C_{j,R}\epsilon^2/h_X(\epsilon)$ 乘输入范数，趋零。一次操作只用相邻有限行，空间角截断可先做。再用二次动量多项式给 $M^2$ 的结论。上述作用在稍大共同带上连续取导，因实群在紧参数段只增大有限倍率，物理平移微分不增上端。

对 $b>0$ 的零质量锥取 $a=k^2/(4b)$。$b L_b+kN$ 在这份锥上正是 $b(b\partial_b+k\partial_k)$，故作用于第 $j$ 次齐次函数给 $bj$ 倍。它与 $b(\mathscr D-d)$ 的全部系数相消。其余光线由连续性补上。这里不在真实物理空间把 $M^2$ 置零，只在算系数时用锥上的齐次性。

## 转到单轴内带

共同有限谱且 $Q\le1-\epsilon$ 的波若系数全零，则属于 $\mathcal Z_Q$。事实上另一根反向荷有某个有限上端，由[推进极限 (4)][ray]知足够大的 $t$ 时属于 $W_t\mathcal B$。对严格内带的测试由 (2) 可得
$$
 \boxed{\begin{aligned}
    &M^2v\in\mathcal Z_Q
        &&(v\in\mathbf1_{Q\le1-\epsilon}\mathcal L\cap\operatorname{Dom}M^2),\\
    &b(D_{\rm int}-\delta)v\in\mathcal Z_Q
        &&\big(v(b,Y)=\psi(b,Y)u\text{ 如下}\big).
 \end{aligned}}                                                     \tag{3}
$$
第二行只要 $\psi$ 光滑紧支在 $b>0,\ Y\in\mathbb R$，$u$ 在内部伸缩导数域且 $\Lambda\le r$，$\psi$ 支撑上 $b(Y^2+r^2)\le1-\epsilon$。以下约定 $b,Y$ 或 $b,k$ 表示可由横 Fourier 变换切换。

说明图逼近。先取 $v_n=\mathbf1_{P(n)\le1-\epsilon/2}v$，它们在共同有限带内且 $Q\le1-\epsilon/2$，普通范数趋于 $v$。用固定光滑偶 Schwartz 乘子 $f(\gamma\sqrt E)$，其中 $f(0)=1$，Fourier 原像支在 $[-1,1]$，$\gamma$ 充分小。由[有限传播 (1)–(4)][tube]，所得波保有 $Q$ 严格余量及共同有限带，各次动量微分亦然。对单轴微分可直接用该稿 (1) 的余弦二阶差商。$M^2 f(\gamma\sqrt E)$ 有界。先送 $n$ 到无穷再送 $\gamma$ 到零，用乘子与 $M^2$ 对易即得首行。

第二行在上述乘子之后，还对 $\mathscr U_t,U_t,e^{tN}$ 做小参数的光滑群卷积，可在它们生成的伸缩与三角子群上取光滑近似单位。各实群元在紧参数段只对能量、共同上端作固定倍改变；$Q$ 在三种变换下分别作伸缩、伸缩、不变。取足够小支撑，仍有 $Q$ 余量。各一阶导数可移到核上，先固定卷积和 $\gamma$ 后，(2) 中各项作为原输入的函数均有界，因 $|k|,b\le E$ 且 $E f(\gamma\sqrt E)$ 有界。故可先送 $n$ 到无穷。对指定的 $v$，撤去群卷积时导数回到 $f(\gamma\sqrt E)v$ 上，各导数仍可在 $E$ 图中读取。最后 $\gamma\downarrow0$ 时，$bL_b,b\mathscr D,kN$ 所需图收敛由外波快降、$b$ 正紧支及 $u$ 的内部伸缩图给出。更具体地，$b\mathscr D$、$bL_b$ 只须用 $b$ 加权的一阶导数，$kN$ 用 $k$ 加权的一阶导数。作用于乘子本身的导数一致有界并逐点趋零，因为这些流对能量的对数导数有界。对固定 $\gamma$，乘子给任意能量图。此处无需 $u$ 兼有质量图。

## 内部齐次和弱调和性

取 $x\in\mathcal H_Q$。几乎每个 $b,Y$ 的内部向量 $\xi=x(b,Y)$ 支在
$\Lambda\le r_*=\sqrt{1/b-Y^2}$，根号内非正时为零。对 $r_*>0$，在内部 $y=\log\Lambda$ 的平移表示下有
$$
 \boxed{\quad
       \xi(y)=\mathbf1_{y<\log r_*}\,e^{\delta y}\,\omega,
       \qquad
       \langle\xi,M^2u\rangle=0\quad
         (u\in\operatorname{Dom}M^2,\ \Lambda\le r<r_*).
       \quad}                                                       \tag{4}
$$
角向量 $\omega$ 可依赖 $b,Y$。确实对有理 $r$ 和外矩形，用 (3) 及可数稠密图测试逐纤维读取。第二行给
$\langle\xi,(-\partial_y-\delta)u\rangle=0$，故在开带上有上述指数解。内部真长度无零谱且正长度在直积分中为 Lebesgue 谱型，故无遗漏的端点。第一行给弱调和性。以下只需任取一枚满足 (4) 的非零 $\xi$。

令 $\xi_L$ 为同一指数解截到 $\Lambda\le L$。其范数为 $L^\delta\|\omega\|/\sqrt{2\delta}$。每枚 $\xi_L$ 在 $\Lambda<L$ 上同样弱调和，因按伸缩从 (4) 换单位即可。故有
$$
     \langle \xi_{R+t+\epsilon},\cos(tM)u\rangle
              =\langle \xi_{R+t+\epsilon},u\rangle
              =\langle\xi_R,u\rangle,\qquad
       t\ge0,\quad \operatorname{supp}_\Lambda u\subset[0,R].
                                                                    \tag{5}
$$
先在质量二阶图中对时间二次微分，余弦传播保留严格内带，零初速度给出常数。再把一般 $u$ 用余弦小窗磨光，允许半径增加小于 $\epsilon/2$，最后用普通范数极限。

## 只有磁系数能留下

对任意固定 $R,j$，若 $u$ 属于 $\Lambda\le R,\ |S|\le j$ 真交且逐 $X$ 的 $\mathfrak c_X(u_X)=0$ 几乎处处，则
$$
                   \langle\xi_R,u\rangle=0 .                       \tag{6}
$$
取偶光滑概率窗的 Fourier 变换 $\chi$，原窗支在 $[-1,1]$。由 (5) 可以用 $\chi(TM)u$ 配 $\xi_{R+T+1}$。由 [06 短长度首项 (1)][short]，对 $T\ge2R+2$ 有
$$
      \|\chi(TM)u\|
             \le C_{j,R} T^{-\eta}\sup_X h_X(1/T)\|u\|.
$$
在 $M\le1/R$ 上分二幂段用滑动幂及快降；更高能量直接用快降。按[逆权 (2)](inverse.md)，取 $0<\epsilon'<\eta$，于是配对至多 $C_{j,R,\omega} T^{-\eta+\epsilon'}\|u\|$。令 $T\to\infty$ 得 (6)。这里取极限时 $j$ 固定，未要求高阶估计一致。

由 (6)，存在一个可测中心函数 $a(X)$，使所有整数 $j\ge0$ 和所有正有理 $R$ 同时有
$$
 \boxed{\quad
      P_{R,j}\xi_R=a(X) z_{R,j,X},\qquad
      \int |a(X)|^2 F_{j,X}(R)\,d\tau(X)
                              \le R^{2\delta}\|\omega\|^2/(2\delta).
       \quad}                                                       \tag{7}
$$
$P_{R,j}$ 是**内部**真交投影，$z_{R,j,X}$ 及 $F_{j,X}$ 见[逆权稿](inverse.md)。确实 (6) 中先逐纤维投到 $z_{R,j,X}$ 的正交补，再取直积分，得每个 $R,j$ 的乘数。因为 $\xi_L$ 的截断相容，$z_{R,j,X}$ 也相容，且每层有非零磁余弦试腿，各乘数相等。若 $\xi\ne0$，则由 [12 真交稠密][finite]，$a\ne0$ 的集合有正 $\tau$ 测度。

因此已可得
$$
   \boxed{\quad
      p_Q\ne0\quad\Longrightarrow\quad
       \text{在 }K\text{ 上不能有无穷多个固定阶的极点系数恒为一}.
       \quad}                                                       \tag{8}
$$
事实上对 (7) 取 $j\to\infty$，再对 $R\ge1$ 的二幂点求和。任取 $d_0>\delta$，对几乎每个 $a(X)\ne0$ 的 $X$ 有
$\sup_j F_{j,X}(R)^{1/2}\le C_{X,d_0}(1+R)^{d_0}$ 对全体 $R>0$。取 $d_0$ 充分接近 $\delta$，逐条应用[逆权 (6)–(8)](inverse.md)的后半证明。特别这一步不依赖 $a$ 的常值性。下一页[标量纤维](scalar.md)将给出更强的等价。

**限制。** 非零存留本身未证。即使证明 (8) 的条件，也还须接其余分支和全律选择。

[row]: ../../20261211-ising-c4-03-even-channel/jet/row.md
[ray]: ../../20261211-ising-kac-fold/mellin/ray.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
[charge]: ../../20261211-scale-rigidity/mirror/casimir.md
[short]: ../../20261211-c4-06-exterior-response/disk/short.md
[finite]: ../../20261212-ising-12-scale-flow/finite.md
