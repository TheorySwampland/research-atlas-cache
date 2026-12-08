# 两枚固定磁端中面旁的整层体项

取原非零接触记录 $R$，令 $q=e_1,t=e_2,n=e_3$。固定上、下磁窗中的任一对实际格点 $y,z$，写 $a_R=\chi_R/R^3$，$\delta_R=Ra_R$，$m=(y_n+z_n)/2$。在这些窗上 $G(y,z)\asymp a_R$，用逐对权 $R/[2G(y,z)]$。对 $E=-(B_4+B_6),-B_4,B_6$ 分别定义整层读数
$$
 U_E(k)=\frac{R}{2G(y,z)}
       \sum_{X_n=k}\langle E(X)\sigma_y\sigma_z\rangle .
$$
两个切向坐标都遍历整条格线。存在与端点无关的 $c,C>0$，对 $1\le b\le cR$ 有
$$
 \sum_{m<k\le m+b}|U_E(k)|
     \le C\delta_R (b+1)^2\frac{\log^2(2+R)}R+C/R .                  \tag{1}
$$
同样可以取中面下方。因而每个固定 $\eta>0$，预定厚度 $b=\lfloor\sqrt R/(\log R)^{1+\eta}\rfloor$ 的单侧无限薄层均可扣到绝对 $o(1)$。还可取更一般的 $b\to\infty$ 使 $\delta_R b^2\log^2(2+R)/R\to0$。若只保留原半空间，只取上述法向层与 $k>c_R$ 的交；(1) 允许对各层任意赋予模不超过一的权。这里 $c_R$ 是原物理切口，不要求实际磁端关于它对称。按原磁权 $g(y/R)f(z/R)G(y,z)/A_R^2$ 积回，(1) 仍为绝对误差上盖。

正 Coulomb 分支上，每个 $|k-m|\le b=o(R)$ 的完整层中，$X_q>y_q$ 的半层对三种 $E$ 都贡献至少一个固定正常数。因此在上述可扣除的完整薄层，两块实际区域的带符号和分别至少为 $cb$、至多为 $-cb+o(1)$，见 (5)。原物理切口上方的交集适用同样结论，右侧的 $b$ 换为实际保留的层数。例如原两窗各取有正权的小法向子区间，使 $m>c_R+c'R$，就保留全部这些层。逐磁端的 (1) 与[用两枚光滑镜像窗得到的纵线绝对和](cut-avoidance-bound.md)可以分别取用。

## 每个原族都化为两张相邻的通量面

在磁源之外，单点条件期望把每个完整原族分别化为
$d_X(k_E\sigma_X+\ell_E\sum_{i=\pm t,\pm n}\sigma_{X+i})$ 的两磁端矩，$d_X=\sigma_{X-q}-\sigma_{X+q}$。$k_E,\ell_E$ 是依原系数而定的常数；条件均值余项与两枚外磁自旋的矩在此为零。[完整四、六次的局部条件代数 (5)–(6)](fixed-root-cancellation.md) · [逐族纵线分部求和](cut-avoidance-bound.md) 在整根 $q$ 线上轴键差望远镜消去，横邻 $i,-i$ 给 $d_X\sigma_{X+i}-d_{X-i}\sigma_X$ 的线和。再沿 $t$ 求和只余法向差。写 $p=k+1/2$，$x$ 表示底端法向坐标为 $k$ 的切向格点，置
$$
 P_{x,p}=\sigma_{x,k}\sigma_{x+q,k+1}
                   -\sigma_{x+q,k}\sigma_{x,k+1},\qquad
 F(p)=\frac{R}{2G(y,z)}\sum_x\langle P_{x,p}\sigma_y\sigma_z\rangle .
$$
沿整根 $q$ 线挪一格即把 $d_X\sigma_{X+n}$ 的线和写成上式的面对角差。于是
$$
                      U_E(k)=\ell_E[F(k+1/2)-F(k-1/2)].              \tag{2}
$$
所用分部求和可在有限切盘先减去真空矩，边线余项由两条普通磁腿上盖而趋零。两根磁端与所取的层均有统一宏观缓冲。以 $(y_\parallel+z_\parallel)/2$ 为面内中心，盘内 $l\asymp R$，二倍外壳取 $l\asymp |x-(y_\parallel+z_\parallel)/2|_\infty$。将面对角差按过键 $q$ 镜写成奇磁差乘偶磁和的两项，外磁端须各接一种。折叠 FKG 及一格磁差给每个矩的绝对值 $\le C a_l^2/l$；$d_X\sigma_{X+i}$ 等带镜奇槽的矩有同一上盖。[两腿折叠](cut-connected-response.md) · [全方向磁差](translation-current-estimate.md) 因 $a_l\le C\delta_R/l$，在 $|p-m|\le c'R$，$F$ 的逐面元绝对和至多 $CR\delta_R$，半径 $L\ge CR$ 外的部分至多 $CR^2\delta_R/L$。

## 两侧法向缓冲与中面的二阶差

格点反演 $X\mapsto y+z-X$ 交换磁端。一个面元的 $AD,BC$ 两对角各自保持，法向高度变为 $2m-p$。取关于上述面内中心对称的方盘，以面元中心判断是否入盘，半径 $L=R^4$。此盘与高度无关。截断通量 $F_L(p)$ 对每个合法的半整数高度精确满足 $F_L(p)=F_L(2m-p)$。其在同一缓冲内的逐高度误差为 $O(\delta_R/R^2)$。

给截断通量作法向解析插值。用原法向 OS 转移 $T$，$M_x$ 为点自旋乘子，两态是以两磁端面内坐标插入的单磁态 $M_{y_\parallel}\Omega,M_{z_\parallel}\Omega$。在两端之间的矩阵元，从下到上按序插入
$$
 T^{p-1/2-z_n},\qquad
 \sum_{x\in D_L}(M_xTM_{x+q}-M_{x+q}TM_x),\qquad
 T^{y_n-p-1/2}.
$$
乘上 $R/[2G(y,z)]$ 即恢复每个格高度。中间算符范数至多 $2|D_L|$，两端态范数为一。当两个指数实部均为正，复幂是解析压缩算符；零谱上的取值为零。[物理一步的切面表示](sharp-even-cut.md) 设 $H$ 为 $c'R$ 的固定小比例取整至 $m\pm H$ 为半整数。可先对 $p\leftrightarrow 2m-p$ 平均这个解析函数，保持其在格高度的值。对 $v=(p-m)/H$，所得偶解析函数在 $[-1,1]$ 的一个固定 Bernstein 椭圆内有 $C R^D$ 的上界，$D$ 是绝对常数；这是因为 $|D_L|=O(R^8)$ 且记录上 $1/G(y,z)\le C R^{5/3}$。

其 Chebyshev 级数取到 $N=\lceil C_0\log(2+R)\rceil$。由椭圆上的 Cauchy 积分，上述偶多项式 $Q$ 在 $[-1,1]$ 的一致误差可压至 $R^{-8}$。在合法的 $H^{-1}$ 格网各点有 $|Q|\le CR\delta_R+R^{-8}$。由 Markov 不等式 $\|Q'\|_\infty\le N^2\|Q\|_\infty$，距格网至多 $1/H$，故该网控制整段 $\|Q\|_\infty\le C R\delta_R$。在内半段上再用 $Q(\cos\theta)$ 的三角多项式 Bernstein 不等式两次，得 $|Q''(v)|\le C N^2 R\delta_R$。偶性给 $Q'(0)=0$。对原式 (2) 相邻的两个格网点，恢复两个 $1/H$ 的尺度因子，得到
$$
 |U_E(k)|\le C\delta_R\frac{(|k-m|+1)\log^2(2+R)}{R}
                       +C(\delta_R/R^2+R^{-8}),\qquad |k-m|\le cR.   \tag{3}
$$
此处只用了相邻两个格点上 $F_L-Q$ 的误差，无需对无限面的复插值取绝对和。求和即为 (1)。

## 正 Coulomb 分支上的两个发散部分

回到原两固定磁端。取一条 $t$ 坐标为 $u$、法向坐标为 $k$ 的 $q$ 线。写
$$
 C_a=\operatorname{Cov}(\sigma_{(a,u,k)}\sigma_{(a+1,u,k)},
                                  \sigma_y\sigma_z).
$$
当 $a>y_q$，两端均在锚点负侧。保留各自全部原系数时，三种 $E$ 各自的核均下盖 $c(C_{a-1}-C_a)\ge0$。[反射奇臂与原系数 (2)、(8)–(9)](reflected-ursell-response.md) $C_a\to0$，故整条右射线下盖 $c C_{y_q}$。取 $x=(y_q,u,k)$，两份交叉配对扣去的四源并合质量相同，余者均非负，给
$$
 C_{y_q}\ge
  |G(x-y)G(x+q-z)-G(x+q-y)G(x-z)| .                                \tag{4}
$$
若 $|u-y_t|\le R$ 且 $|k-m|\le cR$，两枚磁腿距均为 $\asymp R$。靠近 $y$ 的腿在 $q$ 坐标为零，由反射偶性和二阶磁差界，一步差为 $O(R^{-3})$。另一腿的 $q$ 位移 $y_q-z_q\ge c'R$，由原磁核 $G(w)\sim A_c/|w|$ 及一阶差的局部一致极限，一步差的绝对值至少为 $c/R^2$；每条普通腿至少为 $c/R$。[分离磁核的导数](translation-current-estimate.md) 因而 (4) 至少为 $c/R^3$。有 $\asymp R$ 个这样的 $u$，逐对 Ward 权 $R/[2G(y,z)]\asymp R^2$，其余各右射线也非负。故在每个这样的层
$$
 U_E(k;X_q>y_q)\ge c,\qquad
 U_E(k;X_q\le y_q)=U_E(k)-U_E(k;X_q>y_q).                           \tag{5}
$$
在 (1) 所许的 $b\to\infty$ 上，整片右区至少给 $cb$，其补区至多给 $-cb+o(1)$。两者保有真实磁端、原法向层及全部原系数。故在带原窗的半空间中，可以按每对真实端点去掉其法向中面以上这批完整层与半空间之交。剩余体项的阶一系数仍须与固定接触匹配。

## 两个分支上同一批正磁权的固定端点

上述反号发散也能在弱分支上用原记录的轴向磁落差证出。在非零接触所用的二进记录 $R=2^d+2$，存在一批**与层号无关**的固定端点对 $\mathcal P_R$，其原磁权总和有固定正下界。每对都满足 $m>c_R+c'R$，对所有 $1\le j\le b=o(R)$，有
$$
 U_E(\lfloor m\rfloor+j;X_q>y_q)\ge c\delta_R .                      \tag{6}
$$
取
$$
             b=\left\lfloor\frac{\sqrt{R/\delta_R}}
                                     {\log^2(2+R)}\right\rfloor .
$$
因 $R\delta_R=\chi_R/R\gtrsim R^{1/3}$，$b=o(R)$ 且 $b\delta_R\to\infty$。故在每对这些实际格点所确定的**完整**正侧薄层上，(6) 合计至少 $c\sqrt{R\delta_R}/\log^2(2+R)$，补半层的读数至多为其相反数加 $o(1)$。而 (1) 的逐层绝对上界在两分支均为 $O(1/\log^2(2+R))$。在原全磁窗、全半空间中取相同定义的薄层交集时，所有源对在右区的贡献非负，因而同一发散下界也传给原窗总和。

为证，写 $w_n=y_n-z_n$，取 $|w_n/R-0.09|\le0.001$，令 $h_0=\lfloor w_n/2\rfloor$。沿整数 $0.6R\le l\le2.2R$，
$$
 D(l)=G(l,0,h_0)-G(l+1,0,h_0)\ge0,\qquad
 \sum_l D(l)\ge G(2^dq)-G(2^{d+1}q)\ge c a_R .
$$
因近端一范数小于 $2^d$、远端无穷范数大于 $2^{d+1}$，前一下界由 MMS 及望远镜求和得到，后一下界正是[原两窗的接触记录](flat-flux-calibration.md)所用二进磁落差。原一阶差给 $D(l)\le C a_R/R$，所以对每个所选 $w_n$，至少 $cR$ 个 $l$ 有 $D(l)\ge c'a_R/R$。取 $y_q-z_q$ 属于这些 $l$，另取 $|(y-z)_t|\le0.002R$，下端 $z_n/R$ 在 $1/4-0.045+[0.003,0.004]$ 内。按原窗的正区间，每个这样的三坐标位移允许的带原窗权 $g f$ 的平移总和至少为 $cR^3$：切向两个正区的重叠长度在给定 $l$ 段上一致为正，上、下法向坐标仍在各自半径 $0.01$ 的正 bump 内。这给 $\mathcal P_R$ 至少 $cR^6$ 的窗权，且其中 $m>c_R+0.002R$。再乘 $G(y,z)/A_R^2\asymp R^{-6}$ 可见磁权下界。

在 (4) 取 $x=(y_q,z_t+v,\lfloor m\rfloor+j)$，则 $x-z=(l,v,h_0+j)$。格二阶磁差界给远腿原一步差相对 $D(l)$ 的绝对改变量至多 $C(|v|+j)a_R/R^2$。因此 $|v|\le c''R$（$c''$ 固定充分小）、$1\le j\le b=o(R)$ 时，远差仍至少 $c'a_R/(2R)$。$G(x-y)\ge c a_R$，而在 $x_q=y_q$ 的近腿轴向一步差至多 $Ca_R/R^2$，因为该腿轴向偶。远普通腿至多 $Ca_R$。故 (4) 逐条给 $c a_R^2/R$。计 $\asymp R$ 根实际右射线并乘 $R/[2G(y,z)]$，即证 (6)。其余横坐标及其余端点对在右射线的定号由同一真实反射奇臂比较保证。

另对缓冲内任一原先给定的法向切口（可以与 $m$ 相隔固定宏观距离），第三节的内段一次 Bernstein 界给每个完整层 $|U_E(k)|\le C\delta_R\log(2+R)+C/R^2$。可把 Chebyshev 区间取在该切口附近，证明只用两边的磁缓冲。因而在 $\delta_R\log R\to0$ 的弱尺度，对所有实际端点对，原固定切口旁 $b\to\infty$、$b\delta_R\log R\to0$ 的整层也允许直接在绝对和内剔除。对一般弱尺度，无额外速率的估计是磁端中面旁的 (1) 和 (6)。
