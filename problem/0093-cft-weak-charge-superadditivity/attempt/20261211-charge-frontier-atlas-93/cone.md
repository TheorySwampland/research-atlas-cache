# 一个固定的三维候选与两支上的全局变分

**层次。** 选取具体的三维 $\mathcal N=2$ $O(3)$ Wess–Zumino 模型。以下定理是其所给模空间二导数能量泛函上的严格下界，含不均匀构型和另一分支。完整 CFT 的量子最低谱仍需[匹配](match.md)。最低点处的一圈余项见[量子涨落](fluctuation.md)。

## 理论与圆周

考虑固定的四个手征多重态 $X_1,X_2,X_3,S$ 和超势

$$
W=gS\sum_{i=1}^3 X_i^2,\qquad g\ne0.
$$

取通常讨论的三维红外超共形不动点。模型的对称性、局域化和 bootstrap 证据见 [Chester–Iliesiu–Pufu–Yacoby，式 (1.2)、§2、表 1 和 2](https://arxiv.org/pdf/1511.07552#page=6)。该文的 $Z_i,X$ 在这里分别记为 $X_i,S$。没有加入 $S^3$。令

$$
\delta=\Delta_X,\qquad \eta=\Delta_S=2-2\delta .
$$

最后一个等式来自超势的 R 荷。在相互作用手征场满足标量幺正界及饱和即自由的标准前提下，$1/2<\delta<3/4$。下文只用该范围，无需局域化的小数值。

取普通味荷 $F(X_i)=1,F(S)=-2$，并取 $SO(3)$ 绕一根轴的生成元 $Q$，向量权为 $1,0,-1$。保留全部 $F=0$ 的局域场，依[不变理论引理](ray.md)得到新理论。两个生成元均是内禀的味对称，不涉及物理空间旋转。$SO(3)$ 守恒流的升降分量本身为 $F=0$、$Q=\pm1$，所以新理论上的圆周忠实。所求 $f(q)$ 严格等于亲本同时固定 $Q=q,F=0$ 的最低维数。没有固定 R 荷、自旋、费米奇偶或其他量。

## 模空间数据

F 项方程为 $X\cdot X=0$ 和 $S X_i=0$。采用通常的无额外分支假设。两支分别为

* $S=0$ 的二次锥 $\mathcal M_X$。在复基下可写 $X_+=z_1^2,\ X_-=z_2^2,\ X_0=i\sqrt2 z_1z_2$，满足 $2X_+X_-+X_0^2=0$。$z$ 与 $-z$ 识别。
* $X=0$ 的复线 $\mathcal M_S$。

两支只在锥顶相交。一般非零 $X$ 处的超势 Hessian 把 $S$ 与 $X$ 的一个法向组合配对，秩为二。一般非零 $S$ 处三个 $X_i$ 都有质量。这里用到的红外输入是在光滑部分只有相应的切向手征多重态无质量。

在 $\mathcal M_X$ 上，$z$ 为 $SU(2)$ 双重态，$F$ 权均为 $1/2$，$Q$ 权为 $1/2,-1/2$。$z$ 是双覆盖上的坐标，其标度权为 $\delta/2$，不是原点处的局域场。$SU(2)\times U(1)$ 在固定 $z^\dagger z$ 的球面上传递。三维 $\mathcal N=2$ 的二导数度量为 Kähler 度量，齐次 Kähler 势的质量量纲为一。取

$$
K_X=c_X(z^\dagger z)^a,\qquad a=1/\delta,\qquad
K_S=c_S |S|^{1/\eta},\qquad c_X,c_S>0.
$$

这也可直接从 $U(2)$ 不变的 Hermitian 张量 $g_{i\bar j}=h(w)\delta_{ij}+k(w)\bar z_i z_j$ 得到，$w=z^\dagger z$。Kähler 条件给出 $k=h'$，齐次性给出 $h\propto w^{a-1}$。因此纤维方向与水平方向的相对系数不含待拟合的耦合。

在单位三维柱面 $\mathbb R\times S^2$ 上令 $r,s$ 为使径向动能分别为 $\dot r^2/2,\dot s^2/2$ 的非负坐标。写

$$
z=\sqrt{w}\left(
\cos(\theta/2)e^{i(\varphi+\psi)/2},
\sin(\theta/2)e^{i(\varphi-\psi)/2}
\right),\qquad u=\cos\theta.
$$

$\partial_\varphi$ 对应 $F$，$\partial_\psi$ 对应 $Q$。角 $\xi=\arg S$ 上的 $F$ 作用为 $-2\partial_\xi$。取

$$
A=a/4,\qquad B=a^2/4,\qquad b=1/\eta^2 .
$$

用 $2\partial\bar\partial K$ 并吸收两个归一常数得到线元

$$
\begin{aligned}
g_X&=dr^2+r^2\{A(d\theta^2+\sin^2\theta\,d\psi^2)+B(d\varphi+u\,d\psi)^2\},\\
g_S&=ds^2+\frac{b}{4}s^2d\xi^2 .
\end{aligned}
\tag{1}
$$

柱面共形质量为 $1/2$。这里的二导数输入与 [Cuomo–Rastelli–Sharon §2](https://arxiv.org/abs/2406.19441v2) 的锥度量和共形曲率项相同。将模空间作用于**全部**固定荷低能态是单独的物理问题。

## 变分定理

在式 (1) 的锥上，甚至允许两支坐标同时存在并以直积度量 $g_X+g_S$ 计能。记 $\Phi$ 为全体坐标，积分均取单位 $S^2$ 的标准面积测度。设

$$
R=\int r^2,\quad T=\int s^2,\quad
G=\int|\nabla\Phi|^2,\quad
E=\frac12\int|\dot\Phi|^2+\frac12G+\frac18(R+T).
$$

固定瞬时总荷 $Q=q>0,F=0$，即速度和两个 Killing 场的积分内积分别为 $q,0$。则

$$
E\ge\sqrt{\delta}\,q.
\tag{2}
$$

取等号恰为 $X$ 支上的空间常值平衡轨道，除去初相位后由

$$
s=0,\quad u=0,\quad R=\frac{q}{A\mu},\quad
\dot\Phi=\mu\partial_\psi,\qquad
\mu=\frac{1}{2\sqrt A}=\sqrt{\delta}
\tag{3}
$$

给出。证明同时给出偏离此轨道的非负余项。结论允许空间分区、两支经过零点交接、不同角动量分布和纤维绕转。

### 惯量估计

由于 $q>0$，有 $R>0$。写

$$
\bar u=R^{-1}\int r^2u,\qquad V=\int r^2(u-\bar u)^2 .
$$

$Q,F$ 两个方向的积分 Gram 矩阵元为

$$
I_{QQ}=AR+(B-A)\int r^2u^2,\quad
I_{QF}=BR\bar u,\quad I_{FF}=BR+bT .
$$

正交投影 $Y=\partial_\psi-(I_{QF}/I_{FF})Y_F$，其中 $Y_F$ 是含两支的总 $F$ 生成元。$F=0$ 保证 $\int g(\dot\Phi,Y)=q$。有效惯量为

$$
I=\|Y\|_2^2=AR(1-\bar u^2)+(B-A)V+\frac{BR\,bT}{BR+bT}\bar u^2.
\tag{4}
$$

先用 Cauchy 不等式及 $B^{-1/2}+b^{-1/2}=2\delta+\eta=2$ 得到

$$
\frac{BR\,bT}{BR+bT}\le\frac{R+T}{4}.
\tag{5}
$$

$T=0$ 时直接成立。此步允许把净 $F$ 的补偿任意分给第二支。

再令 $c=\int ru/\int r$，则 $|c|\le1$ 且 $r(u-c)$ 均值为零。常数 $\bar u$ 使加权平方误差最小。单位二球的首个正 Laplace 本征值为二，故

$$
\begin{aligned}
V&\le\int r^2(u-c)^2\le\frac12\int |\nabla[r(u-c)]|^2\\
&\le\frac12(4+4/a)\int\left(|\nabla r|^2+A r^2|\nabla\theta|^2\right)
\le (2+2/a)G .
\end{aligned}
\tag{6}
$$

第三个不等式用 $|u-c|\le2$ 和 $|du|\le|d\theta|$ 作带权 Cauchy 估计。$r u$ 在顶点延拓为零，在整个锥上是 Lipschitz 函数。对光滑片逐点的估计可用于有限 Dirichlet 能量的构型，在 $r=0$ 的水平集上实函数 $r,ru$ 的弱梯度几乎处处为零。无需在整个球面选一个连续的双覆盖坐标。

因为 $1<a<2$，有 $(B-A)V\le 2A(a-1/a)G\le3AG$。联立 (4)–(6) 得

$$
A(R+T+4G)-I\ \ge\
AG + A T(1-\bar u^2)+(A-1/4)(R+T)\bar u^2.
\tag{7}
$$

### 能量余项

配平方给出精确等式

$$
E-\mu q=\frac12\|\dot\Phi-\mu Y\|_2^2
+\frac{A(R+T+4G)-I}{8A}.
\tag{8}
$$

式 (7) 的三项均非负，且 $A>1/4$。取等号必须 $G=T=\bar u=0$，再由速度平方和总荷得到 (3)。反向代入确有等号。任何 $E=\mu q+O(1)$ 的此类经典构型必须满足 $G=O(1)$、$T=O(1)$、$(R+T)\bar u^2=O(1)$ 和 $\|\dot\Phi-\mu Y\|_2=O(1)$。

## 与单荷角速度变分的区别

在亲本只固定 $Q$ 时，$I_{QQ}$ 对常值 $|u|=1$ 最大，对 $u=0$ 最小。当 $F$ 也被固定为零时，式 (4) 中的减项使最优轨道回到 $u=0$。这是固定不变子理论后出现负的旋转系势能曲率的原因。$F$ 的局部涨落仍存在，只移除了其改变总荷的零模。将 $F$ 的角坐标逐点删除会给出不同的理论。
