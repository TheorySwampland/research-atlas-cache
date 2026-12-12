# 首谱恒定时的整张复圆盘

使用[径向单频 (3)、(5)](../lacunary/frequency.md)、07 [两半径互测 (1)][profile]及 t16v [紧预解和统一隙 (1)、(3)][compact]的候选输入。固定一条实际切线，$A=D^*D$，$Q=D^*|y|^2D$，$B_r=rA+Q/r$，$B=B_1$，共同最大型域，去掉常数。此页**增加假设**
$$
                     \lambda_r=d\qquad(0<r<\infty) .
$$
例如 10 [同半径检验 (1)][tangent]若成立则有此条件。此处只用首谱恒定，不输入二点幂或相同半径的平移内积。设 $v_r$ 为递增方向的单位首态，记
$$
    x=\frac{r-1}{r+1},\qquad
    f_x=(B+d)^{1/2}v_r,\qquad
    \mathcal K=\overline{\operatorname{span}}\{f_x:-1<x<1\}.
$$
复内积对第二槽线性。

## 实半径生成一个收缩

在 $\mathcal K$ 上有唯一有界算子 $L$ 满足
$$
 \boxed{\begin{aligned}
      L f_x&=x f_x,\\
      I-L^*L&=2d\,P_{\mathcal K}(B+d)^{-1}|_{\mathcal K},\\
      \dim\ker(L-z)&=1,\qquad\operatorname{Ran}(L-z)=\mathcal K
                              \qquad (|z|<1).
 \end{aligned}}                                                     \tag{1}
$$
特别 $L$ 是收缩，两份缺陷 $I-L^*L,I-LL^*$ 都紧。对任意 $|z|<1$，这条一维核线局部有无零的全纯向量 $f(z)$，在实数处给出原首态的方向。

首先按[互测 (1)][profile]，$y=(s-1)/(s+1)$ 时
$$
 \begin{aligned}
     \langle Dv_r,Dv_s\rangle
             &=\frac d{r+s}\langle v_r,v_s\rangle,\\
     \langle |\,\cdot\,| Dv_r,|\,\cdot\,| Dv_s\rangle
             &=\frac{d r s}{r+s}\langle v_r,v_s\rangle,\\
     (1-xy)\langle f_x,f_y\rangle
             &=2d\langle v_r,v_s\rangle .
 \end{aligned}                                                       \tag{2}
$$
对角由连续性。第三式对有限线性组合给
$\|\sum c_i x_i f_{x_i}\|^2=\|\sum c_i f_{x_i}\|^2-2d\|\sum c_i v_{r_i}\|^2$，故 $L$ 良定义且有前两式。缺陷紧由 $B$ 的紧预解。核由非真空谱底的单重性恰为 $\mathbb C f_0$。在其正交补上 $L$ 有正下盖，由 $B$ 的下一隙。其像包含全部 $f_x$、$x\ne0$，故既稠密又闭，$L$ 满射。于是 $I-LL^*$ 也紧，可用 $L$ 的极分解在核补空间与全像之间作酉共轭。

对每个 $|z|<1$，像仍稠密，因为 $f_x$ 除至多一个实参数外都在像中。如在 $\ker(L-z)$ 的补空间上没有正下盖，取单位列 $u_n$ 使 $(L-z)u_n\to0$。任一弱聚点同时在核与核补，故弱趋零。由 $I-L^*L$ 紧，$\|Lu_n\|\to1$，与 $|z|<1$ 矛盾。因此仍满射。核有限维用其中若有正交单位列的同一论证。核维局部不变，确实在一点 $z_0$ 的核补上，$L-z$ 到全空间在附近仍有有界逆 $R_z$，随 $z$ 全纯。邻点核恰为
$$
       \{\,h+(z-z_0)R_z h:h\in\ker(L-z_0)\,\}.
$$
由单位盘连通得 (1)。

## 复半径的精确能量

取右半平面 $\zeta$，$z=(\zeta-1)/(\zeta+1)$。令 $w_\zeta=(B+d)^{-1/2} f(z)$。于是有
$$
 \boxed{\begin{aligned}
     (Q+\zeta^2 A)w_\zeta &=d\zeta\, w_\zeta
                              &&\text{在共同型域的对偶中},\\
     \|D w_\zeta\|^2&=\frac{d}{2\Re\zeta}\|w_\zeta\|^2,\qquad
     \||\,\cdot\,|D w_\zeta\|^2=|\zeta|^2\|D w_\zeta\|^2 .
 \end{aligned}}                                                     \tag{3}
$$
第一式对正实半径成立，左减右局部全纯，在重叠区只乘无零全纯函数，故沿盘内任意路径延拓。对 $w_\zeta$ 自配，取虚部、实部依次得到次行，实轴用连续性。也可将 (2) 的两份配对直接延拓，第一槽的半径取共轭。上述构造只给**在 $\mathcal K$ 内选定的延拓方向**，不预设非实参数下整个型方程的解空间一维。

另有从零点出发的无穷递推。置
$$
       S=(B-d)(B+d)^{-1},\qquad
       T=(B+d)^{-1/2}(A-Q)(B+d)^{-1/2}.
$$
$T$ 按型有界。对 $f(z)$ 的局部级数 $f(z)=\sum_{n\ge0}z^n f_n$，由 (3)
$$
    (S+2zT+z^2 I)f(z)=0,\quad
    S f_n+2T f_{n-1}+f_{n-2}=0,\quad L f_n=f_{n-1}
                                                                    \tag{4}
$$
其中负下标取零。$f_n$ 线性无关且张满 $\mathcal K$，前者逐次作用 $L$，后者由正交向量的配对全纯延拓。对 $\mathcal K$ 压缩还得到
$$
             P_{\mathcal K}T|_{\mathcal K}=-(L+L^*)/2 .
$$
确实 $P_{\mathcal K}S|_{\mathcal K}=L^*L$，将其代入第一式，再用 $Lf(z)=zf(z)$ 和稠密性。因而 (4) 压缩到这条支路就是 $(L^*-z)(L-z)f(z)=0$。这里的第一因子用 $z$，仅在实参数为第二因子的伴随。

## 尚缺的约束

由 (2)，同中心的目标夹角 $(2\sqrt{rs}/(r+s))^d$ 等价于归一后的 $f_x,f_y$ 内积为
$$
               \left(\frac{\sqrt{(1-x^2)(1-y^2)}}{1-xy}\right)^{d+1}.
                                                                    \tag{5}
$$
这是比收缩性更强的条件。单独指定 (1) 的紧缺陷和一维核，不足以得到该幂。比如在 $\ell^2(\mathbb N_0)$，令 $L e_0=0,\ L e_n=\sqrt{n/(n+c)}\,e_{n-1}$，$c>0$。其 $z$ 本征列的未归一内积为 $(1-\bar z w)^{-c-1}$，由二项级数直接计算。取 $B=d(1+L^*L)/(1-L^*L)$ 就有 (1) 的全部抽象代数性质，却可任取 $c$。该算例不带磁模型的水平平移和位置梯度。即使得到 (5)，[零时刻 (7)][static]还需要异中心的信息，不能从这里直接宣称尺度律。

[profile]: ../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md
[compact]: ../../20261211-tangent-uniqueness/harnack/rotation/count.md
[tangent]: ../../20261211-ising-c4-10-replica-coupling/orbit/tangent.md
[static]: ../../20261211-ising-c4-10-replica-coupling/orbit/static.md
