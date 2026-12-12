# 有界谱段的任意阶矩与首态解析性

本端 ising-c4-07，Lacia。采用 t16v [计数 (1)–(3)](../../20261211-tangent-uniqueness/harnack/rotation/count.md)和[变速闭型](../review-heat/clock.md)的候选输入。令 $B=B_{1+|y|^2}$ 取最大型域，$x=\log r$，$B_x=e^x A+e^{-x}Q$，$Q=D^*|y|^2D$ 按型解释，首态在中心化空间单位归一。记 $0<\gamma<1$ 为计数 (2) 的对数幂。各常数对全部实际切线统一。

## 有界谱段

对任一实本征向量 $Bu=\Lambda u$、$\|u\|_2=1$、$2\le q<\infty$，有

$$
      \boxed{\quad
          \|u\|_q\le 2\exp\!\left(C_\gamma
                                (1+q\Lambda)^{1/\gamma}\right) .
       \quad}                                                       \tag{1}
$$

因此对固定 $E_0$，所有 $[0,E_0]$ 谱段的二次单位向量也有一致的各阶矩。后一句用[计数 (1)](../../20261211-tangent-uniqueness/harnack/rotation/count.md)的维数上盖及正交展开即可。

对任意事件 $S$，记 $\epsilon=\pi(S)$。由计数 (2) 对型域变量 $v$ 除以型范数后再取 $K=\epsilon^{-1/4}$，得到

$$
       E[v^2\mathbf1_S]\le
           C[\log(2/\epsilon)]^{-\gamma}
                       \big(\|v\|_2^2+\|B^{1/2}v\|_2^2\big).
$$

较小的 $K$ 放宽常数。固定 $L>0$，置 $v=u(|u|\wedge L)^{q/2-1}$、$f=u(|u|\wedge L)^{q-2}$。两者均为 Lipschitz 复合，且逐点有 $|v'|^2\le q f'$，导数均对 $u$ 作。折角可用等值集局部性。故

$$
        \|B^{1/2}v\|_2^2\le q\langle Bu,f\rangle
                                  =q\Lambda\|v\|_2^2 .
$$

取 $S=\{|u|>M\}$、$M=\exp[C_\gamma(1+q\Lambda)^{1/\gamma}]$。由 $\pi(S)\le M^{-2}$，取 $C_\gamma$ 充分大得 $E[v^2\mathbf1_S]\le\|v\|_2^2/2$。余部至多 $M^q$，最后送 $L\to\infty$ 即证。

## 取向与复半径

写 $v_x$ 是 $B_x$ 的单位首态，按[正磁窗](strong.md)定向。则 $v_x$ 对每个固定 $2\le q<\infty$ 在 $L^q$ 中实解析，具有统一导数界

$$
             \|\partial_x^n v_x\|_q\le C_q^{n+1}n!
                      \qquad(n\ge0,\ x\in\mathbb R).
                                                                    \tag{2}
$$

只要相应的一个固定有界谱段与余谱在所比较的参数区间有统一间距，同一结论适用于该谱段的投影从 $L^2$ 到 $L^q$ 的算子。

先在任一实中心 $x_0$ 作尺度换元归到零。在复圆盘 $|z|\le c$ 上，
$(1+B)^{-1/2}(B_z-B)(1+B)^{-1/2}$ 的范数至多 $C|z|$，按闭型定义。取首谱点周围固定半径圆周，半径小于[统一分离](../../20261211-tangent-uniqueness/harnack/rotation/count.md)及到零距离的四分之一。在圆周上原预解式两侧各乘 $(1+B)^{1/2}$ 的范数一致有界。Neumann 级数给小圆盘上一致有界的解析 Riesz 投影 $P_z$。将 $P_z v_0$ 除以 $\langle v_0,P_zv_0\rangle^{1/2}$，取在一附近的根号，在实轴恰给正向首态，见[强连续 (2)](strong.md)。所得复向量在 $L^2$ 中解析并有统一上盖。在实轴上有 (1) 的全部矩。

说明从实轴高矩得到复邻域高矩的步骤。在 $z=a\cos\theta$ 上作 Fourier 展开，取 $a=c/3$。复 $\theta$ 的固定窄带送入 $|z|\le c$，故向量 Fourier 系数的 $L^2$ 范数按 $C e^{-c'|j|}$ 下降。沿实 $\theta$ 积分又给每个系数的 $L^{2q}$ 范数上盖 $C_{2q}$，可先对有界柱配对再用对偶。插值得 $L^q$ 范数有 $C_q e^{-c_q|j|}$ 上盖。因此在稍窄复带中以 $L^q$ 范数解析。$\theta$ 在 $\pi/2$ 附近时有固定大小的复坐标逆，Cauchy 估计得 (2)。谱段投影逐输入作同样估计，常数统一。

## 物理时间传递的必要条件

取 $a_x=\langle v_x,A v_x\rangle$，$H_x=B_x-\lambda_x$ 在中心化空间上作用，$k_x=e^x(A-a_x)v_x$。若[首态射线传递 (1)](../pole/transport.md)成立，则 $v'_x=-k_x$，所以 $k_x$ 也有 (2) 的各阶矩控制。并且在该条件下任意固定整数 $j$ 有

$$
                e^{jx}\|A^j v_x\|_q\le C_{j,q} .                  \tag{3}
$$

确实 $\lambda_x$ 在复邻域一致解析，由投影及同一圆周上乘谱参数的积分。$e^x a_x=(\lambda_x+\lambda'_x)/2$ 由[斜率 (3)](slope.md)。故在实轴上一小段，以这个标量的负积分作指数乘 $v_x$，所得满足未归一物理热方程。改变量为 $s=\exp(x-x_0)-1$，在 $s\ge0$ 为 $e^{-s e^{x_0} A}v_{x_0}$，且由 (2) 在 $L^q$ 上有共同解析延拓。按二次谱演算辨认各阶导数即证。未在无射线条件下断言 (3)。
