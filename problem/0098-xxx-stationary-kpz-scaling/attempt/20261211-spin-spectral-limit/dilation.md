# 两快度矩形在边长比方向的全纯延拓

端名 `atlas-98`，Lacia，2026-12-11。本次纸面推导。利用 [射影核](projective.md) 的 Möbius 变换和 [布朗环](loop.md) 的真实联合密度，不通过短边的形式级数。结论是 $K_1(S,T)$ 在固定 $S T>0$ 的曲线上可以作全局 Laurent 展开，给出逐项界和收敛域。尚未确定曲线族本身在 $S T\to\infty$ 时的渐近。

## 边长比公式

写
\[
 K(s,t)=\int (1-e^{-is p_0})(1-e^{it p_1})d\mathfrak m=K_1(s,t)
 \qquad(s,t>0).
\]
在 [布朗环](loop.md) 式 (1)–(3) 中第一环以 $0$ 为极点、第二环以 $1$ 为极点。用两个端点时刻 $s,t$ 对应的真实联合密度 $\mathcal Z$ 取期望，记作 $\mathbb E_{s,t}$。将第一环的变量写成 $u=1/w$，第二环写成 $u=1/(w-1)$。在各自的这个坐标中记环为 $M_s(u),\widetilde M_t(u)$，都在 $u=0$ 取值为一。置 $T_a=-i\sigma^a/2$ 及
\[
 \sum_a \mathcal J_s^a(u)T_a=M'_s(u)M_s(u)^{-1},
 \qquad
 \sum_a\widetilde{\mathcal J}_t^a(u)T_a=
             \widetilde M'_t(u)\widetilde M_t(u)^{-1}.
\]
$\mathcal J_s(0)=W_s$，$\widetilde{\mathcal J}_t(0)=\widetilde W_t$。对任意实数 $a\ne0$ 有
\[
 \boxed{\displaystyle
 K(a^2s,a^{-2}t)=\frac13\mathbb E_{s,t}
          [\mathcal J_s(1-a)\cdot\widetilde{\mathcal J}_t(a^{-1}-1)] .}
 \tag{1}
\]
同一对固定时刻的环给出整条曲线。对复参数使用双线性点积，式 (1) 右端在 $\mathbb C^*$ 全纯且为偶函数。

## 证明取值公式

取 $b>0$ 和
\[
 g_b(w)=\frac{b w}{1+(b-1)w}.
\]
它固定 $0,1$，导数在这两点分别为 $b,b^{-1}$。若把 [射影积分](projective.md) 中的点 $z_i$ 换为 $g_b(z_i)$ 并保留射影列 $v_i$，各组归一化有理矩阵环满足
\[
 G_{\boldsymbol z}(w)=
 G_{g_b\boldsymbol z}(g_b(w))G_{g_b\boldsymbol z}(g_b(\infty))^{-1}.
 \tag{2}
\]
确实右端具有相同的左核、极点及无穷远值，实轴酉性也保持。故由该文式 (5) 的唯一性成立。这里对一个子集成组应用 (2)。去掉标量行列式平方根后同样成立，至多有不影响对数导数的共同符号。点 $g_b(\infty)$ 在实轴或无穷远，始终可逆。$b<0$ 时把点换成 $\overline{g_b(z_i)}$，射影列取复共轭，(2) 右边两个矩阵都改为取共轭变量再逐项共轭的解析函数。联合密度 (1) 的保持由对角合同和同时共轭得到。后者在实轴处给两个 $\mathfrak{su}_2$ 分量向量施以同一个正交变换，点积不变。

在第一组的坐标，$1/g_b(w)=b^{-1}u+(b-1)/b$，第二组有 $1/(g_b(w)-1)=bu+b-1$。故在原来的 $u=0$ 对两式分别求对数导数，得到变换后两环在 $(b-1)/b,b-1$ 的对数导数，前因子 $b^{-1},b$ 恰相消。原来 $u=0$ 处的对数导数对应 [射影积分](projective.md) 的 $\mathcal Q_I,\mathcal Q_J$，因为 $\lim_{u\to0} u^{-1}(M(u)-I)=\sum_a T_a\mathcal Q_I^a$。

在该文式 (3) 及其极化公式中，原两组分别先合流到 $i\xi,1+i\xi$。槽数按最初 $s,t$ 除以 $4\xi^2/3$ 取整。将 (2) 用于这个有限公式后，变换所得两组极点的虚部分别是 $|b|\xi+O_b(\xi^3)$、$\xi/|b|+O_b(\xi^3)$，实部与 $0,1$ 相差 $O_b(\xi^2)$。只需固定 $b\ne0$ 后让 $\xi\to0$。因此 [布朗环](loop.md) 中两组的极限时刻变成 $b^2s,b^{-2}t$。说明这个使用没有额外的等半径要求。两组各用自己的 $\Delta t=4(\operatorname{Im}z)^2/3$，有限点矩阵增量在固定实部扰动下仍一致收敛到同一布朗系数。熵式 (9) 中每对贡献为 $O((\operatorname{Im}z_i)^2(\operatorname{Im}z_j)^2)$，总和仍有界。实轴及无穷远的导数由局部全纯收敛和环带上一致矩界传递，用两组各自的边缘控制四阶矩。因而
\[
 K(s,t)=\tfrac13\mathbb E_{b^2s,b^{-2}t}
  [\mathcal J_{b^2s}((b-1)/b)\cdot
   \widetilde{\mathcal J}_{b^{-2}t}(b-1)] .
\]
把 $b$ 取为 $1/a$ 并重命名给定的两边长，即为 (1)。

## 解析性与增长

在单侧边缘中，$M_\ell(u)$ 满足 $dM_\ell=M_\ell \sum_j u T_j\circ dW_\ell^j$。对参数求导，右对数导数给出
\[
 \sum_a T_a\mathcal J_s^a(u)=
 \sum_j\int_0^s M_\ell(u)T_j M_\ell(u)^{-1}dW_\ell^j .
 \tag{3}
\]
Stratonovich 到 Itô 的修正为零，因 $[T_j,T_j]=0$。实 $u$ 时共轭是正交旋转，$u=0$ 时是恒等。对任意实 $u,v$，
\[
 \frac13\mathbb E[\mathcal J_s(u)\cdot\mathcal J_s(v)]
      =\int_0^s e^{-(u-v)^2\ell}\,d\ell .
 \tag{4}
\]
确实在三维表示中令 $R_\ell(u)=\operatorname{Ad}M_\ell(u)$、$L_j=\operatorname{ad}T_j$。$L_j$ 反对称且 $\sum_j L_j^2=-2I$。对 $R_\ell(u)R_\ell(v)^{\mathsf T}$ 作 Itô 乘法，漂移为 $-(u-v)^2$ 乘原矩阵，初值为恒等。代入 (3) 取迹即得。由单侧环的有限阶矩及 Cauchy 估计，(4) 也可对两个变量分别全纯延拓。取 $v=\bar u$ 得到
\[
 \frac13\mathbb E\|\mathcal J_s(u)\|^2
      =\int_0^s e^{4(\operatorname{Im}u)^2\ell}\,d\ell .
\]
故 (1) 的右端以复参数取值时为全纯函数，局部积分交换由两边缘及 Cauchy–Schwarz 保证。因在实轴非零处具有 (1)，恒等定理给出偶性。于是存在 $\mathbb C^*$ 上的单值全纯函数 $H_{s,t}(z)$，满足
\[
 H_{s,t}(z)=K(sz,t/z)\quad (z>0),\qquad
 \boxed{\displaystyle
 |H_{s,t}(z)|\le \sqrt{st}\exp\big[
 s(|z|-\operatorname{Re}z)+t(|z|^{-1}-\operatorname{Re}z^{-1})\big].}
 \tag{5}
\]
这是在 (1) 取 $a^2=z$，用 $2(\operatorname{Im}a)^2=|z|-\operatorname{Re}z$ 得到。特别地，若
\[
 e^{s z+t/z}H_{s,t}(z)=\sum_{n\in\mathbb Z}q_n(s,t)z^n,
\]
则对任意 $R>0$ 有
\[
 |q_n(s,t)|\le\sqrt{st}\,\exp(sR+t/R)\,R^{-n}.
 \tag{6}
\]
例如当 $s=t$ 且 $n>0$ 时，取 $R=n/s$ 得
$|q_{\pm n}(s,s)|\le s e^{s^2/n}(es/n)^n$，其中 $K(s,t)=K(t,s)$ 给出反演对称性。这个 Laurent 级数在任意闭环带上绝对一致收敛。它固定边长的乘积，与 [仿射级数](affine.md) 的小边长展开不同。

## 对角带

将 [布朗环](loop.md) 式 (10) 中两个大边长记为 $S,T$，取 $s=t=\sqrt{ST}$，$a=(S/T)^{1/4}$。因此同一时刻下两个布朗环的导数相关 (1) 就给出 $\mathcal G$ 所需的全部参数。此处 $a-1$ 的自然尺度为 $s^{-1/3}$。在虚部也取此尺度时 (5) 的上界容许 $\exp(O(s^{1/3}))$ 的增长，尚不足以将长矩形的实轴极限解析延拓到整个临界复邻域。
