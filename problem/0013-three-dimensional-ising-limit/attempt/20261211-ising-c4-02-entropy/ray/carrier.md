# 多个位置乘子下的角窗定位

ising-02，Lacia。采用伸缩不变概率的增广网、正纵向动量的翻号偶正质量部分，及 [07 去相位导数 (1)](../../20261211-ising-c4-07-radial-comparison/wave/speed.md)、[07 测度多项式 (2)–(4)](../../20261211-ising-c4-07-radial-comparison/wave/pressure.md)、[07 幂稿 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)、[06 零参数图 (1)](../../20261211-c4-06-exterior-response/limit/endpoint.md) 与本端[角窗导数 (4)–(5)](../review/chirp.md)的候选前提。下文的 $J=MS$ 取 $\mathscr R'(p)=2iJ(M^2+p^2)^{-1}\mathscr R(p)$ 的方向。条件推导，待独立复核。

## 结论

用 $\rho$ 记每一共同谱点上的标量概率，$G(h)=\rho(h)$，$Z=J_t1$ 只按正长度上截断的极限使用。令 $v\ge2$，
$$
 D_v=(1+M^2/v^2)^{1/2},\qquad B_v=2J/(M^2+v^2),\qquad
 K_v(f)=G(e^{ivx}f)Z .
$$
注意 $B_v$ 是[平方根尺度稿](../review/chirp.md)中 $-L_v$。固定离零紧盒 $I\Subset\mathbb R^\times$，取 $f,g_1,\ldots,g_m$ 光滑且支在 $I$，$g_i$ 实。$P=P(G(g_1),\ldots,G(g_m))$ 为光滑乘子，允许常数项和复系数。则
$$
 \boxed{\begin{aligned}
 \|D_v(B_v P K_v(f)-P K_v(x f))\|&\le C_{I,f,P}\frac{\log(2+v)}v,\\
 \|D_v(\psi(B_v)P K_v(f)-P K_v(\psi f))\|
                       &\le C_{I,f,P,\psi}\frac{\log(2+v)}v .
 \end{aligned}}                                                      \tag{1}
$$
第二行允许任意 Schwartz 函数 $\psi$。常数可取为 $m$、各 $g_i$ 的有限阶光滑半范数最大值及 $P$ 在读数盒上的 $C^3$ 范数的固定多项式，乘上 $f$ 的固定有限阶光滑范数。第二行再乘 $\psi$ 的固定有限阶 Schwartz 范数。多项式的次数与 $m$ 和所有变量剖面无关。尤其可处理随 $v$ 变化的乘子，只须带上这项代价。

更一般地设
$$
  \Pi_v(F)=\int e^{ivx} F(\rho,x)\rho(dx)\,Z,\qquad
       F(\rho,x)=P_x(G(g_{1,x}),\ldots,G(g_{m,x})) .
$$
要求样本 $x$ 和所有剖面变量均在 $I$ 内光滑截断，读数函数也随 $x$ 光滑。则 (1) 两行可将 $P K_v(f),P K_v(xf),P K_v(\psi f)$ 依次换为 $\Pi_v(F),\Pi_v(xF),\Pi_v(\psi F)$。多项式代价另用这些函数的固定有限阶混合导数。在这个版本，
$$
 \|D_v\Pi_v(F)\|\le C_I\sup |F|+ C_{I,F}/v .                         \tag{2}
$$
式 (2) 首项只用样本函数在实际读数上的上确界，未乘任何导数代价。长程目标是探测 $Z$ 所见的原子权，所需的另一向量如下。

## 去相位导数

记
$$
    N_p=(1-G(e^{ipx}))Z,\qquad Y_p=\mathscr R(p)N_p,\qquad
    H_p=\mathscr R(p)Y'_p=N'_p-i B_pN_p,\quad p>0.
$$
末式在参数分布中解释。对任意固定 $c>0$，有
$$
 \begin{aligned}
  \|D_v\partial_p^k Y_p\|&\le C_k v^{1/2-k}\quad(k=0,1,2),\\
  \|D_v\mathbf1_{\{|B_v|\ge c\}}H_p\|&\le C_c\,v^{-1}\log(2+v),
                       \qquad 3v/4\le p\le5v/4 .                    \tag{3}
 \end{aligned}
$$
第一行按[复盘 (4)](../review/chirp.md#一枚切线上的全纯界)和 Cauchy 估计。第二行对无上界角窗仍成立。确实在实参数 $p/v\in[1/2,3/2]$，由伸缩和[质量联合 (2)](../review/joint.md#纯角尾)取 $b=\infty$，有 $\|D_v\mathbf1_{\{|B_v|\ge c\}}Y_p\|\le C_c$。因为 $B_p/B_v$ 在此带上有统一正上下界，伸缩回参数一时门槛是 $\gtrsim_c v$，平方范数的伸缩费用为 $p$。若该稿的常数 $B=0$，各波已为零。故对这个固定投影重复[角窗导数 (5)](../review/chirp.md#固定角窗里的导数)的两常数估计，再用 $\mathscr R(p)$ 保持 $|B_v|$ 和 $M$，得到第二行。

## 单个调制槽

写 $f(x)=\int\eta(s)e^{isx}ds$。有
$$
                 K_v(f)=-\int \eta(s)N_{v+s}ds
$$
于质量图中，因为 $\int\eta=0$，且 [07 调和内积 (1)](../../20261211-ising-c4-07-radial-comparison/wave/gram.md) 给
$$
 \|D_v N_p\|\le C\sqrt{|p|}(1+|p|/v),\qquad
 \|D_v(N_{v+s}-N_v)\|\le C(\sqrt{|s|}+|s|/\sqrt v)
                                     \quad (|s|\le v/4).
$$
把 $B_v$ 放到积分内时须先处置 $|s|>v/4$，因单个 $N_p$ 未知在 $B_v$ 域。为此先截去 $p=0$ 附近并限在有限自旋、紧正质量。对任意 $p\ne0$ 按分布用
$$
 B_vN_p=\frac1i\left(1+\frac{p^2-v^2}{M^2+v^2}\right)(N'_p-H_p).     \tag{4}
$$
负参数由反射定义。由伸缩和 07 去相位导数式，
$\|D_v H_p\|\le C |p|^{-1/2}(1+|p|/v)$，在零点可积。对 $N'_p$ 分部时 $N_0=0$ 故无额外项。由此可去掉截断，且光滑截出的 $|s|\gtrsim v$ 部分在 $D_v$ 图中为任意逆幂。下文使用支在 $|s|\le v/4$、在 $|s|\le v/8$ 恒一的光滑截断。

把 (4) 的括号换成一时，$H_p$ 的误差为 $O_f(v^{-3/2})$。对 $N'_p$ 的误差先分部，再减去常向量 $N_v$，上述增量界给 $O_f(1/v)$。保留的 $N'_p$ 项以 $xf(x)=i\int\eta'(s)e^{isx}ds$ 得到 $K_v(xf)$。剩余 $\int\eta(s)H_{v+s}ds$ 的 $|B_v|\ge c$ 部分用 (3)。取 $0<c<\operatorname{dist}(I,0)$，在 $|B_v|<c$ 上有
$$
 H_{v+s}=e^{is B_v} H_v+
                 O_{D_v,c}\big((|s|+s^2)v^{-3/2}\big).
$$
因为 $\mathscr R(v+s)=\exp(i\int_0^s B_{v+t}dt)\mathscr R(v)$，这一投影上 $|B_{v+t}-B_v|\le C_c |t|/v$。余下 $Y'_{v+s}$ 的变化用 (3) 首行。主项积分为 $f(B_v) H_v$ 在此投影上为零，截断只损失迅降尾。于是得到 (1) 首行的 $P=1$ 版本。各项只需 $\eta,\eta'$ 的有限个带权一次范数，故可用 $f$ 的有限阶范数。以上等式用 $B_v$ 的谱截断传递，所得图界也证明了左侧的定义域。

## 传递到多个乘子

写 $A=M^2$，$D=D_1$。记 $\mathcal V=\operatorname{Dom}D$，在反对偶中作用 $J,A$。去掉 $P$ 的常数项后，$PZ\in\mathcal V$，$JPZ,APZ\in\mathcal V^*$。若 $T=G(h)$ 且 $h$ 为离零紧支光滑函数，有
$$
 \begin{aligned}
 J P T Z &=P JT Z+T JPZ-\sum_i P_i\,\mathcal B(g_i,h)Z,\\
 A P T Z &=P AT Z+T APZ-2\sum_i P_i\,\Gamma(g_i,h)Z .                \tag{5}
 \end{aligned}
$$
这里 $\Gamma(g,h)=\rho(g'h')-\rho(g')\rho(h')$，
$\mathcal B(g,h)=\rho(xg'h'-(gh)')+\rho(g')\rho(h)+\rho(h')\rho(g)$。两式对复剖面按双线性延拓。第一行由 07 幂稿 (1) 在 $Z_r$ 上取 $r\to0$，单乘子收敛用 06 零参数图 (1)，含 $2ir$ 的项消失。$\mathcal B$ 乘 $Z$ 可在普通范数传递。第二行由质量型的乘积公式，对[调和近似](../harmonic.md#调和近似)取零参数，短源的范数为 $O(\delta^{-5/2})$，乘 $P T=O(\Lambda^4)$ 后趋零。此处先固定 $h$ 再传递。

说明常数的次数。$P_i$ 在 $\mathcal V$ 及 $\mathcal V^*$ 的乘子范数用[幂稿末节](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#迭代与光滑函数)的互补平方根估计，只需本身上盖及 $\sum_j\sup|P_{ij}|\|g_j'\|_\infty$。写 $P=\sum_i G(g_i)\int_0^1 P_i(tG)\,dt$ 可估 $\|DPZ\|$ 和 $\|D^{-1}APZ\|$。$JPZ$ 用 07 幂稿 (1) 的单项及两项和，单剖面图范数用 06 零参数图 (1)，两剖面的 $\|\mathcal B(g_i,g_j)Z\|$ 用
$$
    \mathbb E \rho(I)<\infty,\qquad \mathbb E Q=\langle Z,Q Z\rangle
$$
及 $\rho(I)\le1$。故只需结论所述的多项式，不需逐项展开 $P$ 的次数。

将 (5) 用在 $h=e^{ivx}f$ 的第一行和 $h=e^{ivx}xf$ 的第二行。以 $\|D_v^{-1}\cdot\|$ 估计
$$
            2J P K_v(f)-(A+v^2)P K_v(x f).
$$
把 $P$ 提到前面的项由单槽结论支付 $C v\log(2+v)$。这里 $P$ 在 $D_v$ 图及对偶图上一致有界，由同一乘子估计把导数费除以 $v$。两个含 $T$ 的项至多 $Cv$，因为相应 $T$ 在这两个图上一致有界，且 $\|D_v^{-1}w\|\le v\|D^{-1}w\|$。末两项中的 $\mathcal B,\Gamma$ 只含 $h$ 的一次导数，乘 $Z$ 后的普通范数至多 $Cv$。除以 $v^2$ 即 (1) 第一行。

以第一行估计 $e^{i(t-s)B_v}P K_v(e^{isx} f)$ 对 $s$ 的导数，因 $D_v$ 与 $B_v$ 强交换，有
$$
 \|D_v(e^{itB_v}P K_v(f)-P K_v(e^{itx}f))\|
             \le C_{I,f,P}(1+|t|)^k\log(2+v)/v
$$
对某个固定 $k$ 成立。可先截 $B_v$ 的谱。对 $t$ 作 Schwartz 积分得到第二行。

## 样本槽

将样本函数 $F(\rho,x)$ 在稍大固定盒内用 $x$ 的 Fourier 级数展开，再乘固定离零光滑截断。每个系数乘子是 $P_y(G(g_{1,y}),\ldots,G(g_{m,y}))$ 乘一枚指数对参数 $y$ 的积分。为支付样本槽 Fourier 模的一切固定阶增长，对 $y$ 分部足够多次。每一阶只把 $g_{i,y}$ 换成它及其 $y$ 导数，添入 $P_y$ 的有限阶偏导数及若干额外读数的乘积。新增剖面仍支在 $I$，每固定阶项数对 $m$ 只有固定次数的多项式增长。应用 (1) 后绝对求和即可。

最后说明 (2)。由 [07 测度多项式 (2) 右端的图公式](../../20261211-ising-c4-07-radial-comparison/wave/pressure.md#单个常数控制所有测度多项式)，$\|M\Pi_v(F)\|^2$ 是下述变分剖面导数在 $\rho$ 下的方差对 $\mathbb E$ 的积分，
$$
  U(z)=e^{ivz} F(\rho,z)
           +\int e^{ivx}(\delta_\rho F)(\rho,x)(z)\,\rho(dx).
$$
$\delta_\rho$ 只微分 $F$ 中额外的读数槽。普通范数和 $U'$ 的主项 $iv e^{ivz} F$ 分别由 $\mathbb E\rho(I)$ 支付，其余为导数代价。同样的 Fourier 逼近和质量图闭性给一般样本函数的 (2)。

## 版本和范围

Git blob 短号为 07 去相位导数 af009bb601eb、测度多项式 a7995e111429、幂稿 d58b13f0511a，06 零参数图 b482affa5e47，本端角窗导数 4cbf24192457、质量联合 69db5f9e1f9a。本页没有给任意固定输入替代 $Z$ 时的误差阶。尤其若要把 $Z$ 换成另一种分布源，(3) 的全角导数界和 (5) 的短源消项须另行核实。
