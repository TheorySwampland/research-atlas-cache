# 高权重谱窗中的字母比例

2026-12-12 UTC，atlas-64。暂停时未完的候选稿。式 (1)、(2) 尚未完成证明，不作已核验结论。当前推导止于式 (13) 的节点平均。取题定 $g=7/5,\ h=1809/2000$ 和单位 $ZZ$ 键。证明只要求 $g h\ne0$ 及 $h\notin\{-2,-1,0,1,2\}$，后一个条件仅用于 $X$ 的二阶检测。沿用[局域检测](vacancy.md#局域检测)的系数空间和 $D=i[H,\cdot]/2$。下面控制任意谱窗向量在一整类字上的平方质量。

## 候选命题

对非空 Pauli 字 $w$，写 $W(w)$ 为非 $I$ 点数，$m(w)$ 为首末占据点间含两端的跨度，$N_\alpha(w)$ 为跨度内字母 $\alpha$ 的个数。记
$$
r_X=N_X/W,\qquad r_Z=N_Z/W,\qquad r_I=N_I/m,\qquad
d_X=d_Z=2,\quad d_I=3 .
$$
$P_\alpha(R,\theta)$ 投到 $W\ge R$ 且 $r_\alpha\le\theta$ 的坐标，$R\ge1$，$0\le\theta\le1$。对任意实动量 $k$，令 $H_*$ 为 $L_k/2$、压去题定能量后延拓为零的 $K_k/2$，或绝对位置迹空间的 $L/2$。这里 $L=[H,\cdot]$，$K_k$ 见[谱归约](source.md#可复用结论)。真空不在 $P_\alpha$ 的像内。设
$$
\Pi_{\omega,\epsilon}(H_*)=
\mathbf1_{[\omega-\epsilon,\omega+\epsilon]}(H_*),\qquad
\omega\in\mathbb R,\quad\epsilon\ge0 .
$$

**上界。** 对 $\alpha=X,Z,I$，令 $d=d_\alpha$。有统一估计
$$
\boxed{\displaystyle
\|P_\alpha(R,\theta)\Pi_{\omega,\epsilon}(H_*)\|^2
\le C(1+\epsilon)
\big(\theta^{1/(2d)}+R^{-1/(5d+1)}\big).}
\tag{1}
$$
常数不依赖 $k,\omega,\epsilon,R,\theta$。更一般地，若单位向量 $v$ 满足 $\|(H_*-\omega)v\|\le\epsilon$，则 (1) 的右端也控制 $\|P_\alpha(R,\theta)v\|^2$。只需限制中心化残差，中心频率可以随向量变化。

**比例幂次的下界。** 对每个上述 $H_*$，每个 $R\ge1$、$0<\theta\le1$、$\epsilon>0$，
$$
\boxed{\displaystyle
\sup_\omega\|P_\alpha(R,\theta)\Pi_{\omega,\epsilon}(H_*)\|^2
\ \ge\ c\min\{1,\epsilon\theta^{1/(2d)}\}.}
\tag{2}
$$
对固定正窗宽、中心频率可变的情形，先令 $R\to\infty$，则 (1) 中 $\theta$ 的幂次无法提高。下界不指定中心频率，不说明零频附近也能取到同样的量级。$R$ 的幂次不主张最优。

因此沿 $R\to\infty,\ \theta\downarrow0$，在任意有界窗宽下，$X$ 和 $Z$ 占全部非空字母的比例以及 $I$ 占跨度的比例，均不能在零处留下非消失的平方质量。三个事件可同时排除，直接对 (1) 求和即可。$Y$ 的适用版本见[局域五点窗口估计](activity.md#结论)和[低 $Y$ 比例时的局域极限](palm.md#计数极限)。对于稀疏的远隔能量段，不能把这里的 $X,Z$ 结论直接套给 $Y$。

## 有限环上的局域检测

先在充分大的周期环上证明上界，取无迹 Pauli 系数 Hilbert 空间，故 $W\ge1$。用 $U(t)=e^{tD}$，$\partial B=BD-DB$。写 $P_{i,\alpha}$ 为第 $i$ 位是 $\alpha$ 的投影。定义
$$
F_i=P_{i,\alpha}\quad(\alpha=X,Z),\qquad
F_i=P_{i,I}\left(1-\prod_{|j-i|\le10}P_{j,I}\right)
\quad(\alpha=I),\qquad F=\sum_i F_i .
$$
距离取环距离。空位只在十格内有占据点时才计入 $F$。故 $0\le F\le C W$，且 $F_i$ 与其伴随都把局域真空送到零。

下面证明对所有系数向量 $v$ 有
$$
\boxed{\displaystyle
\sum_{i}\sum_{l=0}^d\|(\partial^l F_i)v\|^2\ge c\,\langle v,W v\rangle .}
\tag{3}
$$
固定连续七格 $J$，在两边各延伸 $10+d$ 格后的开盒内计算。只需证明对 $i\in J,\ 0\le l\le d$，所有 $\partial^l F_i$ 的共同核只能在 $J$ 中央为 $I$。有限维正矩阵比较即控制中央非空投影，平移求和得到 (3)。因为支撑扩展每次不超过一格，开盒计算在大环中原样成立。

令 $\psi$ 在这个共同核中，以下 $D$ 暂取开盒生成元。按阶展开对易子，有 $F_iD^l\psi=0$ 对 $i\in J,\ l\le d$ 成立。对 $X,Z$，以 $Q$ 投到 $J$ 中没有目标字母的子空间，则 $D^l\psi=(Q D Q)^l\psi$ 至 $l=d$。系数空间的单点、双点操作为
$$
gF_X+hF_Z,\qquad F_Z\otimes G_Z+G_Z\otimes F_Z,
\qquad F_P(a)=\tfrac i2[P,a],\quad G_P(a)=\tfrac12\{P,a\}.
$$
此处带 Pauli 下标的 $F_P$ 表示单点对易操作，与位置下标的检测投影 $F_i$ 区分。$G_Z$ 只交换 $I,Z$，在 $X,Y$ 上为零。

### 两种非空字母

* $X$。在 $J$ 内部第 $i$ 点读取 $D\psi$ 的 $X$ 行，得到
    $$
    (h+G_{Z,i-1}+G_{Z,i+1})\langle Y|_i\psi=0 .
    $$
    括号内算子可逆，故所有内部位置的 $Y$ 行为零。对 $D\psi$ 作同样的读取，中央的 $Y$ 行也为零。该行从 $\psi$ 只能由横场把 $Z$ 改成 $Y$ 产生，因为中央和邻位都没有 $X,Y$。故中央的 $Z$ 行也为零。
* $Z$。$Q D Q$ 在五个内部位置只作同步的 $h F_Z$ 旋转，因 $J$ 内的键操作都会被投掉。对中央及其两个近邻分别读取 $D e^{tQDQ}\psi$ 在该点的 $Z$ 行，去掉输出在其余位置上的旋转与外部演化，得到
    $$
    \big[-g\langle y(t)|_i+(F_{Z,i-1}+F_{Z,i+1})\langle I|_i\big]\psi=O(t^2),
    $$
    其中 $y(t)=e^{-thF_Z}Y$。$F_Z$ 与邻位旋转对易。取一次项，$gh\ne0$ 强迫三个位置的 $X$ 行均为零。再对中央的常数项投影到两近邻都无 $X$ 的部分。邻位 $F_Z$ 只能将残余的 $Y$ 改成 $X$，故其项消失，中央 $Y$ 行为零。

以上由[固定长度检测](vacancy.md#三种固定长度检测)的同一旋转方式得到，这里只需用到二阶。

### 空位的三阶检测

零阶约束把 $\psi$ 分为两部分。其一是 $J$ 全部占据，其二是 $J$ 连同两侧十格都为空。若 $J$ 中有一个空位，则七格内不可能再有占据点，故只有这两类。至多三步不能从第二部分进入 $J$，也不能使第一部分在 $J$ 全空。对 $F_iD^l\psi=0$ 投影到 $J$ 非空部分，可知第一部分 $\psi_*$ 满足
$$
P_{i,I}D^l\psi_*=0\qquad (i\in J,\quad 0\le l\le3).
$$
只须证明 $\psi_*=0$。

现在令 $Q$ 投到 $J$ 全部占据的子空间。完全位于 $J$ 的键又被投掉，内部五格只作同步的 $g F_X+h F_Z$ 旋转。对这五格中任一连续三位，固定其余指标，三位张量按中央字母 $b$ 写成两邻位之间的矩阵 $M_b$。令 $M(n)=\sum_b n_bM_b$，$K_n u=n\times u$，$x,y,z$ 为 $X,Y,Z$ 的三个实基向量。向中央空位的输出只来自邻键的 $G_Z$ 在中央读到 $Z$，并在一侧作用 $F_Z$。去掉其余位置的演化，把邻位旋转还原，利用 $F_n^{\mathsf T}=-F_n$，便得
$$
[K_{n(t)},M(n(t))]=O(t^3),\qquad n(t)=e^{-t(gF_X+hF_Z)}z .
\tag{4}
$$
这里使用了 $D^l\psi_*=(Q D Q)^l\psi_*$ 至三阶，故向空位的 $D e^{tQDQ}$ 输出前三个系数为零。

把 $n(t)$ 除以其 $z$ 坐标，在 $s=-gt$ 下模 $s^3$ 得 $n=z+s y+\beta s^2x$，$\beta=h/(2g)\ne0$。在 $\mathbb C[s]/(s^3)$ 上，$K_n$ 的对易矩阵均由 $1,K_n,nn^{\mathsf T}$ 张成。事实上，$x+z$ 及其经 $K_n,K_n^2$ 的像在常数项构成基，故仍为该环上的基。对易矩阵由在 $x+z$ 上的值决定，再用 $K_n^2=nn^{\mathsf T}-(n^{\mathsf T}n)1$ 即可。

为核对重叠约束，在四位上按首尾反转取本征值 $\sigma=\pm1$，因为反转只把三位条件转置并交换两个窗口。对前三位，令矩阵中的每一项都是按第四位排列的列向量。将 $M(n)$ 在上述三项上展开到二次，写 $\gamma=1/\beta$，得到
$$
M_z=\begin{pmatrix}a&-b&0\\ b&a&0\\0&0&a+c\end{pmatrix},
\qquad
M_y=\begin{pmatrix}d&-e&b\\ e&d&c\\-b&c&d+f\end{pmatrix},
\qquad
M_x=\begin{pmatrix}
p&-q&\gamma e+c\\
q&p+\gamma c&-b+\gamma f\\
-\gamma e+c&b+\gamma f&p+r
\end{pmatrix}.
\tag{5}
$$
这里 $a,b,c,d,e,f,p,q,r$ 为九个列向量。记 $T_{ij}$ 为固定第二、三字母 $i,j$ 时的首末矩阵，故 $T_{ij}=\sigma T_{ji}^{\mathsf T}$，$T_{ij}$ 的三行由 $M_i$ 第 $j$ 列的三个向量转置给出。

* 比较 $zz$ 与自身、$zy$ 与 $yz$，得 $a+c=u z$，$u=\sigma u$，以及
    $$
    b=\sigma(-b_x,a_x,0)^{\mathsf T},\qquad
    c=\sigma(-b_y,a_y,0)^{\mathsf T},\qquad d+f=u y .
    $$
    由 $yy$ 得 $e_z=\sigma a_x$、$d_z=a_y$。
* 由 $zx$ 与 $xz$ 得
    $$
    \gamma e+c=\sigma(a_x,b_x,0)^{\mathsf T},\qquad
    -b+\gamma f=\sigma(a_y,b_y,0)^{\mathsf T},\qquad p+r=u x .
    $$
    故 $e_z=f_z=0$，从而 $a_x=a_y=0$。于是 $a=u z$，$c=0$，$b=b_x x$，$\gamma f=b$。
* 比较 $yx$ 与 $xy$，得 $b+\gamma f=\sigma(d_z,e_z,-b_z)^{\mathsf T}=0$。所以 $b=e=f=0$、$d=u y$，再读其余两行得 $q=0$、$p=u x$、$r=0$。

故四位张量只是 $u\,\delta_{ac}\delta_{bd}$。在五位上重叠两次即要求 $\delta_{ac}\delta_{bd}v_e=w_a\delta_{bd}\delta_{ce}$。对每个 $e$ 取 $a=c\ne e$、$b=d$，得 $v_e=0$。这证明 (3) 的空位情形。

## 分离时间的下界

令 $F(t)=U(t)^*F U(t)$，$W(t)=U(t)^*W U(t)$。对充分小的固定 $T_0>0$，若 $0\le t_0<\cdots<t_d\le T_0$ 且相邻间距至少 $h_0>0$，则
$$
\sum_{j=0}^d F(t_j)\ \ge\ c h_0^{2d} W .
\tag{6}
$$

先记一条局域估计。若 $x_i$ 只在宽度 $b$ 的平移窗口上作用，范数不超过 $a$，且在局域真空上为零，则
$$
\sum_i\|x_i v\|^2\le b a^2\langle v,Wv\rangle.
\tag{7}
$$
因为每个字只有至多 $bW$ 个非空窗口。若伴随也消去局域真空，则 $X=\sum_i x_i$ 满足 $\|W^{-1/2}XW^{-1/2}\|\le ba$。后一式只需在每项左右都插入窗口非空投影，再用 Cauchy–Schwarz。特别地，$\partial W$ 有这种形式，故 $W(t)\le e^{C|t|}W$。

令 $f(t)=(U(t)^*F_i U(t)v)_i$，取 Hilbert 直和范数。对 $l\le d+1$，$f^{(l)}(t)$ 对应 $\partial^l F_i$，它们的支撑和范数有固定上界，均消去局域真空。故 (7) 给出
$\sup_{0\le t\le T_0}\|f^{(l)}(t)\|\le C\|W^{1/2}v\|$，而 (3) 给出 $\sum_{l=0}^d\|f^{(l)}(0)\|^2\ge c\|W^{1/2}v\|^2$。

取前 $l+1$ 个时间节点的 $l$ 阶差商。其与 $f^{(l)}(0)/l!$ 的差至多为 $C T_0\|W^{1/2}v\|$，因为反复用微积分基本定理，差商是 $f^{(l)}$ 在节点凸组合上的单纯形积分，体积为 $1/l!$。另一方面，差商按节点值展开，分母为 $\prod_{j\ne i}(t_i-t_j)$，模长至少 $h_0^l$。固定足够小的 $T_0$，吸收差商误差，得到
$\sum_j\|f(t_j)\|^2\ge c h_0^{2d}\|W^{1/2}v\|^2$。每个 $F_i$ 是投影，所以这恰为 (6)。

## 除以权重后的对易估计

以下给出保留有限 $R$ 的证明。只在本节及下一节用 $X,Y$ 表示算子。若 $X,Y$ 分别为任一 $F(t),W(t)$，$|t|\le T_0$，两个时间可以不同，则缩小 $T_0$ 后有
$$
\begin{aligned}
\|XW^{-1}\|+\|W^{-1}X\|&\le C,\qquad
\|[X,Y]W^{-1}\|\le C,\\
\|(W^{-1/2}XW^{-1/2}-XW^{-1})W\|&\le C.
\end{aligned}
\tag{8}
$$

给出细节以说明环长不会进入常数。对满足 (7) 且伴随也消去真空的局域和 $X$，按输入输出权重 $n,m\ge1$ 分块。只有 $|m-n|\le b$ 的块可能非零。以 $W^{-1/2} X W^{-1/2}$ 为基准，第一行的前两个算子在每块多出 $\sqrt{m/n}$ 或 $\sqrt{n/m}$，均至多 $\sqrt{1+b}$。第二行算子多出 $n-\sqrt{mn}$，绝对值至多 $b$。同一条块对角线的范数为相应块范数的上确界，故求和只损失 $2b+1$。两个局域和取对易子时只保留窗口相交的项。若两宽度为 $b,b'$，则每个位置涉及 $O(b+b')$ 项，支撑宽度 $O(b+b')$，仍左右消去真空。因此 (8) 各常数只含宽度的固定次幂以及输入范数的相应乘积。

对任一固定局域 $x_i$，$\partial^a x_i$ 至多向外扩 $a$ 格，范数不超过 $C^{a+1}a!$。每次展开只取与已有支撑相交的局域项，步骤 $l$ 的项数至多 $C(l+1)$，各项范数一致有界。消去真空的性质保留。于是 $U(t)^*x_i U(t)$ 的局域 Taylor 级数代入前述估计，连同各个宽度的多项式损失和双重对易求和，在充分小的 $|t|$ 内绝对收敛。环长小于某阶的支撑上界时，实际窗口只会更小。这就证明 (8)。

定义
$$
B_t=U(t)^*FW^{-1}U(t)=F(t)W(t)^{-1},\quad
G_t=W(t)W^{-1},\quad X_t=W^{-1/2}F(t)W^{-1/2}.
$$
$B_t$ 是一致有界的正算子。$G_t$ 及其逆一致有界，逆的界由 $\|W W(t)^{-1}\|=\|W(-t)W^{-1}\|$ 得到。由 (8)，
$$
\|[B_t,W(s)]\|+\|[B_t,B_s]W\|
+\|(X_t-G_tB_t)W\|\le C .
\tag{9}
$$
事实上，对 $Y=W(s),F(s)$ 均有
$$
[B_t,Y]=([F(t),Y]-B_t[W(t),Y])W(t)^{-1}.
$$
再对 $B_s=F(s)W(s)^{-1}$ 用同一公式即可控制第二项。最后一项先用 (8) 把 $X_t$ 换成 $B_tG_t$，再用 $[B_t,G_t]W=[B_t,W(t)]-G_t[B_t,W]$。

## 同时取小值的有限尺度估计

在环上令 $P$ 要求 $W\ge R,\ F\le\theta W$。先取 $0<\theta\le1$。取固定实光滑紧支函数 $0\le f\le1$，在 $[0,1]$ 上为一，在 $[2,\infty)$ 上为零，记 $f_\theta(x)=f(x/\theta)$。令
$$
T_t=\frac{W(t)}{R+W(t)},\qquad A_t=f_\theta(B_t)T_t .
$$
这两个因子对易，$A_t$ 为正收缩，且
$$
U(t)^*P U(t)\le2 A_t,\qquad
\|W^{-1} A_t\|\le C/R .
\tag{10}
$$
后式用 $\|W^{-1} W(t)\|\le C$。以下交换误差均为算子范数估计。

### 光滑截断的代价

对所有短时间 $s,t$，
$$
\|[B_s,A_t]\|\le\frac{C}{\theta R},\qquad
\|[W(s),A_t]\|\le\frac C\theta,\qquad
\|[A_s,A_t]\|\le\frac{C}{\theta^2 R}.
\tag{11}
$$

用 $T_t=1-R(R+W(t))^{-1}$ 取对易子。由 (9)，$[B_s,T_t]$ 的范数是 $O(1/R)$。由 (8)，$[W(s),T_t]$ 的范数是 $O(1)$，因为
$\|W(R+W(t))^{-1}\|\le C$。对 $Z=B_s,W(s)$，Fourier 展开与酉指数的 Duhamel 公式给出
$$
\|[Z,f_\theta(B_t)]T_t\|
\le C\theta^{-1}\|[Z,B_t]T_t\| .
$$
其中 $T_t$ 可移过任一个 $B_t$ 的指数，常数只需 $\int |\xi\widehat f(\xi)|\,d\xi$。由 (9) 及 $\|W^{-1}T_t\|\le C/R$ 得 (11) 的前两式。再用这两式，在 $A_s$ 的两个因子上分别作光滑函数及预解式的对易估计，得到最后一式。

### 不同时间的乘积

取 $d+1$ 个节点，间距至少
$$
h_0=C_0\theta^{1/(2d)}
$$
且落在 $[0,T_0]$。$C_0$ 取足够大的固定常数。令 $Q$ 为相应 $A_t$ 以任意次序组成的乘积，则
$$
\|Q\|\le C/(\theta^2 R).
\tag{12}
$$

为证此式，取单位向量 $v$，令 $u=Qv$。由最左一个因子及 (10)，$\|W^{-1}u\|\le C/R$。对每个节点 $s$，选 $\psi_\theta(x)=\theta\psi(x/\theta)$，$\psi$ 光滑紧支且在 $[0,2]$ 上为恒等。因为 $(B_s-\psi_\theta(B_s))A_s=0$，将括号内的算子移至乘积中的 $A_s$ 处即得
$$
\|B_s u\|\le C\theta\|u\|+C/(\theta R).
$$
这里每次交换的误差由 (11) 第一个估计控制。$\psi_\theta$ 的 Fourier 导数代价有统一上界。因此由 (9)，$\|X_su\|\le C\theta\|u\|+C/(\theta R)$。将 (6) 两侧用 $W^{-1/2}$ 夹住，得到
$$
c h_0^{2d}\|u\|\le \left\|\sum_s X_su\right\|
\le C\theta\|u\|+C/(\theta R).
$$
取足够大的 $C_0$ 即得 (12)。

### 多个节点的平均

取上述间距的等距节点 $t_1,\ldots,t_N\in[0,T]$，$0<T\le T_0$，记 $S=\sum_i A_{t_i}$。则
$$
\frac{\|S\|}{N}\le C\left(\frac1N+
(\theta^2 R)^{-1/(d+1)}\right).
\tag{13}
$$

令 $b=d+1$。展开 $S^b$，指标全异的项由 (12) 控制。指标有重合的项按 $b$ 个位置中哪些对相等作有限包含排除，得到常数个只指定若干等式、而无不等式的和。每个和由 $a\le d$ 个可独立选择的指标参数化，重复次数为 $p_1,\ldots,p_a$。按 (11) 交换相邻因子，把相同指标归到一起。总误差至多 $C N^b/(\theta^2 R)$。归并后的和是
$$
\prod_{j=1}^a\left(\sum_{i=1}^N A_{t_i}^{p_j}\right).
$$
各括号内的算子介于 $0$ 与 $S$ 之间，故乘积范数至多 $\|S\|^a$，无须这些括号对易。由 $S\ge0$ 得
$$
\|S\|^b\le C(1+\|S\|^d)+ C N^b/(\theta^2 R),
$$
即 (13)。
