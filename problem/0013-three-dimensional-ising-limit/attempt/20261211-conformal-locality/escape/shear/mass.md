# 向高质量逃出的同号能量

采用[长度截断 (1)–(5)](front.md)及[无原子的极限 (1)–(7)](limit.md)的候选前提，另用 02 [单纤维调和配对](../../../20261211-ising-c4-02-entropy/balance/spin.md#正负参数上的精确内积)、[双动量能量计算](../../../20261211-ising-c4-02-entropy/infinite/speed.md#有限中心窗先作能量代数)和[标量接触 (4)](../../../20261211-ising-c4-02-entropy/balance/mixed.md#以零动量边界值作输出)。不对切线作伸缩平均。$B=\|Z\|^2<\infty$。

对 $p,R>0$、$\sigma=\pm1$，写
$$
          U_p^\sigma=U_{\sigma Rp}=\mathscr R(\sigma Rp)\nu(\sigma Rp)Z,
         \qquad D_p^\sigma=\frac M{Rp}U_p^\sigma .
$$
$D_p^\sigma$ 为向量，$D$ 不带下标时仍指单份剪切谱。则有
$$
 \boxed{\begin{aligned}
      U_p^\sigma&\longrightarrow Z,\qquad
         \|\mathbf1_{M\le CR}D_p^\sigma\|\longrightarrow0
                                          &&(0<C<\infty),\\
      \langle D_p^+,D_r^+\rangle
          &\longrightarrow B\,\frac{16p^2r^2}{(p+r)^4}
                                          &&(p,r>0).
 \end{aligned}}                                                     \tag{1}
$$
对每个给出[异号极限 (2)](limit.md#从对角反演)的子列，$\gamma$ 在 $B>0$ 时有局部 Lipschitz 代表，满足
$$
 \boxed{\begin{aligned}
      &|\gamma(l)|\le1,\qquad
                       |\gamma(l)+l\gamma'(l)/2|\le1\quad\text{几乎处处},\\
      &\langle D_p^+,D_r^-\rangle\longrightarrow
           \frac{8B}3 p^2r^2\int_0^\infty l^3 e^{-(p+r)l}
                                  [\gamma(l)+l\gamma'(l)/2]\,dl .
 \end{aligned}}                                                     \tag{2}
$$
(1) 首行由无原子结论及[参数变化 (5)](limit.md#参数变化)，再对固定 $Z$ 用质量谱的支配收敛即可。由[单纤维配对](../../../20261211-ising-c4-02-entropy/balance/spin.md#正负参数上的精确内积)也有 $\|D_p^\sigma\|^2=2B_X(Rp)-\|U_p^\sigma\|^2\to B$。这里即使 $Z$ 不在 $M$ 的域内也适用。

## 从截断量计算能量

记
$$
 \begin{aligned}
   m&=M/R,\qquad K(p,r)=\langle L\xi_p^\sigma,L\xi_r^{\sigma'}\rangle,
                 \quad K(p,0)=2 B_X(Rp)/p^2 ,\\
   \mathscr D K
     &=p^2r^2(p\partial_p+r\partial_r)K\\
     &\quad+\frac{p^2-r^2}4\left[
        p^2(-1+r\partial_r-r^2\partial_r^2/2)
        -r^2(-1+p\partial_p-p^2\partial_p^2/2)\right]K .
 \end{aligned}
$$
$K(p,0)=\langle L^2\xi_p^\sigma,Z\rangle$ 按标量接触成立。两符号和同号使用同一算子 $\mathscr D$，在正参数上运算。准确地有
$$
 \boxed{\begin{aligned}
   pr\langle D_p^\sigma,D_r^{\sigma'}\rangle
      +\frac{p^2+r^2}2\langle U_p^\sigma,U_r^{\sigma'}\rangle
      =\frac{p^2+r^2}2[B_X(Rp)+B_X(Rr)-B]
                     -\mathscr D\Delta_{\sigma\sigma'}(p,r;R).
 \end{aligned}}                                                     \tag{3}
$$

将 $U_p^\sigma=Y_p^\sigma+W_p^\sigma$，$Y_p^\sigma=p^2 L^2\xi_p^\sigma/2$，$W_p^\sigma=W_{\sigma Rp}$。把 (3) 左侧视为对 $U_p^\sigma,U_r^{\sigma'}$ 配以 $m^2+(p^2+r^2)/2$ 的型。按 02 [双动量稿的逐条调和计算](../../../20261211-ising-c4-02-entropy/infinite/speed.md#有限中心窗先作能量代数)，两枚 $Y$ 的配对给 $p^2 r^2 K$。该计算仅用正长度的调和方程、两枚相同的长度乘子和径向速度等号，向短端去截断先在单条切线上进行。对剪切波有
$$
 \begin{aligned}
   W_r^{\sigma'}&=Z-\xi_r^{\sigma'}+r\partial_r\xi_r^{\sigma'}
                                     -r^2\partial_r^2\xi_r^{\sigma'}/2,\\
   (m^2+r^2)W_r^{\sigma'}&=r^2(Z-\xi_r^{\sigma'}+2r\partial_r\xi_r^{\sigma'}).
 \end{aligned}
$$
两式由正负行 $[W_r^{\sigma'}]_\pm=(r/(r\pm i\sigma' m))^3$ 得出。$L\xi$ 的局部参数微分取[长度和式 (3)](../../../20261211-ising-c4-02-entropy/infinite/fiber.md#两次微分)。因此两枚 $Y$ 加两种交叉项后，含 $K(p,0),K(r,0)$ 的项为
$$
          \frac{p^2+r^2}2[B_X(Rp)+B_X(Rr)] .
$$
其余为 $\mathscr D K$。由[截断稿 (4)](front.md#长度支撑和截断)，$K=2B/(p+r)^2+C_{\sigma\sigma'}-\Delta_{\sigma\sigma'}$，其中 $\mathscr D(2/(p+r)^2)=-(p^2+r^2)/2$。

最后 $\mathscr D C_{\sigma\sigma'}$ 和 $W,W$ 项逐质量相消。方便的核对方式是令 $u=i\sigma m,\ v=-i\sigma' m$，$x=p+u,\ y=r+v$。两种复核都是 $2pr/(xy(x+y)^2)$ 取实部。通分有
$$
    \mathscr D\frac{2pr}{xy(x+y)^2}
        =-\left(m^2+\frac{p^2+r^2}2\right)\frac{p^3r^3}{x^3y^3},
               \qquad u^2=v^2=-m^2 .
$$
可分 $v=u$ 和 $v=-u$ 两次代入，分别以 $x^3 y^3(x+y)^4$ 清分母，差的分子都为零。各阶参数导数在固定正紧段的无穷端至少为 $O(m^{-2})$，故可按 $D$ 积分。这给 (3)。

## 两符号的极限

对于 $K=pr f(p+r)$ 直接算得
$$
          \mathscr D K=p^3r^3\big[(p+r)f'(p+r)+2f(p+r)\big] .
$$
由[局部光滑极限](limit.md#无原子确定同号紫外核)可用于两份 $\Delta$。在 (3) 中 $B_X(Rp),B_X(Rr),\langle U_p^\sigma,U_r^{\sigma'}\rangle$ 均趋于 $B$，剩项给出 (1) 次行及异号极限
$$
    \frac{4B}3 p^2r^2\int_0^\infty
               l^3 e^{-(p+r)l}[(p+r)l-2]\,\gamma(l)\,dl .
$$
同号核对应 $\gamma=1$。因整组核正半定，对任意实指数和 $F(l)=\sum c_p e^{-pl}$，把 $p^{-2} c_p$ 作用在两份符号上，得
$$
       \left|\int_0^\infty l^3\gamma(l)
                      [-l(F^2)'(l)-2F(l)^2]\,dl\right|
                           \le 2\int_0^\infty l^3 F(l)^2\,dl .
$$
这里用了 $B>0$。同[极限稿 (7) 后](limit.md#去掉积分项)可换为任意实 $F\in C_c^\infty(0,\infty)$。这给分布 $2l^3\gamma+l^4\gamma'$ 夹在两份 $\pm2l^3$ 之间。具体对一般非负紧支光滑窗可加一枚在支撑附近等于 $\epsilon$ 的光滑平方窗，使和为紧支光滑函数的平方，再送 $\epsilon$ 到零。故该分布为局部有界密度，$\gamma$ 有所述代表。分部后即得 (2)。

即使 $\gamma=0$，同号极限核仍正半定。仅由 (1) 和 (2) 尚未排除 $B>0$。
