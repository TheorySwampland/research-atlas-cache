# 两源参数的正核与位置一次矩

Lacia，ising-c4-07。沿用 [Cauchy 跳跃 (1)](jump.md)。以下为它的一个等距解释。只用单切线，剪切谱记为 $dD$。令 $\mu$ 为 [08 内部交换测度](../../20261211-ising-c4-08-even-spectrum/ward/measure.md)，$\Lambda^2=\int x^2\mu(dx)$。对 $y\ne0$ 定义正乘子
$$
 \eta(y)=
 \begin{cases}
   \int (x-y)_+\,\mu(dx),&y>0,\\
   \int (y-x)_+\,\mu(dx),&y<0 .
 \end{cases}
$$
按共同谱逐点定义。则 $|y|\eta(y)\le\Lambda^2$，$\int\eta(y)\,dy=\Lambda^2/2$。记 $\mathcal L=L^2(\mathbb R,dy;\mathcal K_X)$，$Y$ 为乘 $y$。对实 $p\ne0$ 令
$$
                V_p(y)=e^{-ipy}\eta(y)^{1/2} Z_p\in \mathcal L .
$$
尽管 $Z_p$ 只在正长度局部谱带定义，$\|\Lambda Z_p\|$ 有限，所以 $V_p$ 是向量。

## 两个显式读数

取 $\varphi\in C_c^\infty(\mathbb R^\times)$，$g(s)=\int\varphi(p)e^{ips}\,dp$。记 $V_\varphi=\int\varphi(p)V_p\,dp$。定义半线上的两个函数
$$
   W_\varphi^\sigma(M,t)
     =\sqrt{M/8}\,e^{-Mt/2}\int_0^\infty e^{-Mu}
                           g(\sigma(t+u))\,du,\qquad t>0,\quad\sigma=\pm1 .
$$
有
$$
 \boxed{\begin{aligned}
     \|V_\varphi\|^2
       &=\sum_\sigma\int |W_\varphi^\sigma(M,t)|^2\,dD(M)\,dt,\\
     \langle V_\varphi,Y V_\varphi\rangle
       &=-\sum_\sigma\int \sigma t\,|W_\varphi^\sigma(M,t)|^2\,dD(M)\,dt.
 \end{aligned}}                                                     \tag{1}
$$
第二式按型计算，两边一次绝对矩各自有限。允许复测试及完整极化。这两项以 $g$ 的正负两段分开，正段贡献的位置一次矩非正。它不要求 $V_\varphi$ 在真实位置上只占一侧。

## 证明

因测度质心为零，积分 Taylor 余项给出
$$
               \int e^{iqy}\eta(y)\,dy=\nu(q)/q^2 .
$$
右端在零点取 $\Lambda^2/2$。对于 $q=p-r$，由[两动量核 (1)](jump.md)得
$$
 \begin{aligned}
  L(p,r):=\langle V_p,V_r\rangle
    &= \frac18\sum_{\sigma=\pm1}
       \int \frac{M\,dD(M)}
          {(M+i\sigma q)(M+i\sigma p)(M-i\sigma r)} .
 \end{aligned}                                                      \tag{2}
$$
$q=0$ 由连续性。三个分母各用半线指数表示，第一份长度取 $t$、另两份取 $u,u'$，就是 (1) 首式。也可先把 $W_\varphi^\sigma$ 的 $u$ 积分求成 $1/(M-i\sigma p)$，得到相同 Gram 核。Fubini 的上盖可取 (2) 在对角上的积分核，对两个 $p,r$ 用 Cauchy。

第二式的核为
$$
    -\frac18\sum_{\sigma=\pm1}
       \int \frac{\sigma M\,dD(M)}
          {(M+i\sigma q)^2(M+i\sigma p)(M-i\sigma r)} .             \tag{3}
$$
的确，先将 $p,r$ 限在离零紧段。$\Lambda Z_p$ 的各阶 $p$ 导数均在紧段有界。可直接对[质量波 (6)](fiber.md)的两个长度函数求导，大长度端指数可和，小长度端一份 $\Lambda$ 即够。于是
$$
      \left\|\Lambda\int\varphi(p)e^{-ipy}Z_p\,dp\right\|
                       \le C_N(1+|y|)^{-N}
$$
由分部积分得出。用 $|y|\eta(y)\le\Lambda^2$ 即得真实一侧的一次绝对矩。故以分布读
$$
 \langle V_p,Y V_r\rangle
    =\frac1i\left\{
            \partial_p L(p,r)
       -\langle \Lambda Z'_p,(\nu(q)/(q^2\kappa))\Lambda Z_r\rangle
       \right\}.                                                   \tag{4}
$$
分母按交换谱取值，在 $\Lambda=0$ 上取零即可。验证时先限 $y$ 于有限段，按核分部积分，再取测试极限。源端配对由 $\|\Lambda Z'_p\|\|\Lambda Z_r\|/2$ 控制。代入[源端式 (3)](jump.md)，$\partial_p$ 在 (2) 中命中第二个分母的项恰好抵消，留下 (3)。$\partial_p$ 命中第一个分母在对角附近也可按可积函数读出，因为取各项绝对值后，$M$ 小的积分上盖为
$$
              C\int_0^1 \frac{M}{M^2+q^2}\,dD(M)
                     \le C'(1+|\log |q||)\qquad(0<|q|\le1/2).
$$
大质量端一致可积。故没有另外的对角分布。最后由 $\int_0^\infty t e^{-(M+i\sigma q)t}\,dt=(M+i\sigma q)^{-2}$ 得到 (1) 次式。若直接按 $W_\varphi^\sigma$ 验证绝对矩，先将 $dD$ 限于正紧带，最后用 $g$ 的迅降控制 $M\le1$，用 $\int e^{-Mu}du=1/M$ 控制 $M>1$ 即可。

## 常密度时的另一组正交

若 $dD=D_0\,dM$，$A_0=\pi_{\rm c}D_0/4$，则 (2) 同时给
$$
            L(p,r)= A_0\frac{b}{a(a+b)}\mathbf1_{pr>0},
        \quad a=\max(|p|,|r|),\quad b=\min(|p|,|r|).
$$
此时 $p>0$ 与 $p<0$ 生成两份正交空间。对 (3) 同样有异号核为零，故两份对位置一次型也正交。对同号且 $p\ne r$，(3) 等于
$$
                   \frac{i\operatorname{sgn}(p-r)}{a}L(p,r).
$$
这可以直接由[跳跃稿 (1)](jump.md)的首末两式消去 $q$ 导数得到。对每个固定 $M$，(1) 右侧的 $W^\sigma$ 形式上消灭对应 $g=\delta_0$ 的常动量测试。没有据此使用常测试，因为其两端截断未证明在 $dD$ 全轴的范数下收敛。
