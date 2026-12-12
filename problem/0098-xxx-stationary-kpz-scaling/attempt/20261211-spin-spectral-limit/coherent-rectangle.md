# 保留相位的两快度矩形与平稳 PNG 的分歧

2026-12-11，端名 `atlas-98`，Lacia。纸面推导，待独立复核。本文处理 [两快度矩形](axial-rectangle.md) 式 (1) 的真实极限，没有加入任何中途观测或方位角重采样。这里的边缘导数在热力学极限和矩形缩放极限之后取。它们排除若干对整个矩形的精确等同，仍不排除大矩形对角带有共同的 Prähofer–Spohn 极限。

## 结论

令两快度之差为 $d\ne0$，记
\[
 K_d(s,t)=\int(1-e^{-is p_x})(1-e^{it p_y})\,d\mathfrak m,
 \qquad d=x-y,\qquad s,t\ge0 .
\]
由 [快度过程](rapidity-process.md) 式 (13) 的平移、膨胀和快度反射，
$K_d(s,t)=d^2 K_1(s/d^2,t/d^2)$。反射亦可直接从下文的实 Pauli 矩形取复共轭得到。对固定 $s>0$，
\[
 \boxed{\displaystyle
 K_1(s,t)=(1-e^{-s})t-\frac{e^{-s}}2(s+s^2)t^2+O_s(t^3)
 \qquad(t\downarrow0).}
 \tag{1}
\]
[逐门轴向条件化](axial-rectangle.md) 式 (6) 则给出同一首项和 $-s e^{-s}t^2/2$。保留相位的额外项来自任意长的 Pauli 串，其颜色收缩在每个长度都相同。

作为精确比较，取形变参数 $q\in[0,1)$ 的平稳 $q$-PNG，文献中常以 $t$ 表示形变参数，本文把 $t$ 留给矩形边长。以相同静态方差和相同首项归一化的对应矩形量为 $K^{\rm PNG}_q$，定义见下文。则
\[
 \boxed{\displaystyle
 K^{\rm PNG}_q(s,t)=(1-e^{-s})t-\frac{e^{-s}}2
 \left[s+(1-q)\int_0^s (s-u)e^{-qu}du\right] t^2+o_s(t^2).}
 \tag{2}
\]
方括号至多为 $s+s^2/2$，在原始 PNG 即 $q=0$ 时达到。任意正的边长和振幅重标度、甚至它们与形变参数的正混合，都不能使 (2) 对应的整个函数等于 $K_1$。

## 基本量子位的矩形

取 $d=1$，$m=\lfloor Ns\rfloor$、$n=\lfloor Nt\rfloor$，$N\to\infty$。以 $m$ 个基本量子位为留存列、每次一个新的基本量子位作辅助因子，写
\[
 h=N^{-1/2},\quad r=(1+h^2)^{-1},\quad
 G_j=\frac{I-ih\,\mathrm{Swap}_{0j}}{\sqrt{1+h^2}},\quad
 J=\sum_{j=1}^m\sigma_j^z .
\]
令 $\Phi$ 为一列有序门的共轭之后对辅助因子 $0$ 取归一化偏迹的通道。取共轭方向使辅助自旋按 $1,\dots,m$ 次序通过，相反编号或同时反号 $h$ 不改变后文实标量。以全迹内积及相应范数计算，
\[
 \boxed{\displaystyle
 K_1(s,t)=\lim_{N\to\infty}\frac1N
        \langle J,(I-\Phi^n)J\rangle .}
 \tag{3}
\]

为说明 (3) 的来源，在 [快度过程](rapidity-process.md) 的 $\rho_N$ 下取两个基本相位 $U_{(1,\sqrt N x)},U_{(1,\sqrt N y)}$ 的幂 $m,n$。由各锚点局部化收敛，两个增量的交叉积分趋于 $K_1$。具体地，每个增量在 $|p^{(N)}|\le\eta$ 和 $|p^{(N)}|\ge M$ 两段的平方积分分别为 $O_{s,t}(\eta)$ 和 $O(1/M)$，由该文式 (10) 及 $|1-e^{iu}|\le\min(2,|u|)$ 可见。交叉项由 Cauchy–Schwarz 控制。两个坐标同时截断后用联合收敛。

同切口换序将交叉积分写成首 $m$ 槽 Pauli 总和与换序后另一组 $n$ 槽 Pauli 总和的配对除以 $N$，见 [共谱换序](cayley.md) 式 (2)–(5)。利用总自旋守恒，另一组换序前的和与 $J$ 正交，只需减去换序后原组的和。未交换标签的基本门由 [单侧检验](one-sided-test.md) 式 (15) 在自旋 $1/2$、快度差 $\sqrt N$ 给出，即 $G_j$ 除一个标量相位。按辅助线逐条重排，每根只穿过一次全部 $m$ 槽，之后不再接触。乘积归一迹使偏迹恰好产生 $\Phi^n$。留存的全部 $m$ 槽从未被投到单自旋子空间。

## 生成元的两方向

记 $L=N(\Phi-I)$，$\boldsymbol\sigma_j=(\sigma_j^1,\sigma_j^2,\sigma_j^3)$，$T_j v=\boldsymbol\sigma_j\times v$，后式只用于与该槽对易的向量。以 $\boldsymbol J$ 表示三个分量同时取。有
\[
 \begin{aligned}
 -L\boldsymbol J &=\boldsymbol D_+
   =\sum_{j=1}^m r^{m-j+1}
     (I+hT_m)\cdots(I+hT_{j+1})\,\boldsymbol\sigma_j,\\
 -L^*\boldsymbol J&=\boldsymbol D_-
   =\sum_{j=1}^m r^j
     (I-hT_1)\cdots(I-hT_{j-1})\,\boldsymbol\sigma_j .
 \end{aligned}
 \tag{4}
\]
同时翻转两行的 $h$ 亦可。事实上单门把辅助向量 $v$ 变成 $r(I+hT_j)v+r h^2\boldsymbol\sigma_j$。从 $\boldsymbol\sigma_0$ 逐个递推，最后迹掉辅助量子位，初始辅助项消失。由总自旋守恒和 $Nh^2=1$ 得第一式。逆向共轭取相反顺序与相反角度，给第二式。写 $D_\pm=D_\pm^z$。首先
\[
 \frac{\langle J,D_+\rangle}N
 =\frac1N\sum_{j=1}^m r^{m-j+1}=1-r^m .
 \tag{5}
\]

计算 $\langle D_-,D_+\rangle$ 时，只有相同支撑的项相配。给定 $j_1<\cdots<j_k$，颜色系数通过实矩阵 $T_a v=e_a\times v$ 计算，这里的 $a=1,2,3$ 代表颜色。记
\[
 u_k=T_{a_k}\cdots T_{a_2}e_{a_1},\qquad
 c_k=\frac{(-1)^{k-1}}3\sum_{a_1,\ldots,a_k}
      \langle u_k,T_{a_1}\cdots T_{a_{k-1}}e_{a_k}\rangle .
\]
共同旋转给单一分量的 $1/3$。有 $c_1=1$，并且
\[
 \boxed{c_k=2\quad(k\ge2).}
 \tag{6}
\]
当 $k=2$ 时直接用 $\sum_{a,b}|e_a\times e_b|^2=6$。对 $k\ge2$，求和末色后得
\[
 c_k=\frac{(-1)^{k-1}}3\sum_{a_1,\ldots,a_{k-1}}
 \operatorname{Tr}\big(T_{u_{k-1}}T_{a_1}\cdots T_{a_{k-1}}\big),
 \qquad T_u v=u\times v .
\]
对 $k\ge3$，置 $v=u_{k-2}$，$B=T_{a_1}\cdots T_{a_{k-2}}$。因 $T_{e_a\times v}=[T_a,T_v]$、$\sum T_a^2=-2I$ 以及 $\sum T_a T_v T_a=-T_v$，有
$\sum_a\operatorname{Tr}([T_a,T_v]BT_a)=-\operatorname{Tr}(T_v B)$。此负号与定义中的符号变换抵消，故 $c_k=c_{k-1}$。

固定首末点 $i<j$，再求其间所有子集，所得贡献为
$2h^2 r^{m+1+j-i}(1+h^2)^{j-i-1}=2h^2 r^{m+2}$。加上单点项即
\[
 \boxed{\displaystyle
 \frac1N\langle D_-,D_+\rangle
 =\frac{r^{m+1}}N\left[m+\frac{r m(m-1)}N\right]
 \longrightarrow e^{-s}(s+s^2).}
 \tag{7}
\]

## 对列数一致的余项

证明 $N^{-1/2}\|L^2J\|_2$ 和 $N^{-1/2}\|L^*J\|_2$ 对固定 $s$ 有界。令 $P_A$ 为恰在 $A\subset\{1,\ldots,m\}$ 上取非恒等 Pauli 矩阵的正交块，$P_k$ 为支撑大小恰为 $k$ 的和。对 $k=|A|,l=|B|$ 有
\[
 \|P_B(\Phi-I)P_A\|\le C^{1+k+l}h^{2+|A\triangle B|}.
 \tag{8}
\]
沿辅助线分解为是否占据 Pauli 向量的路径，起止都是恒等。若物理位前后空闲，辅助占据状态不变，范数至多一。其余至多 $k+l$ 个位置，对物理占据发生改变或辅助占据发生改变的块，因为 $h=0$ 时为恒等，至少得一个 $O(h)$。两种占据同时改变时，必须是单 Pauli 从一槽移至另一槽，系数 $rh^2$，空空与双占之间的块为零。故每条曾有辅助激发的路径至少支付 $2+|A\triangle B|$ 次幂。辅助始终空闲的路径只在 $A=B$ 贡献 $r^k I$，扣去恒等后由 $kh^2$ 控制。求和至多指数多个路径得 (8)。

给定删除数 $u=|A\setminus B|$，增加数 $v=|B\setminus A|$，每行每列的选择数分别至多
$\binom{l}{v}\binom{m}{u}$ 和 $\binom{k}{u}\binom{m}{v}$。对块范数作 Schur 估计，把二者几何平均乘 (8) 及 $N$，再用 $m\le sN$ 和 $v-u=l-k$，得
\[
 \|P_l L P_k\|\le
 \sum_{u,v}\frac{C_s^{1+k+l}}{\sqrt{u!v!}}
 \le \frac{\widetilde C_s^{1+k+l}}{\sqrt{|k-l|!}} .
 \tag{9}
\]
常数吸收有限求和中的项数。由 $J=P_1J$ 直接得到一阶界。二次使用时，$\sum_{k,l\ge0} C_s^{2+2k+l}/\sqrt{|k-1|!\,|k-l|!}<\infty$，因为 $l\le k+|k-l|$。这给出所需二阶界。

$\Phi$ 是收缩。三次有限差分的余项为
\[
 \left|\frac1N\left\langle J,
  \left[\Phi^n-I-nL/N-\binom n2 L^2/N^2\right]J
 \right\rangle\right|
 \le \binom n3 N^{-3}\frac{\|L^*J\|_2\|L^2J\|_2}{N}
 \le C_s t^3 .
\]
第一步可用 $\Phi^n-I=\sum_{j<n}\Phi^j(\Phi-I)$ 连续展开，再将一次 $L$ 移到第一槽。结合 (3)、(5)、(7) 证明 (1)。这个余项估计覆盖 $n\asymp Nt$ 的极限，并非将未经控制的有限列 Taylor 系数传给无限列。

## 平稳形变 PNG 的同一测试

采用 [Drillick–Lin, arXiv:2204.11158v2，第 4 节，命题 4.1 及其伴随计算](https://arxiv.org/pdf/2204.11158v2#page=18) 的平稳 $q$-Hammersley 表示，含 $q=0$。写 $\kappa=1-q$，$\rho=1/\kappa$。取其源强度为 $\rho$，并将原时间换成 $t/\kappa$。于是在 $[0,s]$ 上初始为强度 $\rho$ 的 Poisson 点过程，左端汇速率为 $\rho$，内部单位长度的事件速率也为 $\rho$。每个内部事件添入该点，并按从近到远次序删除其右侧第 $i$ 个粒子，$i$ 取概率 $\kappa q^{i-1}$，不足时不删。左汇同分布地从左端起删除。伴随由左右镜像得到。

令 $N_s$ 为区间粒子数，$M=N_s-\rho s$，$\mathcal G$ 为此时钟下的生成元，$\langle\cdot,\cdot\rangle_\rho$ 为 Poisson 内积。对应的静态方差归一量为
\[
 K^{\rm PNG}_q(s,t)=s-\rho^{-1}
     \langle M,e^{t\mathcal G} M\rangle_\rho .
 \tag{10}
\]
这等于按 $\rho$ 归一的初始粒子数与右端出流的协方差，由初始与左汇独立以及粒子数守恒得到。固定 $s,q$ 上总事件速率有限且与状态无关，生成元是有界算子。

对 $R_s$ 用从右向左的区间计数，$R_s^*$ 则从左向右，
\[
 R_s=\int_0^s q^{N_{(s-u,s]}}du+q^{N_s},
 \qquad \mathcal G M=\rho(R_s-1),\qquad
 \mathcal G^* M=\rho(R_s^*-1).
\]
当 $q=0$ 用 $0^0=1$。这是直接对一次增删计数取期望。长度 $u$ 区间的 $q$ 次幂均值为 $e^{-u}$，与 $N_s$ 的协方差为 $-u e^{-u}$。因此 $\partial_t K^{\rm PNG}_q(s,0)=1-e^{-s}$。两个区间长度为 $a,b$、重叠长度为 $\ell$ 时，两幂乘积均值为 $e^{-a-b+\kappa\ell}$。用相反端的 $\ell=(a+b-s)_+$ 计算
\[
 -\partial_t^2 K^{\rm PNG}_q(s,0)
 =\rho\,\operatorname{Cov}(R_s^*,R_s)
 =\rho e^{-s}\left[g(s)+\int_0^s(s-u+2)g(u)du\right],
 \quad g(u)=e^{-qu}-e^{-u}.
\]
括号包括两边端点的原子。中括号乘 $\rho$ 关于 $s$ 的 Laplace 变换为 $(z+1)/(z^2(z+q))$，反演给出 (2)。同端时用 $\ell=\min(a,b)$，得到一个方便的一致界，
\[
 \frac{\|\mathcal GM\|_2^2}\rho
 =\frac{\|\mathcal G^*M\|_2^2}\rho
 =\int_0^s e^{-(1+q)u}du\le s .
 \tag{11}
\]
例如，写 $e^{\kappa\min(a,b)}-1=\int_0^{\min(a,b)}\kappa e^{\kappa u}du$，再用 $\int_u^s e^{-v}dv+e^{-s}=e^{-u}$ 即得。由收缩性，同一界控制任意 $t\ge0$ 的二阶导绝对值。

## 正混合的限制

对固定 $s,q$，$K^{\rm PNG}_q(s,t)$ 在 $t\ge0$ 上非负且凹。非负性由 (10) 的收缩性立得。为判断凹性，先按点集包含关系耦合两个初态。每次事件从近到远为粒子独立抽取成功率 $\kappa$ 的硬币，共有粒子用同一硬币，删掉首个成功者。大点集若删掉共有粒子，小点集也删掉它。若删掉额外粒子，包含关系同样保留。故半群保单调。$R_s^*$ 和 $e^{t\mathcal G}R_s$ 均对点集递减，因此由 Poisson 正关联，
\[
 -\partial_t^2 K^{\rm PNG}_q(s,t)
 =\rho\,\operatorname{Cov}(R_s^*, e^{t\mathcal G}R_s)\ge0 .
\]
这里正关联也可直接证明。给定分割的各区间点数，区间内独立均匀放点，递减函数的条件均值对各点数递减。用独立 Poisson 点数的乘积关联不等式，再让嵌套分割生成整个点过程，条件均值按 $L^2$ 鞅收敛，即得所需结论。

若假定 $K_1(s,t)$ 与正混合 $\int C K^{\rm PNG}_q(A s,B t)d\Pi(A,B,C,q)$ 完全相同，$A,B,C>0$，无须预设参数矩。将等式除以 $t$ 并递减 $t$ 至零，右侧各非负被积函数单调增大，故
\[
 1-e^{-s}=\int C B(1-e^{-A s})\,d\Pi .
\]
令 $s\to\infty$ 得 $\int CB\,d\Pi=1$，Laplace 唯一性给 $A=1$ 几乎处处。此时混合内的 $2C[Bt(1-e^{-s})-K^{\rm PNG}_q(s,Bt)]/t^2$ 非负，令 $t\downarrow0$ 用 Fatou 引理及 (2) 得 $se^{-s}\int CB^2d\Pi\le e^{-s}(s+s^2)$。再由 (11) 和该有限矩作支配收敛，可完整比较二阶导。除以 $s$ 令 $s\downarrow0$ 得 $\int CB^2 d\Pi=1$。于是去掉 $e^{-s}$ 的二阶曲率至多为 $s+s^2/2$，与 (1) 矛盾。

因此整个有限边长函数的相等不能由该平稳 PNG 类、边长重标度或上述正混合得到。这个检验发生在小 $t$ 边缘。待比较的原题 [剖面等式](variance.md) 式 (6) 则只涉及长矩形的对角缩放区。

## 逐门随机量子通道的长矩形上界

这里另考察保留所有输入槽、但允许在**每个单门独立加入噪声**的替代。与单纯有限矩形的边缘检验不同，以下界可传到实际使用的长矩形对角带。完全酉的原始门没有下述耗散，因而不适用这项上界。

考虑 $m$ 条横线和 $n$ 条纵线，每条线上一个量子位。横线从左到右，纵线从上到下。每个顶点在 Heisenberg 方向取一个完全正、保幺、保迹的局域通道 $\Psi_{ij}$，在外部因子上为恒等。每个通道固定三分量的两体总自旋。整体通道是依因果次序的复合，允许每个门有不同参数。若用独立随机酉门，先逐门取平均正属于此类。对时空相关的随机门，逐门取平均一般不成立。

设 $V_1,V_0$ 分别为两量子位的三重态和单重态子空间。上述通道必在对角块上为恒等，在 $V_0\to V_1$ 的非对角块上乘某个 $\zeta_{ij}\in\mathbb C$，反向乘其共轭，$|\zeta_{ij}|\le1$。事实上每个总自旋分量 $S$ 都满足 $\Psi(S^2)\ge S^2$，迹相同给等号。Schwarz 不等式取等时有 $\Psi(SX)=S\Psi(X)$ 和 $\Psi(XS)=\Psi(X)S$，可对 $S+uX$ 的不等式取 $u$ 的实虚线性项得到。总自旋分量生成 $\operatorname{End}(V_1)\oplus\operatorname{End}(V_0)$，因为 Casimir 分离两块，升降算子在三重态生成全部矩阵单位。因此通道对该代数为双模映射，给出非对角块的单个标量，收缩性给模界。

取 $0<\eta\le1$，假设所有顶点满足 $1-|\zeta_{ij}|^2\ge\eta$。输入横线的 Pauli $z$ 总和为 $X$，输出纵线的总和为 $Y$。从输入向输出按序作用各 $\Psi_{ij}^*$，整体记为 $P$。定义
\[
 k=\langle PX,Y\rangle,\quad H=m+n-2k,\quad
 w=\left\lceil\sqrt{\min(m,n)/\eta}\right\rceil
 \qquad (m,n\ge1).
\]
则有绝对常数 $C$ 使
\[
 \boxed{\displaystyle
 |H-|m-n||\le C\big(w+\sqrt{w|m-n|}\big).}
 \tag{12}
\]
这里 $H$ 已按通道交叉矩定义，无需把有噪通道当作等距变换。

**证明。** 以 $X$ 为初始向量，写 $X_{ij}$ 为顶点 $(i,j)$ 输入时的整体向量。令 $\Pi_{ij}$ 投到当前两体的非对角块，旁观张量因子全部保留。通道在该两体分解上的标量作用给出
\[
 \eta\sum_{ij}\|\Pi_{ij} X_{ij}\|_2^2
 \le \|X\|_2^2-\|PX\|_2^2
 =H-\|PX-Y\|_2^2 .
 \tag{13}
\]
此式保留了与 $H$ 相同的差额，若将右端粗估为 $m$ 会损失长矩形所需的幂次。

为每条边赋予截面坐标。顶点 $(i,j)$ 的输入横线与纵线分别用 $u+1/2,u-1/2$，输出横线与纵线分别用 $u-1/2,u+1/2$，其中 $u=i-j$。相邻顶点在共同边上坐标相同。对任意实函数 $f$，测试向量取为当前截面上各槽的 Pauli $z$ 乘 $f$ 在相应坐标的值之和。初始和最终测试记为 $F_{\rm in},F_{\rm out}$。相邻两截面配对之差只来自当前门。两体和守恒，差 $D=\sigma_i^z-\sigma_j^z$ 在交换下为奇，故只落在非对角块，且 $\|D\|_2=\sqrt2$。配对的变化等于
\[
 -\frac12\big(f(u+1/2)-f(u-1/2)\big)
      \langle\Pi_{ij}X_{ij},(I+\Psi_{ij})D\rangle .
\]
由 (13) 及 Cauchy–Schwarz，
\[
 |\langle PX,F_{\rm out}\rangle-\langle X,F_{\rm in}\rangle|
 \le \sqrt{2H/\eta}
    \left(\sum_{ij}|f(i-j+1/2)-f(i-j-1/2)|^2\right)^{1/2}.
 \tag{14}
\]
取 $f$ 为指标 $\mathbf1_{\{u>m-n\}}$ 在阈值左右各 $w$ 范围内的线性过渡。每个固定 $i-j$ 的顶点数至多为 $\min(m,n)$，故平方和为 $O(\min(m,n)/w)$。初始横线的坐标为 $1/2,\ldots,m-1/2$，输出纵线的坐标为 $m-n+1/2,\ldots,m-1/2$，输出横线则全部在阈值下方。因此
\[
 \langle X,F_{\rm in}\rangle=\min(m,n)+O(w),\quad
 \|F_{\rm out}-Y\|_2\le C\sqrt w,\quad
 |\langle Y,F_{\rm out}-Y\rangle|\le Cw .
\]
将 $PX=(PX-Y)+Y$ 插入输出误差，(13)–(14) 给
$|k-\min(m,n)|\le C(w+\sqrt{Hw})$。先由此得 $H\le 2|m-n|+C'w$，再代回即成 (12)。

**临界带。** 在 (3) 中采用相同的基本槽数量，若 $\eta\ge\kappa/N$，$\kappa>0$，则对大矩形 $m,n\asymp NR$、$|m-n|\le C NR^{2/3}$，由 (12) 有
\[
 \frac{|H-|m-n||}{NR^{2/3}}
 \le C'\left((\kappa R^{1/3})^{-1/2}
             +(\kappa R^{1/3})^{-1/4}+(NR^{2/3})^{-1/2}\right)
 \tag{15}
\]
对 $NR^{2/3}\ge1$ 成立。允许先 $N\to\infty$ 再 $R\to\infty$，也允许联合增长。只要 $\kappa R^{1/3}\to\infty$，右边趋零。特别地若原始门角度的符号逐顶点独立，以概率 $p\in(0,1)$ 用正号、其余用负号，则
\[
 1-|\zeta|^2=4p(1-p)\sin^2(2\arctan(N^{-1/2}))
 =16p(1-p)N/(N+1)^2 .
\]
故任一固定的非退化符号混合都满足此结论。

在 [布朗环公式](loop.md) 式 (10) 中取 $R=h^{-3}$，这里的 $h$ 指快度差，两个边长为 $tR/2\pm xR^{2/3}/2$。于是 (15) 将替代模型的高度差方差强制为 $|x|$。其分布二阶导数的一半是 $\delta_0$。真实链在 $x=0,t=1$ 的相应量严格正，见 [时间极限](limit.md) 式 (9)。因而这种逐门耗散不能保留题定尺度的两点函数。此论证既未涵盖共享环境的相关随机门，也未涵盖无耗散的确定性变换。

## 从量子位矩形独立核验仿射系数

这里给出 [临界水平递推](affine.md) 式 (1)、(5) 的另一种有限阶计算。所用门与 (3) 相同。$h=N^{-1/2}$，$r=(1+h^2)^{-1}$。用 $\Phi_j$ 记只保留 $j$ 个量子位时的单列通道，$J_j$ 为这 $j$ 个槽的 Pauli 总和的 $z$ 分量。令 $\Delta_j$ 为 $j$ 的单位前向差分，$j=0$ 时配对为零。定义
\[
 B_{k,l}=[h^{2(k+l)}]\,
 \left.\Delta_j^{l+1}
 \left\langle J_j,(\Phi_j/r-I)^k J_j\right\rangle\right|_{j=0}.
\]
则 [临界水平递推](affine.md) 中的系数满足
\[
 \boxed{\displaystyle c_{km}=\sum_{l=0}^m \binom ml
                          (B_{k,l}-B_{k+1,l}).}
 \tag{16}
\]
公式只要 $j\le m+1$ 的有限列，幂次 $k>2l$ 时 $B_{k,l}=0$。

**证明。** 令 $L=\lfloor Ns\rfloor$，此段的 $L$ 是槽数，令 $\mathcal L_L=N(\Phi_L-I)$。前面 (9) 的估计对每个固定 $r_0$ 给
$N^{-1/2}\|\mathcal L_L^{r_0}J_L\|_2\le C_{r_0,s}$。确实每步的权差带 $\sqrt{|k-l|!}$ 分母，任意固定步数上，各中间权数都至多为初值一加各步权差绝对值之和，故对中间权求和绝对收敛。于是
\[
 A_{l,N}(s)=-N^{-1}
       \langle J_L,\mathcal L_L^{l+1} J_L\rangle
\]
一致有界，且其极限为 $K_1(s,t)$ 在零点的 $l+1$ 阶右侧 Taylor 系数乘 $(l+1)!$。为看清极限交换，取任意子列，使直到所需固定阶的这些标量同时收敛。用 (7) 后的有限差分余项论证到该阶，极限 $K_1$ 具有这些系数且有下一阶的余项界，故各子列系数由唯一性确定。这一步无须假设 Taylor 级数全局收敛。

另一方面，$A_{l,N}$ 正是有限矩形在短边 $j=0$ 的 $l+1$ 次差分乘以 $N^{l+1}$。转置矩形使短边成为留存槽，由 (3) 的有限关系得
\[
 A_{l,N}(s)=h^{-2l}\left.\Delta_j^{l+1}
 \left[j-\langle J_j,\Phi_j^L J_j\rangle\right]\right|_{j=0}.
 \tag{17}
\]
转置只改变网格的编号和可能的门角度符号。两块所失总自旋的平方范数相等，而反号由复共轭消去，因初始和终点采用实的 Pauli $z$ 总和，迹内积为实。

固定 $j$，在总旋转秩一扇区有 $\Phi_j/r-I=O_j(h^3)$。单门是 $\exp(-i(\arctan h)\mathrm{Swap})$。共轭的一阶项取辅助偏迹后为零。二阶交叉项的次序差也为零，因为两个不同交换的对易子对辅助位取偏迹为零。故二阶项由所有交换之和的双对易子给出。此和是标量加 $\boldsymbol\sigma_0\cdot\sum_{i=1}^j \boldsymbol S_i$，对辅助位取迹后双对易子为总旋转 Casimir，秩一上等于二。于是 $\Phi_j=I-h^2I+O_j(h^3)$，如所需。

将 $\Phi_j^L=r^L[I+(\Phi_j/r-I)]^L$ 用二项式展开，保留到 $k=2l$，余项为 $O_{s,l}(h^{2l+1})$，因为 $L=O_s(h^{-2})$。对第 $k$ 个配对的 $\Delta_j^{l+1}$，低于 $h^{2(k+l)}$ 的幂系数全部为零。若存在不为零者，按幂次数减 $2k$ 的最小值分组。代回 (17)，利用 $\binom Lk=h^{-2k}(s^k/k!+O_{k,s}(h^2))$ 和 $r^L\to e^{-s}$，有界性迫使相应的 $\sum_k a_k s^k/k!$ 对一切 $s>0$ 为零，这与至少一个 $a_k$ 非零矛盾。于是
\[
 \lim_{N\to\infty} A_{l,N}(s)
 =\mathbf1_{\{l=0\}}-e^{-s}\sum_{k=0}^{2l} B_{k,l}\,\frac{s^k}{k!}.
\]
按 $s$ 求导，和 [临界水平递推](affine.md) 式 (1) 比较得
$B_{k,l}-B_{k+1,l}=\sum_{m\le l}(-1)^{l-m}\binom lm c_{km}$。二项式反演即 (16)。

**整系数核验。** 逐门对 Pauli 词使用
\[
 O\mapsto O+ih[P,O]+h^2 P O P,\qquad
 P=\mathrm{Swap}_{0i}=(I+\textstyle\sum_a\sigma_0^a\sigma_i^a)/2.
\]
乘完 $j$ 门取辅助偏迹，在计算 $\Phi_j/r-I$ 时减去 $(1+h^2)^{j-1}O$ 再除以 $(1+h^2)^{j-1}$。所用幂可按 (16) 截断。下表为独立形式多项式运算所得整数，未使用实数时间演化或数值拟合。

| $l$ | $B_{0,l},\ldots,B_{2l,l}$ |
| --- | --- |
| 0 | $1$ |
| 1 | $0,\ 1,\ 2$ |
| 2 | $0,\ -1,\ -5,\ -12,\ 12$ |
| 3 | $0,\ 1,\ 10,\ 61,\ 188,\ -430,\ 188$ |
| 4 | $0,\ -1,\ -17,\ -183,\ -1489,\ -5780,\ 26130,\ -26740,\ 7960$ |

由 (16) 逐项还原该文 $m=0,\ldots,4$ 的全部系数。

## 固定边长归一化下的有符号混合

在 (2) 的 $q=1$ 端点附加 [逐门轴向条件化](axial-rectangle.md) 式 (6) 的 $\tau=1$ 核，本文记作 $K^{\rm PNG}_1$。这里只把它当作一个额外可用的核。按 (2) 取边长、振幅归一化时，即使允许 $[0,1]$ 上任意有限有符号测度 $\mu$，也没有
\[
 K_1(s,t)=\int K^{\rm PNG}_q(s,t)\,d\mu(q)\qquad(s,t\ge0).
\]
与正混合结论相比，此处不允许再随 $q$ 或附加参数改变两条边的尺度。

确实，由 (11) 可在有符号积分下取 $t=0$ 前两阶导数，$q=1$ 的单个原子可直接展开。由首项得 $\int d\mu=1$，二阶项扣除 $s$ 后对 $s$ 求两次导数给出
\[
 \int(1-q)e^{-qs}\,d\mu(q)=2 .
\]
Laplace 唯一性给 $(1-q)d\mu=2\delta_0$，故唯一候选为 $2\delta_0-\delta_1$。

直接计算 $q=0$ 的第三阶。条件于 $N_s=n$，记从左到右的 $n+1$ 个空隙为 $l_0,\ldots,l_n$，则 $R_s=l_n+\mathbf1_{\{n=0\}}$，$R_s^*=l_0+\mathbf1_{\{n=0\}}$。生成元给
\[
 \mathcal G R_s=
 \begin{cases}
 -s-s^2/2,&n=0,\\
 (l_{n-1}^2-l_n^2)/2+\mathbf1_{\{n=1\}}(l_0+1),&n\ge1 .
 \end{cases}
\]
有粒子时，只有最右两段的内部事件改变最后一粒的位置，左汇仅在恰有一粒时影响 $R_s$。无粒子时每次内部事件另使空态指示量减一。由 (10)，
\[
 \begin{aligned}
 -\partial_t^3 K^{\rm PNG}_0(s,0)
 &=\mathbb E[(R_s^*-1)\mathcal G R_s]\\
 &=e^{-s}\left[s(-s-s^2/2)
  +\int_0^s (v-1)\big(sv-s^2/2+v+1\big)\,dv\right]\\
 &=e^{-s}(-s-s^2-s^3/6+s^4/12).
 \end{aligned}
\]
第二行中，$n\ge2$ 时互换 $l_n,l_{n-1}$ 保持条件分布且不动 $l_0$，故只留下 $n=0,1$。用 [仿射递推](affine.md) 的相同形式定义边缘系数，即对 $\partial_s\partial_t K$ 的有限阶展开先乘 $e^{s+t}$，读 $s^2t^2/(2!)^2$ 的系数。$q=0$ 由上式及 (2) 得一，$q=1$ 由 Bessel 级数也得一。故其唯一候选线性组合仍为一，和真实的 $c_{22}=11$ 相矛盾。
