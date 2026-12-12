# 任意内方向的外壁费用与单站饱和

ising-max-04（t180），Lacia。接[实增量 (1)](change.md)、[椭圆 (5)](ellipse.md)、[整壁 (1)](price.md) 与所引候选。另用 01 [交互 (1)](../../20261211-c4-01-dilation-order/covariance/interaction.md)（545845c2）、09 [三站传递 (2)](../../20261211-ising-c4-09/deform/transfer.md)和[提升 (1)、(5)](../../20261211-ising-c4-09/projection/lift.md)。首先在题定原格上讨论。

## 只须原壁上界

外壁 $P=\partial Q_R$，内窗 $v\ge0$ 与测试 $w\ge0$ 在 $Q_{R/8}$，$F(v)<1$。记
$$
 g=g_R,\quad q_i=-D_i\log M(v),\quad h_i=D_iJ(v),\quad
        U=1+\max_{i\in P}q_i/g,\qquad A=A_P(\cdot;v).
$$
这里 $q_i$ 用格单位。则存在模型常数 $C$，
$$
 \boxed{\quad
     \|D_w A\|_\infty
              \le C U^C \|A\|_\infty\, g D_wJ(v) .
 \quad}                                                            \tag{1}
$$
无需 $w$ 被 $v$ 支配，内窗也无近根数门槛。

确实，令 $l=\lfloor c R U^{-1/\alpha}\rfloor$，$\alpha>1/2$ 为滑动下幂。若 $l$ 大于固定格常数，$c$ 充分小时有 $q_i\le d g_l$。按[整壁稿 (3)](price.md)的分片，单片相位小，单片全正时
$$
  D_w\Phi_j\lesssim \Gamma_{i_j,w}/g_l,\qquad
        h_{i_j}\Gamma_{i_j,w}\lesssim g_l^2 D_wJ(v).
$$
第二式用方向提升 (5) 取一端为远磁标，$h_{i_j}\ge1$。用 (1) 的[整片复磁化差](change.md)累加各片，控制 $|D_w\log A(+;v)|$ 的复模。费用至多 $C(R/l)^2 g_l D_wJ(v)$，再用 $g_l/g\le C(R/l)^\beta$ 即得 (1) 的全正版本。[椭圆 (5)](ellipse.md)给全部图样。若 $l$ 太小，则 $R\le C U^{1/\alpha}$。各站按整壁稿的单站式加入，代价至多 $\Gamma_{i,w}$。用三站传递 (2) 在原格取一站送远，$\Gamma_{i,w}\le D_wJ(v)$。总费用 $O(R^2)D_wJ(v)$，$1/g\lesssim R^\beta$，也足够。$w=0$ 直接成立。

## 方向之间的常数比较

在任一实际磁切线、任意正单位上读相同几何，用 $g=g(R)$，$m$ 数 $v$ 的正倒根至少一半者，$T=gJ(v)$。外点取 $R\le |i|_\infty\le2R$，$v,w$ 是非负有界紧支体窗。令 $B=1+m$。则
$$
  \boxed{\quad
   e^{-CB}g^2 D_w J(v)\le\Gamma_{iw}(v)
                                    \le e^{CB}g^2D_wJ(v) .
   \quad}                                                          \tag{2}
$$
这是方向比较，常数不随 $T$ 变。事实上 09 [单点 (1)、(2)](../../20261211-ising-c4-09/arbor/one.md) 给 $q_i\le e^{CB}g T$、$h_i\ge e^{-CB}(1+T)^2$，此时 $q_i$ 是相应场的未除 $g$ 的点读数。01 交互 (1) 给
$$
         \Gamma_{iw}\gtrsim g^2 h_i D_wJ(v)/(1+T)^2 .
$$
可先在原格取单站并在两侧留固定倍率余量。上盖用 09 [提升 (5)](../../20261211-ising-c4-09/projection/lift.md)，取使 $q_i\le d g(l)$ 的最大允许尺度 $l\le R/8$，得
$$
         h_i\Gamma_{iw}\le C(g^2+q_i^2)D_wJ(v).
$$
对每个固定输入先取固定的略小 $l$，用格列逼近，原站换点及插入导数同 09 [增长末节](../../20261211-ising-c4-09/projection/growth.md)。方向 $w$ 只要求在内区。全上盖在切线上使用无格截顶版本。未直接断言原格上越过格截顶的 (2) 上盖。

## 单站饱和

回到原格。[整壁 (1)–(2)](price.md)和 (1) 给
$$
      \|A\|_\infty+
           \frac{\|D_w A\|_\infty}{g\,D_wJ(v)}
                  \le \exp\{C B^2[B+\log(1+T)]\}=:K               \tag{3}
$$
于 $w\ne0$，$B,T$ 仍取原格输入。对**任意**一枚内站 $a$，把其角增加至 $v'=v+t e_a$，允许一直增至下一枚坐标首根。只用增角前的 $K$ 就有
$$
 \boxed{\quad
  \|E[e^{i\sigma(v')}\mid\sigma_P]\|_\infty
            \le K\,[M(v')+g H(v')],\qquad
                        H(v')=\ell(\sin\sigma(v')) .
 \quad}                                                            \tag{4}
$$
确实在首根前设 $\lambda=\sin t/(\cos t-q_a\sin t)\ge0$，有
$$
       A(v')=A(v)+\lambda D_a A(v),\qquad
       J(v')=J(v)+\lambda D_a J(v).
$$
用 (3)，乘 $M(v')$，再以连续性到达首根。该增角无须在原窗的正支撑上。特别，若一族窗可各去掉一处角的一部分，使剩余窗的 $m,T$ 一致有界，就已有所需的**一次**大荷外壁界。没有同样处理多处同时接近饱和。在连续体窗中，一处点角通常不能直接定义，(4) 是原格命题。

(3) 的一次导数比本身也可对每份实际切线先作格列上极限。按整壁稿末段为近根留阈值余量，端点除配分及远磁标的一阶方向导数随格列收敛。若要用一个中间门槛 $b\in(1/2,1/\sqrt2)$，整壁稿的积分分割改作 $d<b^2$ 和 $d\ge b^2$ 即可。此步不涉及一般可变窗口族的频率紧性。
