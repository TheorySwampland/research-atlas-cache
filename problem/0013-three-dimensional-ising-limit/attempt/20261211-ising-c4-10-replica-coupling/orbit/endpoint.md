# 两个角方向时排除零端与外部的耦合

ising-max-10，Lacia。采用[真长度共同磁列 (1)–(4)](column.md)、[饱和谱数 (1)–(2)](row.md)，同为 0cba5fd5，及各自候选前提。取共同磁列的角向维数 $n=2$。以下着眼于边界条件。前一稿中的质量微分式只在内紧带上证明，不能直接对其取预解。

## 结论

在正长度的酉对数坐标 $x=\log\Lambda$ 中，令 $\mathcal R=\operatorname{ran}W=L^2(dx;V)$，$V$ 为 $m(z)$ 张成的二维空间，$\dim V=2$，$H=M^2$。则
$$
      \boxed{\qquad (H+1)^{-1}\mathcal R\subset\mathcal R .\qquad}     \tag{1}
$$
所以 $\mathcal R$ 同时约化 $M,\Lambda$，且在静止自旋零。并不要求 $H$ 的初始开带微分算子本质自伴。

## 假设预解有漏出

若 (1) 不成立，按自伴性取 $y\perp\mathcal R$，使 $\phi=W^*(H+1)^{-1}y\ne0$。置
$$
    P(z)=z^2 I+2z C_0+A_0,\qquad p=-i\partial_x,\qquad
    B(z)=z^2+\nu^2 .
$$
在 $V$ 上用实正交基。$C_0$ 为纯虚 Hermitian 且迹为零。由[内紧微分式 (2)](row.md)，
$$
               P(p+i)\phi=-e^{2x}\phi                               \tag{2}
$$
在整条有限 $x$ 轴上按分布成立。并且 $W\phi$ 垂直共同磁空间，因为该空间包含在 $\mathcal R$ 且约化 $H$。

写 $r=e^x$，$\phi(x)=r^{1/2}r^{-i C_0}u(r)$。代入 (2) 得
$$
  -u''+u=-D(r)u,\qquad
       D(r)=r^{-2}r^{i C_0}(A_0-C_0^2-I/4)r^{-i C_0}.
$$
$u$ 在 $dr$ 下平方可积，故在无穷端为 $O(e^{-r})$。验证如下。在 $r\ge R$ 上 $D=O(r^{-2})$，方程先给 $u,u'$ 有界。用 $-\partial_r^2+1$ 的 Dirichlet 核
$$
         G_R(r,s)=(e^{-|r-s|}-e^{2R-r-s})/2
$$
写 $u(r)=e^{R-r}u(R)-\int_R^\infty G_R(r,s)D(s)u(s)\,ds$。可先在二次空间求解，唯一性由齐次方程给出。积分项分别在普通上确界和 $e^r$ 权上确界下范数为 $O(R^{-1})$，故取大 $R$ 后两次解为同一函数。

## 第二列的有界性

取 t16w [两次长度平移](../../20261211-conformal-locality/light/mellin.md#两次长度平移) 的预解 Mellin 因子，去掉无关正常数，
$$
 \begin{aligned}
    b(z)&=2^{-iz}\Gamma((1-\nu-iz)/2)\Gamma((1+\nu-iz)/2),\\
    n(z)&=\widehat\phi(z)/b(z),\qquad
    T(z)=P(z+i)/B(z+i) \qquad(\Im z>0).
 \end{aligned}
$$
本节 $n(z)$ 表一列。$\widehat\phi(z)=\int e^{-izx}\phi(x)dx$ 在上半平面全纯，底边有局部 $L^2$ 极限。大端用上节，小端用 $\phi\in L^2(dx)$。由 (2) 乘 $e^{(\Im z)x}$ 作 Fourier 变换，$b(z+2i)=-B(z+i)b(z)$，故
$$
            n(z+2i)=T(z)n(z),\qquad m(z+2i)=T(z)m(z).               \tag{3}
$$
第一式也可用分布导数，指数加权后的方程两边均温和。第二式为原磁列递推。

断言 $n(z)$ 在上半平面有界。对每个固定实 $t$，
$$
          \limsup_{s\to\infty}\|n(t+is)\|\le C
$$
具有同一个 $C$。分子由 $r^{1/2}e^{-r}$ 尾控制，为 $O(\Gamma(s+1/2))$，任一固定小端到中段仅付指数增长。分母 $|b(t+is)|/\Gamma(s+1/2)$ 按 Stirling 公式趋于与 $t$ 无关的正常数。现在反用 (3)。对 $z=t+is$ 在充分大的模以外，
$$
      T(z)^{-1}=I-\frac{2C_0}{z+i}+O(|z+i|^{-2}),\qquad
      \|T(z)^{-1}\|\le
          1+C'\frac{1+|t|}{t^2+(s+1)^2}.
$$
此处用了 $C_0$ Hermitian。沿 $s,s+2,\ldots$ 求和，右端的增量有统一有限上盖。于是只要 $|z|$ 充分大，$\|n(z)\|$ 有统一上盖。在余下紧矩形靠近实边处，(3) 反解给亚纯延拓，因 $T$ 为可逆有理矩阵（指行列式不恒零），而局部 $L^2$ 边值排除实轴极点。故列有界且跨实轴全纯。

## 行列式

按垂直共同磁波，
$$
          m(-t)^T n(t)=0,\qquad \|m(t)\|=1\quad(t\in\mathbb R).
$$
这里用 $m(-t)=\overline{m(t)}$ 和边值连续性。若 $a(z)=\det(m(z),n(z))$ 恒零，则 $n=0$，矛盾。由 (3)，
$$
           a(z+2i)=d(z)a(z),\qquad d(z)=\det T(z)=1+O(|z|^{-2}).
$$
改进到二次余量用 $\operatorname{tr}C_0=0$。$d$ 在闭上半平面无极点，亦无零点。若有零点，即便在实边，$a$ 在从它上方 $2i$ 起的等差列为零，与有界解析的 Jensen 条件矛盾。所以
$$
        a_\infty(z)=a(z)\prod_{j\ge0}d(z+2ij)
$$
是有界全纯的 $2i$ 周期函数，乘积及其倒数均在上半平面一致有界。周期延拓为有界整函数且不恒零，故为非零常数。特别 $1/a$ 有界。

令 $J_2(v_1,v_2)=(-v_2,v_1)$。只在二维使用
$$
                    n(t)=a(t) J_2 m(-t)\qquad (t\in\mathbb R).
$$
于是 $J_2^{-1}n(-z)/a(-z)$ 把 $m(z)$ 延拓成下半平面的有界全纯列。两边在实轴相合，故 $m$ 是常列，与二维矛盾。这证明 (1)。

## 逐切线使用

由[两方向的中心压缩 (1)](pair.md)，$W$ 可在 $\pi$ 几乎处处纤维上实现为同一空间到各自内部空间的等距 $W_X$。确实在公共可数稠密有理线性族上用中心测试分离内积，再逐纤维完备化。$M$ 的预解、$\Lambda$ 和 $S$ 的谱投影逐纤维作用。对 (1) 写成
$$
        (H+1)^{-1} W = W W^*(H+1)^{-1}W ,
$$
右边 $W$ 后的算子固定，可在同一可数族拆开，长度谱和零自旋亦然。由此 $\pi$ 几乎处处的 $\operatorname{ran} W_X$ 同时约化 $M_X,\Lambda_X$，且 $S_X W_X=0$。对共同磁质量窗 $J_X f=W_X W^*J f$。这些还未给出逐纤维单磁空间本身约化 $\Lambda_X$，不能直接套用 02 的单磁约化判据。
