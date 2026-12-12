# 锥内纵向矩与宏观辐射

Lacia，ising-c4-07。采用[宏观应力 (1)–(4)](macro.md)及其上游、[内部质量型的传播 (1)](../reverse/dissipation.md#结论)。记 $P=(P^0,\mathbf P)$ 为物理平移的正能量动量，$\mathfrak p^\alpha=\langle\psi,P^\alpha\psi\rangle$。仍取 $u=u_n,\ v=v_n$，相应分量 $\mathfrak p^u=\langle b_n\rangle,\ \mathfrak p^v=\langle a_n\rangle$。令 $S_+$ 为一份宏观极限 $S$ 在未来 $t>0$ 的限制，向过去补零。

## 结论

在分布意义下 $\partial_\alpha S_+^{\alpha\beta}=\mathfrak p^\beta\delta_0$。对 $dn$ 几乎处处的轴以及 $u>0$，
$$
 \boxed{\begin{aligned}
        (u_n)_*S_+^{uu}&=\mathfrak p^u\,du,\\
        (u_n)_*(v_n S_+^{uu})&=u\,\mathfrak p^v\,du,\\
        2u^2\mathfrak p^v\,du-(u_n)_*(y_n^2 S_+^{uu})
                 &=(u_n)_*((t^2-|\mathbf x|^2)S_+^{uu})\ge0 .
 \end{aligned}}                                                     \tag{1}
$$
上式各项虽用固定轴书写，证明**先对轴作光滑积分**。若末行的差对几乎每个轴恒为零，则存在圆周上的有限正测度 $\gamma_\psi$ 使
$$
 \boxed{\qquad
   S_+^{\alpha\beta}(F)=
      \int_{S^1}\!\int_0^\infty
          l_\omega^\alpha l_\omega^\beta F(t,t\omega)\,dt\,
                     d\gamma_\psi(\omega),\qquad l_\omega=(1,\omega).
       \qquad}                                                       \tag{2}
$$
它的总量是 $\mathfrak p^0$，空间一阶矩是 $\boldsymbol{\mathfrak p}$。判据是全部二阶位置矩已传给宏观应力；仅由有限尺度的无截断二阶矩极限不能直接代入。

## 去掉锥顶

由宏观稿的锥支撑、守恒及 $|t|\le L$ 中 $O_\psi(L)$ 的总变差，$\partial_\alpha S_+^{\alpha\beta}$ 支在原点，且必为 $p^\beta\delta_0$。确实若测试在原点为零，先乘半径 $\epsilon$ 的光滑截断，所得一阶导数一致有界，应用分布的导数定义得 $O_\psi(\epsilon)$。下文再识别 $p$。

令 $\varphi$ 在 $[0,\infty)$ 光滑紧支，可在零点非零，$G(u)=\int_u^\infty\varphi(s)ds$。两者在负轴以保留 $G'=-\varphi$ 于所用区间的方式光滑延拓并截断。$\chi$ 光滑紧支，在零附近恒一。给未来锥上的分布测试 $G(u)\chi(v/L)$，可再乘一个紧截断，不改锥上各值及导数。因 $0\le y^2\le2uv$，$u,v$ 的紧段使锥上其它坐标有界。由散度式
$$
   \int \varphi(u)\chi(v/L)\,dS_+^{u\beta}
      = p^\beta \int_0^\infty\varphi
         + L^{-1}\int G(u)\chi'(v/L)\,dS_+^{v\beta}.               \tag{3}
$$
$\beta$ 可为 $u,v$ 或固定坐标。余项对角度可绝对估计。锥上 $u\le C$、$v\asymp L$ 时 $t\asymp L$，$|\mathbf x|\asymp L$，且 $t-n\cdot\mathbf x\le C'$。故对固定时空点，满足条件的轴只占 $O(L^{-1/2})$ 的角宽。以 $O_\psi(L)$ 的总变差得到余项的 $L^1(dn)$ 范数 $O_\psi(L^{-1/2})$。特别 (3) 对 $\beta=u$ 给 (1) 首行，暂以 $p$ 代 $\mathfrak p$，用非负 $\varphi$ 及单调截断即可。

在 $\beta=u$ 的散度式再以 $vG(u)\chi(v/L)$ 测试，原点项为零，得
$$
       \int v\varphi(u)\chi(v/L)dS_+^{uu}
               =\int G(u)\big(\chi(v/L)+(v/L)\chi'(v/L)\big)dS_+^{vu}.
$$
右边直接用 (3) 取 $\beta=v$，将 $\varphi$ 换成 $G$，$\chi$ 换成 $\chi(q)+q\chi'(q)$。所以在角平均后它趋向
$p^v\int_0^\infty G=p^v\int_0^\infty u\varphi(u)du$。左边用非负测试和非负单调截断，得 (1) 第二行。全过程没有给 $S_+^{uv}$ 取正号，也不需要它在整条光线上有绝对可积性。两行可同取可数紧段和稠密测试再用正性，故有共同满测轴集。

## 确定锥顶向量

对 $u>0$ 用[宏观稿 (1)](macro.md#结论)测 $h(n,u,y)=\chi_0(n,u)\chi(y/B)$，$\chi$ 在零附近为一，非负，模不超过一。光面上的 $B\to\infty$ 可对 $R\ge1$ 一致地去掉，逐固定 $n,u$ 说明如下。

在适配标架 $2a b=k^2+M^2$，$Y=i\partial_k$。用正能量图稠密的外波，$b$ 在正紧段上，$k$ 紧支光滑，内波 $w\in\operatorname{Dom}M\cap\operatorname{Dom}\Lambda$；$b=0$ 处光面读数本来为零。此类波的图稠密性可用[联络稿的交域核](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#对数长度上的闭型)。横坐标二次读数在平移后等于
$$
       b(Y/R+u k/b)^2
            +\frac b{R^2} e^{iR u M^2/(2b)}
                              \kappa e^{-iR u M^2/(2b)}.            \tag{4}
$$
这里按型读。由内部传播
$\|\Lambda e^{-is M^2/2}w\|\le\|\Lambda w\|+|s|\|M w\|$，(4) 的期望在 $R\ge1$ 有界，故去窗误差 $O(B^{-2})$。对一般 $\psi$ 先用 $0\le H_g\le b$（$0\le g\le1$）以能量图逼近，上盖与 $R,B$ 无关。对 $n,u$ 用支配收敛，因 $\langle b_n\rangle\le\sqrt2\langle P^0\rangle$。同一论证也可先取误差的上极限再用反向 Fatou。过去锥对 $u>0$ 无贡献，右端按单调收敛恢复 (3) 的首份边际。因此 $p^u=\mathfrak p^u$ 几乎处处，因两者是关于 $n$ 的零次及一次谐波，得 $p=\mathfrak p$。用 $2uv-y^2=t^2-|\mathbf x|^2$ 即得 (1) 末式。

## 在等号下消去锥内和切向压力

若末行的差为零，则对每个内锥紧片 $S^{uu}=0$ 于几乎每个轴。以紧支连续测试的可数表及角度连续性，得所有零向平方都在开未来锥消失。故 $S$ 在内部为一份标量分布乘度规逆矩阵。散度为零使该分布为常数，锥内体积增长为三次，总变差上盖只为一次，因此常数零。

在锥面去掉原点，设 $s=t-|\mathbf x|$，$\omega=\mathbf x/|\mathbf x|$，$e=(0,\omega^\perp)$。以 $s$ 乘任意向量测试作散度，得 $S(ds,\cdot)=0$。故可写
$$
                S=\alpha l_\omega\otimes l_\omega
                       +\beta(l_\omega\otimes e+e\otimes l_\omega)
                       +\gamma e\otimes e
$$
其中系数为局部有限测度。再用测试 $F\,ds$ 作散度，$\partial F$ 的部分已经为零，Hessian 给 $-\gamma/|\mathbf x|$，所以 $\gamma=0$。因零向及类时平方非负，$\alpha\ge0$ 且 $\beta=0$。具体以总变差和为底测度，在可数稠密恒定类时协向量上取共同满测集。在任一点，未来类时协向量的 $w(e)/w(l_\omega)$ 可以是任意实数，补以足够大的另一零向分量即可。故 $\alpha+2c\beta\ge0$ 对一切实 $c$ 成立，给上述结论。

最后时间分量的守恒给
$\int (d/dt)F(t,t\omega)\,d\alpha(t,\omega)=0$，故 $\alpha$ 是 $dt$ 乘圆周有限正测度，原点无原子。回到锥顶散度即给 (2) 的总量和一阶矩。反向由 (2) 当然有 (1) 的等号。特别地，若外波空间旋转不变，$\gamma_\psi$ 只能是总能量乘圆周概率。
