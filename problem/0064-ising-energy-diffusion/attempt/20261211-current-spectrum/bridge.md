# 隔着零字母块的两类简单因子

2026-12-12 UTC。纸面证明。固定 $gh\ne0$ 和单位 $ZZ$ 耦合。沿用[简单块](simple.md)的 Sutherland 方程及[端点宽度](interface.md)的消元。这里允许有限多个中间组成因子，所有字母在这些因子上都为零。中间层上的辅助矩阵 $C_i$ 不要求为零。

## 结论

在有限维复行空间 $\mathcal M$ 上取算子 $\widehat A_i,\widehat C_i$，按 $I,Z,X,Y$ 排列。记 $\widehat E_i=\widehat C_i+\widehat H_i$，其中
$$
\widehat A=(\widehat U,\widehat V,\widehat P,\widehat Q),\quad
\widehat H=(0,-g\widehat Q,h\widehat Q,g\widehat V-h\widehat P),\quad
\widehat F=(0,0,\widehat Q,-\widehat P),\quad
\widehat G=(\widehat V,\widehat U,0,0).
$$
要求
$$
\widehat C_i\widehat A_j-\widehat A_i\widehat E_j
=\widehat F_i\widehat G_j+\widehat G_i\widehat F_j .
\tag{1}
$$
$\mathcal A$ 为这些 $\widehat A_i,\widehat C_i$ 生成的含幺代数，所有子模和组成因子均按共同作用理解。区分以下三类简单因子。

* 空白因子是一维的，$U=u\ne0$，$V=P=Q=0$，$C_I=c$。由 (1) 得 $C_Z=C_X=C_Y=0$。
* 可逆因子上四个字母矩阵都可逆。这时可以直接用[简单块稿式 (2)](simple.md#方程与结论)的结论。即使只先知道共同作用简单，$U$ 可逆也保证所有行像生成全空间，[简单商证明](finite-state.md#选取可观测的简单商)给出字母作用不可约。
* 零字母因子上四个字母矩阵都为零。

假设有子模列 $\mathcal M\supset\mathcal N\supset\mathcal W\supset0$，两端 $\mathcal M/\mathcal N,\mathcal W$ 是一个空白因子和一个可逆因子，次序任意。中间 $\mathcal N/\mathcal W$ 的组成因子都是零字母因子，允许没有中间层。若 $e\in\mathcal A$ 是在两端因子上为恒等、在中间各组成因子上为零的幂等元，则
$$
0\longrightarrow \mathcal W e\longrightarrow\mathcal M e
    \longrightarrow(\mathcal M/\mathcal N)e\longrightarrow0
\quad\text{作为 }e\mathcal A e\text{ 模正合且分裂。}
\tag{2}
$$
结论也适用于给定代数在本行空间上的像，先取像再证明即可。若某个幂等元在有限长度模的所有组成因子上作用为零，则它在该模上幂零，因而为零。故 $\mathcal N e=\mathcal W e$，(2) 的正合性来自取 $e$ 像的正合性。关键是分裂。

## 从空白端读入

先令 $\mathcal M/\mathcal N$ 为空白因子，$\mathcal W$ 为可逆因子。下文无帽字母表示在 $\mathcal W$ 上的限制。记 $R=C_I$、$\widehat R=\widehat C_I$。取整数 $d\ge0$，使
$$
\mathcal N\widehat A_w\subset\mathcal W\qquad(|w|\ge d).
$$
因为在 $\mathcal N/\mathcal W$ 的组成列上每次读字母都至少下降一级，可取 $d$ 为该列长度。取空白端生成元的提升 $x$，使
$$
x\widehat U=u x+t,\qquad x\widehat R=cx+r,\qquad t,r\in\mathcal W .
\tag{3}
$$
第一式只需在 $\mathcal M/\mathcal W$ 上提升 $u$ 的特征行，因 $\widehat U$ 在中间层幂零而 $u\ne0$，该特征空间为一维。第二式随即由 $[\widehat U,\widehat R]=0$ 得到。于是
$$
u r+tR=c t+rU .
\tag{4}
$$
不假设 $u$ 与 $U$ 的谱分离。

对任意 $n\ge d+1$ 定义 $\mathcal W$ 值的系数张量
$$
a_n(i_1\ldots i_n)=
\begin{cases}
x\widehat A_{i_1}\cdots\widehat A_{i_n},&i_1\ne I,\\
0,&i_1=I.
\end{cases}
$$
它们满足 $a_{n+1}=a_n A$。沿用[边界方程 (5)](finite-state.md#边界方程)的记号，令左外延相位为 $u$，谱参数为 $\mu=c/u$。对 $n\ge2$ 定义
$$
\mathscr D_n(a)=
\mathsf P_1D_n a_n+u Z\otimes F_1a_{n-1}
+u^{-1} B^-a_{n+1}+a_{n-1}C-\mu a_n .
$$
这里 $D_n$ 为长度 $n$ 的开链 $i[H_n,\cdot]/2$，$\mathsf P_1$ 保留第一位非 $I$，$F_1$ 在第一位作用 $\tfrac i2[Z,\cdot]$，$B^-$ 读取首位 $Z$、去掉该位、再作 $F_1$。$C$ 和 $A$ 表示沿末位追加相应的四元组。

与齐次边界方程相比，多出一个必须保留的源。定义
$$
\begin{aligned}
J_2(i,j)&=u^{-1}(r A_i-t E_i)A_j-\mathbf1_{i=Z}\,t F_j
\qquad (i\ne I),\\
J_2(I,j)&=0,\qquad J_{n+1}=J_n A\quad(n\ge2).
\end{aligned}
$$
则
$$
\mathscr D_n(a)=J_n\qquad(n\ge d+2).
\tag{5}
$$
为验证，先不删去首位 $I$ 的输入。对 $x\widehat A_{i_1}\cdots\widehat A_{i_n}$ 用 (1) 沿键相消，开链作用加上末位 $\widehat C$ 后仅余首位 $\widehat E$ 插入。现在只取 $i=i_1\ne I$、$j=i_2$ 的输出。删去首位 $I$ 的输入要扣掉 $\mathbf1_{i=Z}x\widehat U\widehat F_j$，右边仍接原余字。左外延又加回 $\mathbf1_{i=Z}u x\widehat F_j$，合为 $-\mathbf1_{i=Z}t F_j$。左收缩及参数项与首位插入合成
$$
x\widehat E_i+u^{-1}x\widehat V\widehat F_i-\mu x\widehat A_i
=u^{-1}(r A_i-t E_i).
$$
这里等号使用 (1) 的 $I$ 行及 (3)。这些差额已在 $\mathcal W$，接上余字即得 (5)。在 $n\ge d+2$ 时，首位非 $I$ 的 $n-1$ 位行也已在 $\mathcal W$，故上述末位 $\widehat C$ 插入确实只用限制后的 $C$。

## 带源降宽

存在一个 $\mathcal W$ 值的一字张量 $b=(0,b_Z,b_X,b_Y)$，使
$$
a_n=b A^{n-1}\quad(n\text{ 充分大}),\qquad
\mathscr D_2(b)=J_2 .
\tag{6}
$$
幂表示反复追加。允许 $b=0$。下面说明[端点宽度证明](interface.md)每次读行时源的影响。

从某个长度 $l\ge2$ 的张量向后追加。只要 $n\ge l+1$，就有 $\mathscr D_{n+1}(a)=\mathscr D_n(a) A$，因为末端新键、新场与 $C$ 由 (1) 合并。左端两项也与末位追加相容。追加 $A$ 是单射，故只要长方程成立，即可退到 $\mathscr D_{l+1}(a)=J_{l+1}$。若起点长一，同样可退到 $n=2$。

写 $a_l=f+yA$，$f$ 的末位 $I$ 坐标为零，两部分首位均非 $I$。此分解由 $U$ 可逆唯一给出。为明确下面的两个商，置
$$
z=U^{-1}V,\quad w=VU^{-1},\quad K=Q^{-1}P,\quad M=U^{-1}R .
$$
最末位模去 $\mathbf A(a)=(aU,aV,aP,aQ)$ 的像。以末位 $I$ 坐标为零的代表元 $(0,s,X',Y')$ 定义 $\tau=(X'-Y'K,s)$。其核为 $\mathbf F(a)=(0,0,aQ,-aP)$ 的像类，参数唯一。写
$$
\mathcal U(t',s)=(s,-s z,-t'z,-t'Kz),\qquad
\mathcal O(a)=g(-aV,aP),\quad
\mathcal T(a)=-\mathcal U(aV,-aP).
$$
[末位公式 (2)–(4)](interface.md#末位发出的项)逐字适用。特别是 $\mathcal T(a)$ 的 $I$ 坐标为 $aP$，所以是单射。

* **宽 $l+1$。** $J_{l+1}=J_l A$ 完全落入末位追加空间。因此在末位商中得到原来的最高宽度方程
    $$
    f_X=\mathbf F(a_X),\qquad f_Y=\mathbf F(a_Y),\qquad
    u(X\otimes a_Y-Y\otimes a_X)+\mathcal U(\tau\bar f_Z)=0 .
    $$
    $f_X,f_Y,f_Z$ 按首位取值，内部指标未写出。最高宽度的两项同在末位 $\mathbf F$ 的像内，故在原空间也抵消。
* **宽 $l$。** 去掉末位追加，所余方程准确地是
    $$
    \mathsf P_1D_l f-\mu f+d(f)+u^{-1}(B^- f)A+\mathscr D_l(y)=J_l,
    \qquad d_i(f)=f_i M+F_i(f)w .
    \tag{7}
    $$
    $d(f)$ 作用在 $f$ 的末位。若 $l\ge3$，$J_l=J_{l-1}A$ 在末位商为零。若 $l=2$，$J_2$ 在该商只剩首位 $Z$ 的 $-\mathbf F(t)$，它的 $\tau$ 也为零。首位 $X,Y$ 两行取 $\tau$ 得 $\mathcal O(a_X)=0$ 及 $\mathcal O(a_Y)+g\tau\bar f_Z=0$。因此 $a_X=0$，$uX\otimes a_Y=\mathcal T(a_Y)$。比较第一个内部指标并反复剥去 $X$，最后用 $\mathcal T$ 的 $I$ 坐标得 $a_Y=0$。于是 $f=Z\otimes\mathbf F(a)$。
* **最后的 $a$。** 若 $l\ge3$，以 $d_X,d_Y$ 表示 $y$ 的活动首位行的末位 $\tau$ 坐标。(7) 在活动首位的末位商给 $\mathcal U(d_X)=0,\ \mathcal U(d_Y)=-ga$。在首位 $Z$ 取 $\tau$ 给 $g(-aV,aP)+u(X\otimes d_Y-Y\otimes d_X)=0$。故 $uX\otimes a=\mathcal T(a)$，仍得 $a=0$。若 $l=2$，$y$ 是一个字母。令 $\tau\bar y=(t',s)$，只取 (7) 中首位 $X,Y$ 行的末位商，得到
    $$
    -t'z=0,\qquad -t'Kz+ga=0 .
    $$
    此时右端 $J_2$ 的非追加部分不在这两行内。$\mathscr D_2(y)$ 中的左收缩 $u^{-1}(B^-(yA))A$ 在末位商消失，左外延以 $Z$ 开始。故 $a=0$。

由此 $f=0$，从长 $l$ 降到 $l-1$。重复并利用追加的单射性，得到 (6)。关键是从未将含 $\mathbf F(t)$ 的宽二、首位 $Z$ 行当作齐次行。

## 恢复两块之间的一字扩张

取行空间 $\mathbb C\oplus\mathcal W$，令
$$
\tau_I=t,\qquad \tau_i=b_i\ (i\ne I),\qquad
\widetilde A_i=
\begin{pmatrix}
u\mathbf1_{i=I}&\tau_i\\
0&A_i
\end{pmatrix}.
$$
此处 $\tau_i$ 只指右上块。定义 $\widetilde E_i$ 的对角块为 $c\mathbf1_{i=I},E_i$，右上块为
$$
e_i'=u^{-1}\big(c\tau_i+r A_i-t E_i-b_Z F_i\big).
\tag{8}
$$
再令 $\widetilde C_i=\widetilde E_i-\widetilde H_i$。式 (4) 给 $e_I'=r$，所以 $\widetilde R=\widetilde C_I$ 正好有右上块 $r$。式 (8) 等价于新方程 (1) 的 $I$ 行右上块。对 $i\ne I$，新方程左侧减右侧的右上块为
$$
\begin{aligned}
&(\mu b_i-H_i(b)-u^{-1}b_ZF_i)A_j-b_i E_j\\
&\quad-F_i(b)G_j-G_i(b)F_j-u\mathbf1_{i=Z}F_j(b)
   +u^{-1}(r A_i-tE_i)A_j-\mathbf1_{i=Z}t F_j .
\end{aligned}
$$
其中 $H_i(b),F_i(b),G_i(b)$ 对 $b$ 作物理字母操作。最后的 $-t F_j$ 项来自 $\widetilde G_Z=\widetilde U$ 的右上块。以上恰为 $J_2(i,j)-\mathscr D_2(b)(i,j)$，由 (6) 为零。上下对角本来就满足 (1)，所构造的扩张完全满足方程。

## 即使共振也分裂

本节暂省略波浪号，所有矩阵均指刚构造的两块扩张。$U$ 可逆。记
$$
z=U^{-1}V,\qquad w=VU^{-1},\qquad M=U^{-1}R .
$$
由 (1) 的 $I$ 行列，
$$
C_i=A_i M+F_i w,\qquad E_i=M A_i-zF_i,\qquad [M,U]=0 .
$$
由 $Z$ 行及两个活动指标，得
$$
\begin{gathered}
z^2P=P,\qquad z^2 Q=Q,\\
QwP+PzQ=0,\quad QwQ-PzP=0,\\
PwP-QzQ=0,\quad PwQ+QzP=0 .
\end{gathered}
$$
令 $\mathcal K=\{a:aP=aQ=0\}$。对 $a\in\mathcal K$ 有
$$
aMP=azQ,\qquad aMQ=g aV-azP .
$$
以后两条活动等式左乘 $aM$，再用前两条消去 $az$ 项，得到 $g aVzQ=g aVzP=0$。因 $V=Uz$，有 $\mathcal K U\subset\mathcal K$。

取 $a=(1,0)(1-z^2)$。$z$ 的首列为零，下方可逆因子上的 $z$ 是对合。因此 $z^3=z$，$a$ 首坐标是一，$az=0$，且 $a\in\mathcal K$。由于下方的 $P$ 可逆，$\mathcal K$ 至多一维，故 $aU=u a$。于是 $aV=aUz=0$，再由 $aMP=aMQ=0$ 可知 $aM\in\mathcal K$，即 $aM=(c/u)a$。所以 $aR=c a$，又 $aC_i=0$ 对 $i\ne I$ 成立。这给出一个共同不变的空白行，即使 $u$ 同时是内部 $U$ 的特征值。

## 返回原模与取角

恢复原记号。把刚才的行写成 $a=(1,y_*)$，取 $x'=x+y_*\in\mathcal M$。式 (3)、(6)、(8) 及一字扩张的分裂给出
$$
x'\widehat U=u x',\qquad x'\widehat R=cx',\qquad
x'\widehat A_i\widehat A_w=0\quad(i\ne I,\ |w|\text{ 充分大}).
\tag{9}
$$
最后一式用到 $x\widehat A_i\widehat A_w=b_i A_w$ 及 $b_i+y_* A_i=0$。

令 $\mathcal Z_0$ 为在追加任意充分长字后都变零的行组成的空间。它对每个 $\widehat A_i$ 不变，也对 $\widehat C_i$ 不变。确实，对 $z\in\mathcal Z_0$ 计算 $z\widehat C_i\widehat A_{s_1}\cdots\widehat A_{s_m}$，利用 (1) 将插入沿字移动到末位。每个误差项是 $m+1$ 个字母矩阵的线性组合，主项是 $m$ 个字母后接一个 $\widehat C_{s_m}$，充分长时全部为零。由有限维数，$\mathcal Z_0$ 上有统一的消失长度。其所有组成因子都是零字母因子。因为在简单因子 $\mathcal S$ 上，$\sum_i\mathcal S\widehat A_i$ 由 (1) 对全部生成元不变，若非零则等于 $\mathcal S$，与长字消失矛盾。故 $\mathcal Z_0e=0$。

由 (9)，$x'\widehat A_i\in\mathcal Z_0$ 对 $i\ne I$ 成立。再用 (1) 的 $I$ 行，
$$
u x'\widehat E_i=c x'\widehat A_i-x'\widehat V\widehat F_i ,
$$
可见 $x'\widehat C_i\in\mathcal Z_0$ 对 $i\ne I$ 同样成立。$\mathcal Z_0$ 在 $\mathcal M/\mathcal N$ 上的像为零，故 $x'$ 在 $\mathcal M/\mathcal Z_0$ 中张成一份映到 $\mathcal M/\mathcal N$ 的空白子模。作用 $e$ 后，$\mathcal M e$ 与 $(\mathcal M/\mathcal Z_0)e$ 自然同构，这个空白子模给出 (2) 的截面。

若两端次序相反，对对偶行模取
$$
\widehat A_i^\vee=\widehat A_i^{\mathsf T},\qquad
\widehat C_i^\vee=-\widehat E_i^{\mathsf T},\qquad
\widehat E_i^\vee=-\widehat C_i^{\mathsf T}.
$$
交换两个指标后转置表明 (1) 保持。中间组成因子仍为零字母因子，首尾次序交换。所生成代数恰为转置代数，因为 $\widehat E_i-\widehat C_i$ 由字母线性给出。$e^{\mathsf T}$ 仍满足假设，取角后的对偶正合列就是 (2) 的对偶。由已证方向得到分裂，再取有限维对偶即得原方向。
