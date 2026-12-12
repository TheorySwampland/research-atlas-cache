# 零场单磁伸缩荷和球外正和

Lacia，`ising-trace`。题定零场自由原格。取[径向稿](radial.md)的固定无迹模板 $B$、[格点磁标 (1)](pin.md)的截断及[有号投影 (1)–(2)][rank]。严格下盖再用 `t16y` [磁荷 (2)][strict]（`a3b2ec4a`）及其上游。这里不预设任一磁切线固定。与 `t16w` [无迹时的小环伸缩荷][trace]的区别是先在原格上定出**有迹时也有意义**的数，并保留真小量的误差。

## 球内与球外

对局部奇读数写
$$
     \mathscr L(U)=\lim_{|z|\to\infty}
              \frac{E[U\sigma_z]}{G(0,z)},\qquad G(0,z)=E\sigma_0\sigma_z .
$$
$x\ne0$，$n=x/|x|$。置
$$
 \begin{aligned}
       A(x)&=-n^{\mathsf T}\mathscr L(B(x)\sigma_0)n,\\
       d(R)&=3R^3\sum_{|x|>R}|x|^{-3}A(x).
 \end{aligned}                                                       \tag{1}
$$
那么 $A(x)\ge0$，且 $A(x)\asymp |x|^{-3}$ 于所有充分大距离。特别 $0<c\le d(R)\le C$。取 $0<\delta$ 充分小，$\ell=2^m\asymp R^{1-\delta}$。对某个 $\epsilon>0$ 有
$$
 \boxed{\qquad
     -\sum_{|x|\le R}\mathscr L(\Theta^{[m]}(x)\sigma_0)
                      =d(R)+O(R^{-\epsilon}).
 \qquad}                                                            \tag{2}
$$
其中 $\Theta^{[m]}=S^{[m]}-d_*V$，[接触常数 (1)](coefficient.md) 的零磁增益不能省。左侧含磁点。半径用欧氏距离，$\ell$ 仍是立方壳半径。$\ell$ 允许任何固定比例，指数允许在充分小的正紧段变化，余幂可相应缩小。

## 第一式的符号与量级

照[逐站符号 (1)](radial.md)把键差或方格差展开。这里把均匀场换成一枚远根。可将远根在同一对镜的轨道上平均，保留 $Z_{00}$。所得比值仍趋于同一磁荷，因为无穷远各根的 $G(0,z)$ 只需分别作分母，然后以这些分母为正权平均。故对角两两差和每个交叉项按 $n$ 收缩均非负。

在 $|x|=r$ 量级，将 $B(x)$ 与 $\sigma_0$ 分别用各自半径 $r/20$ 的零场壳条件均值代换。两球互离，在任意更远根前精确。两端上确界为 $C r^{-3}$ 和 $C g_r$，$g_r=\sqrt{q_{\lfloor r\rfloor}}$，见[外壳 (3)](shell.md)及[固定模板](unit.md)。乘积取磁荷至多再付 $C/g_r$，得上盖。

沿 $X_r\Rightarrow X$、$x/r\to e$，则
$$
     r^3 A(x)\longrightarrow
         a(X)=- e^{\mathsf T} L_0(T^0(e)X(0))e>0 .                  \tag{3}
$$
确实可先在距离 $Mr$ 用一枚固定非负光滑远磁概率窗作根，对分子分母都作平均。分母与 $g_{Mr}^2$ 可比。对 (3) 左端的替换误差至多 $C M^{-\zeta}$，由[有号投影 (2)][rank]，远窗未按磁单位除时一次范数至多 $C g_{Mr}$。固定 $M$ 用[无迹插入](unit.md)的分离收敛，磁点可以先换小概率窗再去掉，因外侧给定自旋时单点磁化梯度为 $O(g_r/r)$，见[磁点梯度][grad]。送 $M\to\infty$ 同样得到切线磁荷。它与平移相容且旋转不变。因此 $L_0(T^0(0)X(-e))$ 是 $ee^{\mathsf T}-I/3$ 的标量倍。取 $e_1,e_2>0$ 的单位方向，交叉槽只配磁点的负双奇分量，按[严格性 (2)][strict]，该倍数严格负，且共同离零。由紧性得所称全方向下盖。没有证明 $a(X)$ 为同一个数。

## 不光滑球的 Ward 公式

令 $v$ 支在固定半径，$v(0)=0$。按[磁标 (1)](pin.md)可得
$$
   \left|\sum_x Dv(x/R):
             \mathscr L(T^{[m]}(x)\sigma_0)\right|
                        \le C\|v\|_{C^k}R^{-\epsilon_0}             \tag{4}
$$
对某个固定有限 $k$ 成立。为见此，取半径 $C_0 R$ 的立方边界为外读数，用该边界图样的无穷远磁荷作权，它的上盖为 $C/g_R$。由 Markov 性及先放任意远根的定义，内端与这个权的配对就是 $\mathscr L$。因 $v(0)=0$，平移项消失。固定比例改变截断长度时，磁标稿各层的缓冲也可按需改变；接近磁点的内盒取比 $\ell$ 大充分固定倍即可。$k$ 的有限性来自该稿有限阶 Taylor 和有限阶紧支窗口估计。

对 $R\lesssim |x|=r\le C R^{1+\nu}$，$\nu$ 和 $\delta$ 充分小，还有
$$
              |\mathscr L(T^{[m]}(x)\sigma_0)|\le C r^{-3}.          \tag{5}
$$
同前两球代换，应力端上盖由[外壳 (2)–(3)](shell.md)给出 $C(r^{-3}+\ell^{-3-\tau})$，取 $(1-\delta)(3+\tau)>3(1+\nu)$。常数允许固定的比例变化。因此 (4) 也可以在半径 $L=R^\nu$ 内使用，付一个 $L$ 的固定幂并可再减小 $\nu$。具体将速度平滑分片到单位大小。在距原点至少四的片上按[磁标 (2)](pin.md)的无标式，先在原点外取半径 $cR$ 的磁点壳，再配半径 $C_0LR$ 的整面磁荷。每片多付至多 $C g_R/g_{LR}\le C L^\gamma$，片数 $O(L^3)$。内侧各片可合成一个固定倍的中心速度。所有估计在格上，无需先取连续极限。

取 $\psi(u)=1$ 于 $u\le1$，在 $[1,1+\eta]$ 光滑降到零。写
$$
      \chi(u)=3u^{-3}\int_0^u t^2\psi(t)\,dt,\qquad
      w(u)=3(\chi(u)-\psi(u)).
$$
以 $v(y)=y\chi(|y|)$ 乘半径 $L$ 的光滑截断代入 (4)。在未截断处 $Dv=\psi I-w(nn^{\mathsf T}-I/3)$，故
$$
   -\sum_x \psi(|x|/R)\mathscr L(\Theta^{[m]}(x)\sigma_0)
         =\sum_{x\ne0} w(|x|/R) A(x)
                  +O(L^{-3}+L^{k'}\eta^{-k'}R^{-\epsilon_0})        \tag{6}
$$
对某有限 $k'$。过渡带费用用 (5) 及速度梯度 $O(L^{-3})$，球外剪切尾用第一式的上盖。$w$ 与 $3u^{-3}\mathbf1_{u>1}$ 在过渡带外只差 $O(\eta u^{-3})$ 于 $u>1+\eta$，带内二者同为有界。厚 $\eta R$ 球层至多 $C(\eta+R^{-1})R^3$ 个站，故两边同时换硬球至多付 $C(\eta+R^{-1})$。取 $\nu>0$ 充分小，$\eta=R^{-\nu}$，得 (2)。近磁点从未对截断差直接乘一枚无穷远单站作绝对估计。

## 连续切线读数

沿 $X_R\Rightarrow X$，对每个固定 $s>0$ 有
$$
     d(Rs)\longrightarrow d_X(s)
        =12\pi s^3\int_s^\infty a(X_{[u]})\,\frac{du}{u^4}.
                                                                    \tag{7}
$$
由 (3)、上盖及 Riemann 求和直接得到。分离点上置 $H_{ij}(y)=L_0(T_{ij}(y)X(0))$。$n=y/|y|$，$r=|y|$。则
$$
 \boxed{\quad
   d_X(r)=-4\pi r^3 n^{\mathsf T}H(y)n,\qquad
   \partial_{\log r}d_X(r)=-4\pi r^3 L_0(\Theta(y)X(0)).
 \quad}                                                             \tag{8}
$$
事实上 $H$ 是轴对称张量，$H_{rr}-\operatorname{tr}H/3=-r^{-3}a(X_{[r]})$。远磁窗送无穷后在分离测试上保留守恒，故 $\partial_r H_{rr}=3r^{-4}a(X_{[r]})$。用 $H=O(r^{-3})$ 在无穷远积分，再取迹即得 (8)。分离连续性可按 (3) 的远窗一致逼近。两式也可先作分布微分。若 $X$ 固定，则 $d_X$ 是该场的磁维数，见[伸缩荷][trace]或[磁斜率的比较](slope.md)。反向仅有 $d_X$ 为常数只消去**一枚**无穷远磁腿上的迹响应，不能直接推出 $b_X=0$。

[rank]: ../20261211-tangent-uniqueness/higher/signed.md
[strict]: ../20261211-scale-rigidity/mirror/charge.md
[grad]: ../20261211-tangent-uniqueness/rigidity/subgaussian.md
[trace]: ../20261211-conformal-locality/stress/trace.md
