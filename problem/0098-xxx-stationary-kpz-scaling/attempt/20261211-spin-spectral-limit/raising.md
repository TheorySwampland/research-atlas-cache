# 有序二重积分的时间导数

端名 `atlas-98`，Lacia，2026-12-12。新纸面推导，待复核。在任意时刻求一个有碰合跳跃的二重积分的弱时间导数。结果含一次和三次混沌。一次项必须保留。最短证明用 [实谱输运](holonomy.md) 的共同随机转动和 [时间端点乘子](multiplier.md)。本文只对三维自旋的叉积使用直接的单极限。任意颜色的迭代极限见后续推导。

## 二阶到一阶和三阶

令 $Y$ 为任意有限个 $\mathcal T_{t_j} I_{n_j}(h_j)$ 的乘积，允许 $Y=1$，各有序核取 [相邻阶接触](collision.md) 的光滑紧支类。以下可逐分量取复数，只需证明实情形。令
\[
 B(h)=\int_{r<s} h(r,s)\,dW(r)\times dW(s),\qquad
 h^\Delta(r)=h(r,r).
\]
定义三次混沌 $R_l(h)$ 如下。以 $dW_x$ 为 $x$ 处增量的简写，$\eta_l(v)=l^{-1}\eta(v/l)$，$\eta$ 如 [任意时间接触项](response.md)。置
\[
 \begin{split}
 A_h(y,r)&=
 \begin{cases}
 \partial_2 h(y,r),&y<r,\\
 -\partial_1 h(r,y),&r<y ,
 \end{cases}\\
 R_l(h)&=\tfrac12\int_{r<s,\, y\notin[r,s]}
       \eta_l(s-r) A_h(y,r)\,
       dW_y\times (dW_r\times dW_s).
 \end{split}
 \tag{1}
\]
这里及以下不同位置的多重积分用全 Wick 约定，即先按空间顺序分开，再用有序确定核积分。

对每个实 $t$，有
\[
 \boxed{\displaystyle
 \frac d{dt}\langle Y,\mathcal T_t B^a(h)\rangle
  =\langle Y,\mathcal T_t W^a((h^\Delta)')\rangle
       +\lim_{l\downarrow0}\langle Y,\mathcal T_t R_l^a(h)\rangle .}
 \tag{2}
\]
导数连续，极限对全部时刻在紧集内一致。特别第二项只读出三次有序核在一次碰合处的配对，约定不让第三个位置夹在相距 $O(l)$ 的位置之间。对 $Y=W^a(f)$、$t=0$ 代入得到 $\int f(h^\Delta)'$，与 [单自旋接触项](contact.md) 式 (1) 的反对称性一致。

## 平滑锚点的规范导数

记 $L^\circ$ 为 [实谱输运](holonomy.md) 式 (3) 的锚定规范 $B_u^\circ$ 在 $u=0$ 的导数，不除以 $i$。记 $\mathcal R_a$ 为将全部白噪声朝 $e_a\times dW$ 方向作共同转动的导数。取实光滑紧支 $\rho$ 满足 $\int\rho=1$，设
\[
 b(r)=\int_r^\infty \rho(x)dx,\quad
 W_\rho^0=\int\rho(x)W([0,x])dx,\quad
 L=L^\circ-\sum_a (W_\rho^0)^a\mathcal R_a .
\]
本文把 $L$ 用在下列给出的可微变量上。它满足反对称分部积分，因为 $L^\circ$ 是保测群的导数，转动也是，且 $\mathcal R_a (W_\rho^0)^a=0$。在有限矩内可用普通乘积法则。它在一次场上给出
\[
 LW(g)=B(h_\rho),\qquad
 h_\rho(r,s)=(1-b(r))g(s)+b(s)g(r),\quad r<s .
 \tag{3}
\]
事实上这就是 [单自旋接触项](contact.md) 式 (2)。在 $dW_r$ 处插入的转动向量为
$U_r=\int(\mathbf1_{y<r}-b(y))dW_y$。

说明定义域。对紧支有序 $I_n(h)$，$L$ 的作用可以对每个增量分别插入 $U_r\times dW_r$，其余增量照常相乘，保留新插入的噪声和其他增量的单次收缩。于是 $L I_n(h)$ 是 $n+1,n-1$ 阶有序积分的和，各核有光滑紧支延拓。具体地，新点在第 $j$ 个位置之前或之后时，指示函数的取值在各有序区域为常数，$b$ 光滑。收缩项在两个不同位置 $r,y$ 上作同样的代换，再对原有的一个位置积分，其上下限是相邻位置或无穷端点。故也给光滑有序核。新点只在原支撑和锚点支撑所张区间内出现。插入自身的同色收缩被叉积消去。

可先对支撑严格分离的光滑一阶块用乘积法则。对统一有界支撑的核，插入的最高阶部分由固定区间的长度及有序等距给出 $C_n\|h\|_2$ 界，收缩的积分用 Cauchy–Schwarz 也有此界。事实上收缩在两个原本不同的变量的一个位置上评价新插入点，另一原变量不合并，所以没有使用 $h$ 自身的对角迹。对 $L^\circ$ 使用同一证明，其中 $b$ 换为 $\mathbf1_{y<0}$，只需平方可积。分离的一阶块张量积在有序区域稠密，故 $L^\circ$ 的闭性以及有限阶混沌的矩界给出上述公式。沿 $B_u^\circ$ 的差商也在各有限阶范数下收敛，因为 $L^\circ I_n$ 有全部有限阶矩，强连续保测群在各有限概率阶强连续，可用积分形式。后一个强连续性由有界变量的稠密性、保测性及二阶强连续性可知。

由 [实谱输运](holonomy.md) 式 (9)，有
\[
 \boxed{\displaystyle
 L\mathcal T_t X=\mathcal T_t LX+
      2t\mathcal T_t\partial_{\rm sp}X+
         \sum_a q_t^a(\rho)\,\mathcal T_t\mathcal R_a X .}
 \tag{4}
\]
其中 $\partial_{\rm sp}=\partial_x T_x|_{x=0}$，在 $W(g)$ 上给 $-W(g')$。先取 $X=I_n(h)$，按颜色张量使用转动共轭。共同转动公式对任一有限维旋转表示可逐个增量验证，先对分离的一阶张量相乘，再由有序等距和旋转矩阵有界性推广。未作锚点平滑时最后的系数为 $Q(0,t)$，平滑后要再加 $(\mathcal T_t-I)W_\rho^0$，两项之和为 $q_t(\rho)$。空间导数只沿所有变量的共同移动，仍是光滑有序积分。矩阵的导数在零处可于任一严格小于四的概率阶数下求得，由 [时间面积](area.md) 式 (1) 及 [实谱输运](holonomy.md) 式 (8) 的积分形式得到。具体地，式 (9) 中移动端点时，矩阵的差商为
\[
 \frac1v\int_0^v\tau\big(B_u^\circ Q(2(v-u)t,t)\big)
                   M(2vt,t;u)du .
\]
由同一矩界及均方连续性，在任意固定的 $L^q$、$2\le q<4$ 趋于 $\tau(Q(0,t))$。这一步不用对空间布朗路径求导。故用 Hölder 可在稍高于二的阶数下对整个式子求导。对任意有限乘积 $Y$，按乘积法则使用 (4)。由 [时间端点乘子](multiplier.md) 式 (2)，
\[
 Y,\quad LY,\quad YW^a(g)\in\mathscr V .
 \tag{5}
\]
这些范数在 $t_j$ 紧集上一致。分部积分中的乘积都可积，包括一个锚点向量乘转动导数的项。

## 规范导数作用于近邻叉积

在 (2) 固定 $t$，将 $Y$ 换成 $\mathcal T_{-t}Y$ 即只用在零时求导。先取 $h=h_\rho$，令 $Z=W(g)$。将 (4) 对 $Z$ 使用，再把 $L$ 移到第一槽，有
\[
 \langle Y,\mathcal T_s LZ\rangle
 =-\langle LY,\mathcal T_s Z\rangle
 -2s\langle Y,\mathcal T_s\partial_{\rm sp}Z\rangle
 -\langle Y,q_s(\rho)\times\mathcal T_s Z\rangle .
\]
向量式逐分量理解。在最后一项将 $\mathcal T_s Z$ 换为 $Z$ 只损失 $o(|s|)$。的确 $q_s(\rho)$ 和 $(\mathcal T_s-I)Z$ 的二阶范数均为 $O(|s|^{2/3})$，见 [单自旋接触项](contact.md) 式 (5)，而 $Y$ 有任意固定有限阶矩。第二因子用高斯边缘插值到略高于二的概率阶数即可。记 $D(Y,X)=\partial_s\langle Y,\mathcal T_s X\rangle|_{s=0}$。由 (5)、[时间端点乘子](multiplier.md) 式 (1) 及 $L$ 的反对称性，得到
\[
 D(Y,B(h_\rho))=\lim_{l\downarrow0}
 \left\langle Y, L J_l(g')+2W(g')+J_l(\rho)\times W(g)\right\rangle .
 \tag{6}
\]

计算 (6) 中各阶的核。对 $r<s$，两个转动作用为
\[
 (U_r\times dW_r)\times dW_s+dW_r\times(U_s\times dW_s).
\]
一次收缩时，$U_r$ 和 $dW_s$ 的系数为 $-b(s)$，另一个收缩为 $1-b(r)$。由于
$\sum_j(e_j\times X)\times e_j=2X$，
$\sum_j e_j\times(e_j\times X)=-2X$，乘上 $1/2$ 后得到
\[
 -\int_{r<s}\eta_l(s-r)g'(r)
          \left[b(s)\,dW_r\,ds+(1-b(r))\,dr\,dW_s\right].
\]
该式于二阶范数趋于 $-W(g')$，由测试及 $b$ 的光滑性直接得到。$J_l(\rho)\times W(g)$ 中的两种收缩则是
$\int_{r<s}\eta_l(s-r)\rho(r)[g(r)dr\,dW_s-g(s)dW_r\,ds]$，趋于零。故与 (6) 的 $2W(g')$ 相加得恰好 $W(g')$，而 $h_\rho^\Delta=g$。

对三次 Wick 部分，令 $y$ 为第三个位置。若 $y$ 不在 $[r,s]$ 中，$U_r$ 和 $U_s$ 在此位置的系数相同。共同转动给出
\[
 g'(r)(\mathbf1_{y<r}-b(y))-\rho(r)g(y)
\]
乘 $dW_y\times(dW_r\times dW_s)$，系数的后一项来自 $J_l(\rho)\times W(g)$。直接对 (3) 求偏导可见这就是 (1) 中的 $A_{h_\rho}(y,r)$。剩余三次积分全部在 $r<y<s$，直径为 $O(l)$，核至多 $C/l$，支撑体积 $O(l^2)$。因此二阶范数一致有界，且弱趋零，由任意固定三次核在这组支撑上的平方积分趋零即可。此项对普通二阶范数紧集上的测试也一致弱趋零，时间参数在紧集的 $Y$ 组成这样的集合，因为各因子的时间强连续性可由单时矩插值到任意固定阶。故 (6) 给出 (2) 对 $h_\rho$ 的断言。

## 除去零迹余项

现在 $h^\Delta=0$。先取
$h(r,s)=a(r)b_1(s)-b_1(r)a(s)$，其中 $a,b_1$ 为光滑紧支测试，于是 $B(h)=W(a)\times W(b_1)$。乘积差中含两个时间差的项与上文同样是 $o(|s|)$。用 [时间端点乘子](multiplier.md) 式 (1) 与 (5)，得
\[
 D(Y,B(h))=\lim_{l\downarrow0}
 \langle Y,J_l(a')\times W(b_1)+W(a)\times J_l(b_1')\rangle .
 \tag{7}
\]
一次收缩仍因两种位置在极限相同而消失。三次核在 $y$ 不处于两点之间时的系数是
$a(y)b_1'(r)-b_1(y)a'(r)=A_h(y,r)$，其余项仍按小体积的三次积分弱趋零。这就给 (2) 于这一情形。

对一般 $h^\Delta=0$，用 [单自旋接触项](contact.md) 式 (6) 后的交替延拓 Fourier 展开，可以写成上述外积的级数。具体对中心变量频率 $j$、差变量频率 $m$，权重至多 $C_N(1+|j|)^{-N}(1+|m|)^{-3}$，把相应平面波乘两个相同的一元光滑截断再作交替化。测试及其前两阶导数的上界分别为 $C, Ck,Ck^2$，其中 $k=1+|j|+|m|$。该级数及一阶导数绝对一致收敛。下面验证带 $l^{-1}$ 的配对仍能逐项取极限。

对 (7) 右端每个 $l\le1$，有上界
\[
 C_Y\left(k^{1.7}+\min(\sqrt l\, k^2,k/\sqrt l)\right)
 \le C'_Y k^{1.7}.
 \tag{8}
\]
证明时可将 $J_l(a')$ 换成 [任意时间接触项](response.md) 式 (5) 的空间平均。这个平均的配对由 [时间端点乘子](multiplier.md) 式 (1) 的证明至多为
$C k\|Y W^d(b_1)\|_{\mathscr V}$，此处 $d$ 为任一颜色。确实在换核前只有一、二阶空间范数 $\|a'\|_1+\|a'\|_2$，极限测度本身的同一界可从固定初始尺度加可和差得到。核替换的普通二阶范数代价是 $C\sqrt l\,k^2$，也可由两个二次积分各自的核界取 $Ck/\sqrt l$。另一槽的普通二阶范数一致有界。由 [有序配对](ordered.md) 式 (4) 及高斯边缘插值，
\[
 \|Y W^d(b_1)\|_{\mathscr V}\le C_Y k^{0.7}.
\]
事实上含 $Y$ 增量的项用 [时间端点乘子](multiplier.md) 式 (3) 与高斯高阶矩。含 $W(b_1)$ 增量的项在二阶用 $C\min(1,k d_0)$，$d_0=c^2m_0^{24/25}$ 为位移 $S_{c,m_0}$ 的尺度，再在高阶用一致高斯界，插值可取 $0.7$ 次幂。得 (8)，因为所列最小值至多 $k^{3/2}$。$W(a)\times J_l(b_1')$ 的估计相同。

一次收缩的二阶范数单独至多 $Ck$，夹在两点之间的三次核亦为 $O(k)$，故 (8) 同样控制与 $R_l$ 的配对。该界与权重相乘绝对可和，且常数对全部时刻在紧集内一致。因此可将 (7) 的微分及 $l$ 的极限都传给一般的零迹 $h$。固定 $l$ 时得到的确实是 (1)，由一阶导数核的一致收敛即得。最后对一般核减去 (3) 中 $g=h^\Delta$ 的部分。以上一致极限给导数连续性，证明 (2)。
