# 真实时间传递在面磁多项式上的二阶展开

**第二批，候选条件定理。** 用[碰撞稿 (1)–(3)](collision.md)、[磁梯度差型](form.md)、t13s [真面时间传递](../../20261211-tangent-uniqueness/fk/sharp.md)、t13t [共面逐边公式 (1)–(4)](../../20261211-conformal-locality/choice/magnetic/planar.md)、03 [两端标记 (1)–(2)](../../20261211-ising-c4-03-even-channel/plane/chain.md)及 t16x [磁多项式的双法向密度](../../20261211-ising-kac-fold/generator/annulus.md#弱极限与每一腿的系数)。仍只用任一固定实际切线。$P_t=e^{-tA}$ 是两张水平真面相距 $t$ 的物理时间传递。

## 结论

$F,G$ 为实光滑紧支面磁窗的有限多项式，$\nabla_x$ 为[磁差型稿](form.md)的磁窗微分。令
$$
 \begin{aligned}
      a(t)&=2\pi\int_0^t rK(r)\,dr\asymp t^2 g(t)^2,\\
      I_k(F,G)&=E\int
       (\nabla_{x_1}\cdots\nabla_{x_k}F)
       (\nabla_{x_1}\cdots\nabla_{x_k}G)\,d^2x_1\cdots d^2x_k ,
               \qquad I_0(F,G)=E[FG].
 \end{aligned}
$$
则
$$
 \boxed{\quad
    \langle F,P_t G\rangle
       =\sum_{k\ge0}\frac{(-a(t))^k}{k!} I_k(F,G)
          +\tfrac{t^2}{2}\big(\mathfrak a(F,G)+J(F,G)\big)+o(t^2).
 \quad}\tag{1}
$$
和为有限和。由 $\beta<3/4$，$k\ge4$ 的总和是 $o(t^2)$，但 $a(t)^2/t^2\to\infty$，不能一律省略二次收缩。

给出接触项 $J$ 的定义。由双线性只须设 $F=\prod_i\xi(f_i)$，$G=\prod_j\xi(g_j)$。每次去掉 $i,j$ 两槽，$Z$ 为余下全部面点，$\Phi_{ij}(Z)$ 为这批余窗的乘积。写 $D_{xy}$ 为两枚不同槽各取一次同向法向导数。则
$$
 \boxed{\quad
 J(F,G)=\sum_{i,j}\iiint f_i(x)g_j(x)\Phi_{ij}(Z)
          \big[K_0(|x-y|) S(Z)-D_{xy} S(x,y,Z)\big]\,d^2x\,d^2y\,dZ.
 \quad}\tag{2}
$$
$K_0(r)=-K'(r)/r$。对两腿情形括号为零，总奇数阶也取零。其余括号由[亏损 (3)](collision.md)可积。特别，全部窗非负非零、总偶阶至少四，且有一对异组窗支撑内正值区重叠时，$J(F,G)>0$。不主张 $J$ 在整个线性空间半正定。若 $F,G$ 的两组支撑分离，所有正阶 $I_k$ 和 $J$ 都消失，二阶导数恰为 $\mathfrak a(F,G)$。

$\mathfrak a$ 在多项式上按
$$
   E\iint(\nabla_x F-\nabla_y F)(\nabla_x G-\nabla_y G)d\omega
$$
计算。多项式属于该闭型域，先作光滑大值截断，按两端密度的逐边 Wick 上盖用支配收敛。具体地，对每个有限表只须控制两枚确定性窗增量乘任意固定多项式绝对值的积分，近端用两次位置差消去 $K_0$，在无穷远直接用 $K_0$ 的可积性，绝对矩同[散度稿末节](divergence.md#磁投影)。

## 两腿的全部奇性

对实光滑紧支窗 $f,g_0$，由轴对称
$$
     \int_{\mathbb R^2}\big[K(|r|)-K(\sqrt{|r|^2+t^2})\big]d^2r=a(t).
$$
先在有限圆盘以 $r\,dr$ 换元，远边界费用为 $O(t^2 K(R))$。故
$$
 \begin{aligned}
     \langle\xi(f),P_t\xi(g_0)\rangle
        &=E[\xi(f)\xi(g_0)]-a(t)\int f g_0
                             +\tfrac{t^2}{2}B(f,g_0)+o(t^2),\\
     B(f,g_0)&=\tfrac12\iint(f(x)-f(y))(g_0(x)-g_0(y))
                                          K_0(|x-y|)d^2x\,d^2y.
 \end{aligned}\tag{3}
$$
减去面积收缩后，直接交换两端平均得到两枚位置差。原核差除以 $t^2$ 在非零距离趋于 $K_0/2$，并由 $C K_0$ 上盖，按磁质量谱或径向导数估计。两差保证局部可积。因此只有二点核需要面积收缩。

## 用累积量恢复原矩

沿法向同时移动 $G$ 中全部磁点，$F$ 保持不动。将原矩写成累积量分划和。每块独立积分，因各槽窗权为乘积。二点块用 (3) 或同组恒定值。偶数至少四点的块按[碰撞稿 (1)](collision.md)是零点二次可微的偶函数。对该块互异面点，记 $I$ 和 $J'$ 为两组标号。由全体法向平移不变，
$$
       \left(\sum_{j\in J'}\partial_{n_j}\right)^2\kappa
                       =-\sum_{i\in I,j\in J'}D_{ij}\kappa .
 \tag{4}
$$
该式先在空间分离构形上求导再回到面上，所以没有法向迹的乘积问题。

展开有限个因子的乘积。取 $k$ 枚异组二点块里的 $-a(t)$，其余所有槽只取零阶。对剩余槽的分划求和恢复其原矩，故合为 $(-a(t))^k I_k/k!$，因为 $k$ 次磁窗微分把同一组跨边按 $k!$ 种顺序列出。任何带 $t^2$ 的项再乘至少一枚 $a(t)$ 或 $t^2$ 都是 $o(t^2)$。剩下二阶系数只用一个分划块的 (3) 或 (4)。

固定一对异组标号 $i,j$。若所在共同块仅有这两点，贡献为
$$
       B(f_i,g_j)\int \Phi_{ij}(Z) S(Z)\,dZ .
$$
若共同块至少有四点，(4) 中此对的全部贡献为
$$
       \iiint f_i(x)g_j(y)\Phi_{ij}(Z)
           [K_0(|x-y|)S(Z)-D_{xy}S(x,y,Z)]\,d^2x\,d^2y\,dZ.
 \tag{5}
$$
确实在分离点上对原矩的累积量分划作双法向微分，若两点分属不同块，则每个只有一次微分的块在面上因反射取零。共同块为二点的贡献是 $K_0 S(Z)$，余下由 (4) 带负号。碰撞稿给每份至少四点的导数及 (5) 本身的可积性。

另一方面 $\mathfrak a(F,G)$ 的同一对贡献为
$$
   \tfrac12\iiint
       (f_i(x)-f_i(y))(g_j(x)-g_j(y))\Phi_{ij}(Z)
                       D_{xy}S(x,y,Z)\,d^2x\,d^2y\,dZ.
$$
从上两项减去此项，只余 (2)。这里先把 $B$ 和该项的差写为两枚窗差乘可积亏损，再和 (5) 相加，交换 $x,y$ 即可，未对未消去的奇核分项积分。由此证明 (1)。

## 同一窗的相邻时间差

作为直接可查的特例，固定 $U=\xi(f)$，$f$ 非负光滑紧支非零，令 $F=U$，$G=U^3$，则
$$
   \langle U,P_t U^3\rangle
       =E U^4-3a(t)E U^2\|f\|_2^2
                 +\tfrac12 t^2\big(\mathfrak a(U,U^3)+J(U,U^3)\big)+o(t^2).
$$
$J(U,U^3)>0$。因而在所有重叠面磁测试上把二阶时间配对直接认成磁差型，会在最低混合四点处出现严格差异。这个差异在有尺度律的切线上也存在。
