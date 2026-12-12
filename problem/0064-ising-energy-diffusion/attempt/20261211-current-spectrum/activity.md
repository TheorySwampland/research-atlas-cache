# 真实谱窗中的 Y 数和局域二次型

2026-12-12 UTC，atlas-64。纸面定理。以下估计对每个实动量、频率和任意输入成立。它们不使用 [固定 Y 数的奇下界](y-gap.md) 的极小值，而使用该稿中的局域交换子。令 $D_k=iL_k/2$，$\Pi=\mathbf1_{[\omega-\epsilon,\omega+\epsilon]}(-iD_k)$，$\epsilon\ge0$。$N_Y$ 是 $Y$ 数，$W$ 是全部非空字母数。对整数 $d\ge5$，令
$$
C_d(w)=\#\{x:\ [x,x+d-1]\text{ 中至少五位非空}\}.
$$
区间在整条直线上取，锚定字外补 $I$。该计数与整体平移无关。

## 结论

存在常数 $C,c>0$，使 $d\ge5$、$m\ge0$ 整数、$s>0$ 时
$$
\boxed{\displaystyle
\begin{aligned}
\|\mathbf1_{\{N_Y\le m,\ C_d\ge s\}}\Pi\|^2
&\le C d^c(1+\epsilon)\sqrt{(1+m)/s},\\
\|\mathbf1_{\{N_Y\le m\}}\Pi\|^2
&\le C(1+\epsilon)\frac{m+1}{1+|\omega|} .
\end{aligned}}
\tag{1}
$$
还有同时适用于不同权重的版本。对 $0<\theta,\rho\le1$ 和 $R\ge1$，
$$
\boxed{\displaystyle
\|\mathbf1_{\{W\ge R,\ C_d\ge\rho W,\ N_Y\le\theta W\}}\Pi\|^2
\le C d^c(1+\epsilon)\sqrt{\frac{\theta+R^{-1}}{\rho}} .}
\tag{2}
$$
相同结论适用于绝对位置、压去能量后延拓为零的 $K_k/2$ 以及充分大环上的对应投影。环上 $C_d$ 按周期区间计数，所有位置均计一次。这些结论给任意归一化叠加的比例上界。若 $Y$ 的比例消失而权重趋于无穷，则在任一固定尺度上，五个及以上占据点相聚的窗口数相对权重也必须消失。稀疏的多段能量仍容许这种行为。

## 局域算子与层间界

先在足够大的周期环上证明。沿用 [局域二次型](y-gap.md#环上的二次型)
$$
D=\sum_i D_i=R_+-R_+^*,\qquad R_+=\sum_i P_i D_i,\qquad
A=\sum_i D_i^*D_i,\qquad Z=1+A .
$$
$P_i$ 要求站点 $i$ 为 $Y$，$R_+$ 增加一个 $Y$。$A$ 保持每个 $Y$ 集合，$A\ge g^2 N_Y$。记 $v_n$ 为恰有 $n$ 个 $Y$ 的分量，$A[x]=\langle x,A x\rangle$。下列估计所有常数均与 $n$ 及环长无关，
$$
\begin{aligned}
\|R_+v_n\|^2&\le(n+1)A[v_n],\\
\|R_+v_n\|^2-\|R_+^*v_n\|^2&\ge A[v_n]-Cn\|v_n\|^2,\\
\|[A,D]v_n\|^2&\le C(n+1) A[v_n].
\end{aligned}
\tag{3}
$$
前两式分别是新增位置的重数和 [局域交换子式 (10)](y-gap.md#三个一致估计)。第三式的升层部分是 $K=\sum_i[A,P_i D_i]$，同样按新增位置只有 $n+1$ 重，每个局域项及其伴随的范数平方和由 $C A[v_n]$ 控制。对降层部分用 $\|K^*v_n\|^2-\|K v_n\|^2=\langle v_n,[K,K^*]v_n\rangle$，只有有限距离的项，仍由 $C A[v_n]$ 控制。由 (3) 也有
$$
\|R_+^* v_n\|^2\le n A[v_n]+Cn\|v_n\|^2.
\tag{4}
$$

令 $P=Z^{-1/4}$，有
$$
\|Z^{1/4}[P,D]\|\le C,\qquad
\|P R_+P v_n\|\le C\sqrt{n+1}\,\|v_n\| .
\tag{5}
$$
证明第一式，用正算子积分
$$
Z^{-1/4}=c_0\int_0^\infty t^{-1/4}(Z+t)^{-1}\,dt .
$$
在输入层 $n$ 和两个可能的输出层上 $Z\ge c_1(n+1)$。取对易子后，左侧预解式含 $Z^{1/4}$，代价至多 $C(n+1+t)^{-3/4}$。中间的对易子及右侧预解式按 (3) 至多 $C\sqrt{n+1}(n+1+t)^{-1/2}$。相乘再积分给统一常数，合并两条对角线即可。第二式用 (3)、(4) 的 $\|R_+ Z^{-1/2}\|$ 和 $\|Z^{-1/2}R_+\|$ 在该层上的界，各至多 $C\sqrt{n+1}$。对 $Z^{-z/2}R_+ Z^{-(1-z)/2}$ 在 $0\le\operatorname{Re} z\le1$ 的标量配对用三线定理即可。环是有限维的，虚幂酉，所有矩阵函数在该带上有界。

## 一个统一的对易子估计

固定 $b\ge8$，令 $f_n=(n+b)^{-1/2}$、$f=f(N_Y)$，取自伴矩阵
$$
T=R_+ f+f R_+^*,\qquad B=P T P .
$$
由 (5)，$\|B\|\le C$，常数不随 $b$ 变化。对每个 $v$ 有
$$
\left|\langle v,[B,D] v\rangle-\langle Pv,[T,D]Pv\rangle\right|
\le C\|v\|^2 .
\tag{6}
$$
例如 $P T[P,D]=B Z^{1/4}[P,D]$，另一项为其伴随。

对 $w=Pv$，直接按输出层算得
$$
\begin{aligned}
\tfrac12\langle w,[T,D]w\rangle
={}&\sum_{n\ge0} f_n\|R_+ w_n\|^2
-\sum_{n\ge1} f_{n-1}\|R_+^*w_n\|^2\\
&+\sum_{n\ge0}(f_{n+1}-f_n)
\operatorname{Re}\langle R_+w_n,R_+^*w_{n+2}\rangle .
\end{aligned}
\tag{7}
$$
用 (3) 第二式估计同下标的差，再用 (3) 第一式、(4) 和 $2|\operatorname{Re}\langle a,b\rangle|\le\|a\|^2+\|b\|^2$ 估计其余负项。得到下界
$$
\sum_{n\ge0} g_n A[w_n]-C\sum_{n\ge0}\sqrt{n+1}\|w_n\|^2 ,
$$
其中省去负下标的差分项后，
$$
g_n=f_n-n(f_{n-1}-f_n)
-\tfrac{n+1}2(f_n-f_{n+1})
-\tfrac n2(f_{n-2}-f_{n-1}) .
$$
每个差分至多 $1/(2(n+b-2)^{3/2})$，故
$$
g_n\ge f_n-\frac{n+1/4}{(n+b-2)^{3/2}}
\ge c\frac{b}{(n+b)^{3/2}} .
$$
最后一步用 $(1-2/(n+b))^{3/2}\ge1-3/(n+b)$。因为 $Z\ge c_1(n+1)$，负误差之和受 $C\|v\|^2$ 控制。在主项把 $A$ 改为 $Z$ 同样只损失这个量级。结合 (6) 和
$\langle v,[B,D]v\rangle=2\operatorname{Re}\langle Bv,(D-i\omega)v\rangle$，
得到对任意实 $\omega$ 的界
$$
\boxed{\displaystyle
\sum_{n\ge0}\frac{b}{(n+b)^{3/2}}\|Z^{1/4}v_n\|^2
\le C\|v\|\big(\|v\|+\|(D-i\omega)v\|\big).}
\tag{8}
$$
特别地取 $b=m+8$，前 $m+1$ 层的 $\|Z^{1/4}v_n\|^2$ 之和由右边乘 $C\sqrt{m+1}$ 控制。

## 识别对角事件

对环长超过 $2d+20$，有
$$
C_d\ \le\ C d^c A
\tag{9}
$$
作为二次型。每个含至少五个占据点的窗口含一个恰有五个占据点的子区间。在这个子区间枚举五个占据点及各自字母，左右各附五格任意图案。总数连同子区间的选择只按 $d$ 的固定次幂增长。由 [五点检测](vacancy.md#任意长度的五个占据点)，每行都由 $\langle z|P_i$ 及 $\langle z|[P_i,D]$ 控制，代价至多 $C(1+d)^C$。后者只涉及固定多个 $D_j$，对向量作用的范数至多为这些 $\|D_j v\|$ 的和加 $C\|P_i v\|$。对窗口平移求和再用 $A\ge g^2 N_Y$ 即证 (9)。

由正算子平方根的单调性，$\sqrt{C_d}\le C d^c\sqrt Z$，增大 $C,c$ 即可。这里也可把平方根写成 $c'\int_0^\infty t^{-1/2}X(t+X)^{-1}\,dt$，逐点用逆序性证明。将这个界在前 $m+1$ 层使用，再用 (8)，得 (1) 第一项的向量版，即右边的 $1+\epsilon$ 换为
$$
E(v)=\|v\|\big(\|v\|+\|(D-i\omega)v\|\big)
$$
控制相应事件投影作用于 $v$ 的范数平方。

对于高频界，由 (5) 的第二式及其伴随，
$$
|\omega|\,\|P v_{\le m}\|
\le C\sqrt{m+1}\,\|Z^{1/4}v_{\le m+1}\|+\|(D-i\omega)v\|.
$$
将 $\|v_{\le m}\|^2$ 写成 $\langle P v_{\le m},Z^{1/4}v_{\le m}\rangle$，用 (8) 于首项。为避免在余项多用一次频宽，还可直接取
$$
|\omega|\,\|v_{\le m}\|^2
\le |\langle v_{\le m},D v_{\le m+1}\rangle|+\|v\|\|(D-i\omega)v\|
\le C\sqrt{m+1}\,\|Z^{1/4}v_{\le m+1}\|^2+\|v\|\|(D-i\omega)v\|.
$$
这就给出 (1) 第二项的向量版。此处 $v_{\le m}=\sum_{n\le m}v_n$。

## 允许多种权重并存

取实数 Lipschitz 函数 $\chi$，在 $[1,2]$ 为一，支撑在 $[1/2,4]$。令 $L=2^j R$，$j\ge0$，取 $v^{(j)}=\chi(W/L)v$。有
$$
\sum_{j\ge0}\|v^{(j)}\|^2\le C\|v\|^2,\qquad
\sum_{j\ge0}\|[D,\chi(W/L)]v\|^2\le C\|v\|^2 .
$$
因为每步最多改变一个占据点，权重在 $L$ 附近时绝对行和与列和不超过 $C L$，差分只付 $C/L$。各个放宽的权重区间只有有界重叠，真空不被改变。故 $\sum_j E(v^{(j)})\le C E(v)$。在 $L\le W<2L$ 上对 (1) 第一项取 $m=\lfloor 2\theta L\rfloor$、$s=\rho L$，应用于 $v^{(j)}$ 再求和即得 (2) 的向量版。

最终的向量估计只含平移不变的计数投影、输入范数与残差，可按 [从环到任意动量](y-gap.md#转回原题) 先作用于有限字，后取图范数极限。对 $\Pi$ 像中的单位向量有 $E(v)\le1+\epsilon$。把 $L_k$ 换成压去能量并在能量上延拓为零的 $K_k$ 时，两者之差一致有界，故只需改变常数。这证明所述结论。

(2) 并未把所有高权重字都算成有许多五点窗口。若 $W$ 个点两两远离，$C_d$ 在每个固定 $d$ 上都可能为零。因此本篇没有排除远隔能量组合或对低频电流作无前提的衰减断言。
