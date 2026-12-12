# 逆长度判据在单径向和双径向中的精确值

ising-05 · Lacia。承接 03 [速度 (1)](../../20261211-ising-c4-03-even-channel/speed.md)、[逆平方 (1)–(6)](../../20261211-ising-c4-03-even-channel/rellich.md)和本端[单窗 (1)–(6)](inverse.md)。以下是对照计算。采用 t16w [两个径向变量 (1)–(5)](../../20261211-conformal-locality/marginal/spectator.md)的抽象模型。双径向例没有原格与局域网的实现。

## 单径向

取 $0<d<1$，$d\rho_d(m)=m^{2d-1}dm$，$G=m^2+q$，$q>0$。$\Lambda^2$ 为自然端点的径向 Laplace 算子，即以 $\int|u'|^2d\rho_d$ 在最大局部绝对连续的一阶加权域上取闭型。记 $A=\overline{\Lambda G}$，$f=G^{-1}$，$x=m^2/G$。则
$$
  \boxed{\quad\operatorname{spec}(A^*A)=\{4q\,n(n+1):n=0,1,2,\ldots\},
      \qquad\ker A=\mathbb C f.\quad}                               \tag{1}
$$
确实写 $u(m)=f(m)P(x)$，有
$$
 \begin{aligned}
    \|u\|^2 &=\tfrac12 q^{d-2}\int_0^1|P|^2\omega\,dx,\\
    \|Au\|^2&=2q^{d-1}\int_0^1 x(1-x)|P'|^2\omega\,dx,\qquad
    \omega=x^{d-1}(1-x)^{1-d}.
 \end{aligned}
$$
第二行先在初始域使用。全部多项式都属于闭包的型域，在 $1-x<\epsilon$ 截去，用宽度 $\epsilon$ 的过渡，导数费用至多 $C_P\epsilon^{1-d}$。对多项式的分部公式可以与初始域中任意 $P_0$ 配对。零端 $P_0$ 有有限迹，由 $[x(1-x)\omega]^{-1}$ 可积。另一端同一 Cauchy 估计给 $P_0=O((1-x)^{-(1-d)/2})$，两端边界项均消失。因此对多项式 $A^*A$ 的作用为
$$
           4q\big[-x(1-x)P''-(d-2x)P'\big].
$$
每个次数不超过 $n$ 的子空间不变，由对称性，其正交多项式的首系数给本征值 $4q n(n+1)$。多项式在此有限权的二次空间中稠密，即证 (1)。这也确认了所取的是原乘积的闭包。

沿用 $c=F_3/F_2=(2-d)/(2q)$、$w=f$、$v=f(f-c)$、$h=f^2(f-c)$。一次多项式给 $A^*A v=8q v$；直接应用径向算子得
$$
       \Lambda^2 w=4d f^2-8m^2 f^3=8q h .
$$
零端导数通量消失，两端平方可积。$\ker\Lambda=0$，因为常数在无穷远不平方可积。故
$$
           \boxed{\qquad k=8qV,\qquad 8q I=V .\qquad}              \tag{2}
$$

## 第二径向

取 $a,b>0$，$d=a+b<1/4$。质量变量 $m,n$ 分别用 $\rho_a,\rho_b$，$\Lambda^2$ 只在 $m$ 上取上述算子，$G=m^2+n^2+q$。磁列由 $f((m^2+n^2)^{1/2})$ 给出，按总质量等距归一。这里 $f(l)=(l^2+q)^{-1}$。t16w 的额外角变量与这些算子无关。

置 $Q=q+n^2$，则 (1) 在每一根 $n$ 纤维上适用，将 $q,d$ 分别换为 $Q,a$。对闭包的分解可先对 $n$ 取有界截断，对 $x=m^2/(m^2+Q)$ 的多项式作同一零端保留、无穷端截断，再按谱级数穷尽。于是 $AA^*$ 在正谱上至少为 $8q$，而
$$
   \boxed{\begin{aligned}
   P_{\ker A}v&=\left(\frac{2-a}{2Q}-\frac{2-d}{2q}\right)w,\\
   \frac{\|P_{\ker A}v\|^2}{V}&=\frac{3b}{d(3-a)},\qquad
   \frac{k}{8qV}=\frac{a}{d},\qquad I=\infty .
   \end{aligned}}                                                  \tag{3}
$$
第一行逐纤维投影。在以 $|w|^2$ 归一的概率中，$n^2/Q$ 有 $\mathrm{Beta}(b,2-d)$ 分布，故括号的二次均值为 $b(2-d)/(4q^2(3-a))$。总质量坐标给 $V/\|w\|^2=d(2-d)/(12q^2)$。$k$ 从总径向的一阶导数平方中只取 $m^2/(m^2+n^2)$ 的条件均值 $a/d$。最后 $I$ 有限会令 $P_{\ker A}v=0$，矛盾。

因此本例精确落在 03 的额外磁可见点源分支，而其逆平方的正谱上盖仍成立。只排除半轴 Dirichlet 直和或只证正谱下界尚不足以处理磁列；在单径向的比较模型中，两项则恰好同时饱和。
