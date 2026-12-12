# 三维重叠谱的单调性

使用[重叠谱稿](rigidity.md)的记号，$s(r)$ 为一枚径向二点切线的谱密度，$r=|k|$ 为欧氏模，$b=s*s$，卷积用 $d_*k=(2\pi)^{-3}d^3k$。对正函数 $f$ 写 $a_f(r)=-d\log f(r)/d\log r$。假设 $s$ 是 $r^2$ 的 Stieltjes 函数，满足该稿的双侧尺度界。这由径向性与[单坐标谱表示](../../20261211-critical-magnetic-path/paper/energy.tex)得到，先固定横频，再取横频趋零的 Stieltjes 极限。以下不假设幂律、自相似性或[单站预测读数](offset.md)的收敛。

**定理。** 在三维，
$$
      0<a_b(r)\le \tfrac12 a_s(r)\le1 .
$$
中间不等式在任一 $r>0$ 取等就要求 $s(r)$ 在所有半径上正比于 $r^{-2}$。特别地，
$$
 \frac{b(r)^2}{s(r)}\ \text{非减},\qquad
 \frac{b(r)}{s(r)}\ \text{严格递增},\qquad
 \frac12 a_s(r)\le \frac{d\log (b(r)/s(r))}{d\log r}\le a_s(r).    \tag{1}
$$

## 两种倾斜

无穷远衰减使 Stieltjes 表示没有常数项。以质量变量 $m\ge0$ 表示，
$$
 s(r)=\int\frac{\mu(dm)}{r^2+m^2},\qquad
 b(r)=\frac{1}{4\pi r}\iint\arctan\frac{r}{m+n}\,\mu(dm)\mu(dn).       \tag{2}
$$
第二式来自三维两条 Yukawa 腿的卷积。对 $m,n>0$，两条腿在空间的逆变换分别为 $e^{-m|x|}/(4\pi|x|)$ 和 $e^{-n|x|}/(4\pi|x|)$，可用径向积分验证。积的径向 Fourier 积分用 $\int_0^\infty e^{-at}\sin(rt)\,dt/t=\arctan(r/a)$，对 $r$ 求导即可核查。允许零质量时在卷积中用单调收敛。所有混合由非负性及 $b(r)$ 有限保证，后者由[谱界 (3)](rigidity.md)和 $2p_0>3$ 得出。

固定半径 $r$，把 $\mu$ 用 $m\mapsto m/r$ 推前为 $\nu$，用 $x,y$ 记两枚推前变量。置
$$
 w(z)=\arctan(1/z),\quad w(0)=\pi/2,\qquad
 p(x)=\frac{x^2}{1+x^2},\qquad
 l(z)=\frac{z}{(1+z^2)w(z)}.
$$
有 $p(z)\le l(z)<1$，且 $z>0$ 时首式严格。这来自 $z/(1+z^2)<w(z)<1/z$。取概率权
$$
 P(dx)\ \propto\ \frac{\nu(dx)}{1+x^2},\qquad
 Q(dx,dy)\ \propto\ w(x+y)\nu(dx)\nu(dy).
$$
先在 (2) 上求导再代入这些变量，得
$$
         a_s=2(1-E_P p(x)),\qquad a_b=1-E_Q l(x+y).
$$
逐个核的对数导数有界，所以可在固定 $r$ 的邻域内对积分求导。只须证明 $E_Q l(x+y)\ge E_P p(x)$。

## 固定第二条腿

固定 $y\ge0$，记 $H(x)=(1+x^2)w(x+y)$，则 $Q$ 在给定 $y$ 下的第一腿分布正比于 $H(x)P(dx)$。先证明对任意 $0\le x\le z$，
$$
            H(x)p(z)\le H(z)l(z+y).                                \tag{3}
$$
事实上 $H$ 凸。写 $c=x+y$，直接求导并用 $w(c)\ge c/(1+c^2)$ 得
$$
   (1+c^2)^2 H''(x)/2
    =(1+c^2)^2 w(c)-2x(1+c^2)+c(1+x^2)
    \ge 2y+c y^2\ge0 .
$$
所以只须控制端点 $x=z,0$。前者用 $p(z)\le l(z+y)$。后者对 $z>0$ 等价于
$$
   w(y)\big(z+y+1/(z+y)\big)\le (z+1/z)^2 .
$$
设 $L=z+1/z\ge2$。有 $y w(y)\le 2\arctan y$，因为 $y\le1$ 时 $\arctan y\ge \pi y/4$，$y\ge1$ 时 $y w(y)\le1$。于是左侧至多
$L w(y)+2\arctan y\le L\pi/2<L^2$。因此 $z>0$ 时 (3) 严格，$z=0$ 时直接成立。

现在对两个样本 $0\le x\le z$ 比较
$$
 H(x)\big[l(x+y)-p(z)\big]+H(z)\big[l(z+y)-p(x)\big]\ge0 .          \tag{4}
$$
若 $H(x)\le H(z)$，将 $l(x+y),l(z+y)$ 分别下盖于 $p(x),p(z)$ 后得到 $(H(z)-H(x))(p(z)-p(x))\ge0$。若 $H(x)>H(z)$，只将第一个 $l$ 下盖于 $p(x)$，再用 (3)，余项至少 $(H(x)-H(z))p(x)\ge0$。$z+y>0$ 时严格。用两份独立 $P$ 积分并除以 $2 E_P H$，即得 $E_Q[l(x+y)\mid y]\ge E_P p(x)$，只要质量测度并非全集中在零就严格。再平均 $y$ 完成证明。

## 原格的相对比较

若全部实际二点切线径向，取不含零坐标的固定单位方向 $e$，用 $g$ 表示原格谱，$b_0=g*g$。对任意固定 $\lambda>1$，
$$
 \limsup_{R\to\infty}
 \frac{ b_0(e/(\lambda R))^2\,g(e/R)}
      { b_0(e/R)^2\,g(e/(\lambda R))}
 \le 1.                                                          \tag{5}
$$
确实，按[谱抽取 (3)–(5)](rigidity.md)在固定非零动量上取极限即可。卷积极限可直接在这些固定方向使用，积分变量落到坐标面的情形为零测集。若再采用[排除库仑切线](../rigidity/upper.md)的输入，则 (5) 严格，因为达到上极限的切线若取等，必是库仑谱。比较的量含真实的尺度衰减，单调性尚未控制无幂因子的归一读数。
