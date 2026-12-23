# 荷二胶子与三单位标量移位

沿用 [第二层](second.md) 的弱耦合与谱约定。令 $q=g^2$，$\ell=2\sigma=\log A$，$D=\partial_\ell$。下文 $r$ 为中心快度。取 $\mathcal M=Q$，也就是将 BES 逆核换成单位阵，$Q_{nn}=(-1)^{n+1}n$。大根 $x(z)=(z+\sqrt{z^2-4q})/2\sim z$ 固定到同一形式支，$v_j=g/x(r+ij)$，$v_0=v$。这里 $v$ 不表示外部交比。

**结果。** 对比同快度的 $F_2,\bar F_2$ 与 $r\pm3i/2$ 两标量。只比较异常能量，经典扭度差单独保留。胶子对减双标量的异常能量差为零，总动量差为 $+4gv$。令 $Z_2,Z_\phi$ 分别为密度除去各自 Born 值后的修正，标量先在一般快度除去 Born，再作移位。于是

$$
\begin{aligned}
\log\frac{Z_2}{Z_\phi}
&=-2\log(1+v^2)-\log(1-v^2)
 +4\sum_{n\ge1} v^n
 \left[\sin(n\pi/2)\bar T_n+\cos(n\pi/2)\bar K_n\right] ,\\
&=q\left[-\frac1{r^2}-\frac{2\pi\coth(\pi r)}r\right]+O(q^2).
\end{aligned}
\tag{1}
$$

其中 $\bar K,\bar T$ 为两标量的平均余弦、正弦源，按 [FFOPE III](https://arxiv.org/abs/2112.10569v2) 的源定义取两个负号，见同版 paperIII.tex 第 639–640 行。首行只对指定的自由逆核成立。单腿交叉项中仍有热函数，故整个比值一般不只是 $g/r$ 的函数。纯源差与初等因子差本身只含 $g/r$ 的幂级数。

这一式给出两层精度下的纯胶子对微分算子

$$
\boxed{\ -\frac1{32}D^2+\frac{q\ell}{8}D\ } .
\tag{2}
$$

$\ell$ 在左，作用对象是共同谱线上带全部标量自由源的 $I_3$，精确定义见末节。这是旧稿 work/next-power-sewing.md 式 (7) 向下一层的推广，未包括带小费米子附着的态。

## 物理约定及源差

采用 [BSV 1407.1736v1 附录 A.1](https://arxiv.org/pdf/1407.1736v1) 的物理片胶子源、测度与共轭五边形。旧单元锁定源码为 work/source/arxiv-1407.1736v1/GluonPaper.tex 中的 kappas、f1234、PabPhys、Fab 及随后的 $F_{a,-b},F_a$。定域终端取 [FFOPE III §3.1、§4.2](https://arxiv.org/abs/2112.10569v2) 的同片重合支撑，创建五边形为逆直接五边形，标量取 [完整软角稿式 (6)](mirror.md) 的八边形终端。本节以这些谱及终端公式为条件，未从拉氏量重新推导。

令 $J_n=J_n(2gt)$，$d\mu=dt/[t(e^t-1)]$，$\Pi_{nn}=(-1)^n$。标量源写作

$$
K_n(s)=\int d\mu\,J_n(J_0-e^{t/2}\cos st),
\qquad
T_n(s)=-\int d\mu\,J_n e^{t/2}\sin st .
$$

在 BSV 动量号 $p=2r-4g(\mathcal M\widetilde\kappa)_1$ 下，标量 $\widetilde\kappa=\Pi T$。特别地第一模为正的正弦积分。这个号也可直接由 [Basso 1010.5237v2 的标量与规范场色散](https://arxiv.org/abs/1010.5237v2)，源码标签 DRH、DRGF，取真空奇模 $4gJ_1$ 核对。BSV 物理片胶子 $\kappa$ 用 $J_0-\cos$ 方向，与 [单有效粒子稿](string.md) 一致。较早胶子余弦源前的相反号不与此处的能量号混用。

顺便对任意正荷 $a$ 推导。取标量腿 $s_\pm=r\pm i(a+1)/2$，平均源记作带横线的量。令

$$
b_a=e^{-at/2},\qquad
f_a=e^{t/2}\cosh((a+1)t/2),\qquad
I_a=\{1-a/2,2-a/2,\ldots,a/2-1\},
$$

其中 $I_1$ 为空。平均源只需将标量定义中的 $e^{t/2}$ 换成 $f_a$。胶子 $\kappa_a$ 用奇模 $b_a$、偶模 $e^t b_a$，$\Pi\widetilde\kappa_a$ 以相同的负正弦积分用奇模 $e^t b_a$、偶模 $b_a$。于是只需两个差

$$
\begin{aligned}
\frac{f_a-b_a}{e^t-1}
 &=\frac12\sum_{j=-a/2}^{a/2} e^{jt},\\
\frac{f_a-e^tb_a}{e^t-1}
 &=\sinh(at/2)+\frac12\sum_{j\in I_a}e^{jt} .
\end{aligned}
\tag{3}
$$

求和步长为一。采用旧单元 work/localized-free-fusion.md 式 (5)–(7) 的 Laplace 续支，逐阶有

$$
\int_0^\infty\frac{dt}t J_n\cos(zt)
 =\frac{\cos(n\pi/2)}n\left(\frac g{x(z)}\right)^n,
\quad
\int_0^\infty\frac{dt}t J_n\sin(zt)
 =\frac{\sin(n\pi/2)}n\left(\frac g{x(z)}\right)^n .
$$

具体地将 $e^{-pt}$ 的变换写成 $[(\sqrt{p^2+4g^2}-p)/(2g)]^n/n$ 并固定 $\sqrt{p^2+4g^2}\sim p$。所以 (3) 首行在奇余弦、偶正弦中消失，第二行的 $\sinh$ 在偶余弦、奇正弦中消失。后一结论由带指数 $e^{jt}$、$e^{-jt}$ 的两项在对应奇偶性下相等得到。所有增长指数只作系数的亚纯延拓，不作无调节的实积分。

定义

$$
C_n=\frac{\cos(n\pi/2)}{n}\sum_{j\in I_a}v_j^n,
\qquad S_n=\frac{\sin(n\pi/2)}{n}\sum_{j\in I_a}v_j^n .
$$

得到

$$
\boxed{\quad \kappa_a=\bar K+\frac12 C,\qquad
\widetilde\kappa_a=\Pi\bar T-\frac12 S.\quad}
\tag{4}
$$

奇模的负号来自 $\Pi S=-S$。荷二时 $I_2=\{0\}$，故第一正弦源的差确为 $-v/2=-g/(2r)+O(g^3)$。由 $E_a=a+4g(\mathcal M\kappa_a)_1$ 及前述动量约定，在 $\mathcal M=Q$ 时

$$
2(E_a-a)-\sum_\pm(E_\phi(s_\pm)-1)=0,
\qquad
2p_a-p_\phi(s_+)-p_\phi(s_-)=4g\sum_{j\in I_a}v_j .
\tag{5}
$$

作为独立核对，荷二胶子的一腿一圈动量系数为 $2i[\psi(1+ir)-\psi(1-ir)]=-2\pi\coth(\pi r)+2/r$，而两标量各自为 $-2\pi\coth(\pi r)$。总差为 $+4q/r$。若恢复物理逆核而保持同一逐阶源，(5) 两个右端分别为 $4g(\mathcal M C)_1$ 与 $4g(\mathcal M S)_1$，不能把自由结果直接用于整个函数。

## 初等因子与交叉

用 $I_b(r)=\int d\mu\,(J_0-1)(2b\cos rt-J_0-1)$ 表示初等测度指数，此处下标为函数 $b$，与上文有限集合 $I_a$ 按语境区分。胶子比值 $\mu_a/P_{a|-a}$ 中 Gamma 部分除 Born 后消去。两个平方根相消，留下

$$
\left(\frac{r^2+a^2/4}{x(r+ia/2)x(r-ia/2)}\right)^2
\exp(2 I_{b_a}(r)).
$$

这是因为在共轭五边形中四项根式的积开方为 $(x_+x_--q)\sqrt{(x_+^2-q)(x_-^2-q)}/(x_+x_-)^2$，其中 $x_\pm=x(r\pm ia/2)$。标量的两项和为 $2I_{f_a}(r)$。用 (3) 及 $\int_0^\infty (J_0-1)\cos(zt)dt/t=\log(z/x(z))$，恰好端点 $j=\pm a/2$ 由根式余因子抵消，所以初等部分胶子减标量的对数为 $-2\sum_{j\in I_a}\log(1+v_j^2)$。

标量八边形终端的两个投影源是偶 $K$ 与奇 $T$，其快度依赖逐阶为 $\tanh\pi r$ 及其导数。两移位相差整数个 $i$，故其差为零，终端在这里等于一。胶子共轭五边形在相同快度的两个交叉相位相消。由物理测度与逆五边形，胶子二次指数为 $4(\widetilde\kappa_a^tQ\widetilde\kappa_a-\kappa_a^tQ\kappa_a)$。扣掉标量的 $4(\bar T^tQ\bar T-\bar K^tQ\bar K)$，用 (4) 得

$$
4(\bar T^t Q S-\bar K^t Q C)+ S^t Q S-C^t Q C .
\tag{6}
$$

$Q$ 在奇模为 $+n$、偶模为 $-n$，故写成裸三角函数时**两个交叉项都是正号**。纯差项是 $-\sum_{j,k\in I_a}\log(1-v_jv_k)$。这就给出 (1)，其中 $\bar T_1=-g\pi\coth(\pi r)/2+O(g^3)$。

另有乘积核对。荷二时平均投影源可等价取 $r\pm i/2$，热权变为 $\tfrac12\coth(t/2)$。展开热分母并用上述 Laplace 公式，有

$$
\frac{Z_2}{Z_\phi}
=\frac{1-v^2}{(1+v^2)^2}
\exp\left(4\sum_{m\ge1}(-1)^m v^{2m}
   \int d\mu\,J_{2m}J_0\right)
\prod_{j\in\mathbb Z\setminus\{0\}}(1-vv_j)^2 .
\tag{7}
$$

具体地，(6) 的交叉中去掉 $K$ 的常数项后，两类三角投影合起来是 $-2\sum_{n\ge1,j\in\mathbb Z}(vv_j)^n/n$。$j=0$ 提供 $2\log(1-v^2)$，同纯差合并得到 (7)。$n=1$ 用 $\pm j$ 成对求和，且 $1-vv_j=ij/[x(r+ij)-x(r)]$ 对 $j\ne0$ 成立。


## 共同谱线与两个长度

**版本校核。** 1407.1736v1 的 GluonPaper.tex 第 959 行把 $F_{a,-b}$ 的 Gamma 比印成了第 1051 行弱耦合公式的倒数。二者相差与 $g$ 无关，不影响除 Born 后的 (1)。这里用第 1051 行与同版附件 expansions.txt 第 11 行 Pb 一致的直接五边形 Born 值 $\Gamma(1+(a+b)/2+ir-is)/(\Gamma(1+a/2+ir)\Gamma(1+b/2-is))$，也与 [1402.3307v1 附录 C 的 $F_{F\bar F}$](https://arxiv.org/pdf/1402.3307v1) 所给 $a=b=1$ 约定相合。附件第 3 行 Momentum 给出上文核对的动量号。由此及 [旧稿 work/bound-pair-leading-log.md 式 (2)–(5)](https://github.com/TheorySwampland/planar-n4-amplitude/blob/main/research/antipodal-amplitude-duality/work/bound-pair-leading-log.md)，剥去 $q$ 的荷二密度为

$$
\rho_2(r)=\frac{\Gamma(1+ir)^2\Gamma(1-ir)^2}{2}
=\frac{r^2}8\mu_3(r),\qquad
\mu_3=4\pi^2\operatorname{csch}^2\pi r .
$$

以下回到 $a=2$。取 $p_\Sigma=p_\phi(s_+)+p_\phi(s_-)$，$e_\Sigma=E_\phi(s_+)+E_\phi(s_-)-2$。以 $\tau$ 表示 OPE 时间，此处不用 [第二层](second.md) 的同名生成函数。令 $0<\eta<1$，定义

$$
\begin{aligned}
I_3^\uparrow&=\int_{\mathbb R+i\eta}\frac{dr}{2\pi}\,
 \mu_3 Z_\phi \exp(i\ell p_\Sigma/2-\tau e_\Sigma),\\
\mathcal C_2&=\int_{\mathbb R}\frac{dr}{2\pi}\,
 \rho_2 Z_2 \exp(i\ell p_2-2\tau(E_2-2)).
\end{aligned}
\tag{8}
$$

$\mathcal C_2$ 已除去 $q e^{-4\tau}$。在任意 $N\ge0$，有

$$
\left.\left[q^N\right]\left(
 \mathcal C_2+\frac1{32}D^2 I_3^\uparrow
 -\frac{q\ell}8 D I_3^\uparrow
\right)\right|_{\text{长度 }2N+1,\ 2N}=0 .
\tag{9}
$$

$D$ 固定 $\tau$。长度按 HPL 的变量字长加显式 $\ell,\tau$ 次数计算，有理前因子不计。因外面还有一个 $q$，这两层在 $L=N+1$ 圈是 $2L-1,2L-2$。

先把物理积分整体移到同一条线。$\rho_2$ 在零点正则，未拆的胶子源逐阶只含在 $1\pm ir,2\pm ir$ 的多伽马、常数和来自 $x(r\pm i)$ 的有理项，闭带 $0\le\Im r\le\eta$ 内没有极点。两侧指数衰减来自 $\rho_2$，故移线没有接触项。令

$$
h=2g\bar T_1,\quad p_\Sigma/4=r+h,\quad
W=(Z_2/Z_\phi)\exp(2ig\ell v).
$$

在 (1) 中只把 $v$ 展开成 $g/r$ 的幂，平均源保持不展开。由 $v=g/r+O((g/r)^3)$ 得

$$
\begin{aligned}
W&=1+(2h+2iq\ell)/r+\sum_{j\ge2}U_j/r^j,\\
r^2W&=(p_\Sigma/4)^2+2iq\ell(p_\Sigma/4)
 +\sum_{j\ge2}U_j/r^{j-2}-h^2-2iq\ell h .
\end{aligned}
\tag{10}
$$

前两项在 (8) 上由 $p_\Sigma/4=D/(2i)$ 实现，再除以八即得 (2)。特别地，交叉项符号与动量之和中 $h$ 的号必须一致才能这样配方。

余项的长度可直接估计。以 $\psi^{(m-1)}$ 或其减去常数的形式计权 $m$，$1/r$ 计权一，$\ell,\tau$ 各计权一，常数只需计权零。逐阶展开 Bessel 函数，源的 $g^m$ 系数取 $t^{m-1}$ 的 Laplace 积分，亚纯延拓后即为整数平移的上述多伽马与常数，权至多 $m$。$m=1$ 时先在被积式中减去共同的零端项，留下 digamma 差。初等指数 $I_b$ 的同阶系数也满足这个界。故 $[q^n]h$ 权至多 $2n-1$，$[q^n]U_j$ 权至多 $2n-j$，而

$$
[q^n]\big(Z_\phi\exp(i\ell(p_\Sigma-4r)/2-\tau e_\Sigma)\big)
$$

权至多 $2n$。因此 (10) 后三项乘这整个因子后，$q^N$ 系数的权至多 $2N-2$。它们在 $N=0$ 消失。

最后说明再乘 $\mu_3 A^{2ir}$ 作 Fourier 积分至多升一长。先取 $A>1$ 向上闭合，只有 $r=in$，$n\ge1$。在两行极点间的水平线上，提取 $A^{2ir}$ 和双曲函数后，剩余因子由反射式和多伽马渐近式至多按对数幂增长，故上边界趋零。令 $\delta=r-in$，整数移位递推将权 $d$ 因子的 $\delta^j$ 系数写成权至多 $d+j$ 的调和和、整数平移的倒幂和常数的组合。这里 $H_{n+c}^{(k)}$ 与 $(n+c)^{-k}$ 各计 $k$，有限个例外小 $n$ 单独取 Laurent 展开。此界也包括负 $j$ 的极部。$\mu_3$ 的双极点按权二计，$e^{2i\ell\delta}$ 的 $\delta^k$ 系数按 $k$ 计，故取留数后总权至多 $d+1$。

以 $A^{-2n}$ 求和不再增权。整数平移可用有限差分消去，再以部分分式与调和和的乘法公式化成嵌套和。无外部分母时，$\sum_{n\ge1}z^n H_n(\mathbf k)$ 对非空严格嵌套指标等于 $\operatorname{Li}_{\mathbf k}(z)/(1-z)$，有 $(n+c)^{-k}$ 时移指标后恰用这一份 $k$ 作为新增外层指标的权。因而只需参数 $z=A^{-2}$ 的 HPL 及有理函数。结论可沿正实 $A$ 延拓，或在 $0<A<1$ 时改向下闭合并另取零点留数。用 $d=2N-2$ 即证 (9)。

若保留物理逆核，(8) 两端在同样的源约定下逐阶多出的每项至少带一份权二以上的核常数，且相应减少至少两次变量权。这里直接对各自的原始积分应用上述估计即可，胶子 Born 的 $r^2$ 在 $r=in$ 只引入非负次的 $n$，等于生成函数的 $z\partial_z$，不增加长度。因此在所列谱与终端前提下，(9) 对这两层仍成立。(1)、(5) 的自由等式则不能据此升级成全权等式。

若把 $I_3^\uparrow$ 再换为相对位移三的坐标有限部，需要另外处理 $r=0,\pm i$ 的越极点差。逐阶极点仍在热格，按 [第二层的局部处方论证](second.md) 这些项只能形如 $P_0(\ell,\tau)+A^2P_+(\ell,\tau)+A^{-2}P_-(\ell,\tau)$。本节没有把它们设为零。也没有把单个纯胶子对的结论当作整个第二幂的比较。
