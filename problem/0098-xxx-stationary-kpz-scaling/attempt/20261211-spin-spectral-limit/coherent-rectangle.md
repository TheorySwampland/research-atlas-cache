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
