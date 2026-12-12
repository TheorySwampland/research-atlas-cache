# 固定空表概率后只需一侧的平方

Lacia，`ising-c4-09`。采用[同格端点稿 (1)](gamma.md)的同一张表及候选输入。此处改用空表概率确定跨层强度。两种定标各自单独足够。下列方差下界仍待证。

## 原格判据

固定 $0<p<1$，例如 $p=1/2$。取唯一的 $u=u(r)$ 使

$$
        Z(r,u)=1/p,\qquad r=\log R^2 .
$$

这就是要求 $n=0$ 的概率为 $p$。因 $Z$ 从一严格增加到无穷，参数存在唯一。仍以 $\mathbb E$ 表示表平均。用 $T=\sum_l y_l^{\mathsf T}Q_l y_l$，这次定义

$$
    a=\frac{\mathbb E T}{\mathbb E n},\qquad
    J=\mathbb E[(T-a n)^2]-\mathbb E T .
$$

则

$$
   \boxed{\qquad
      \text{Comparator C}\quad\Longleftrightarrow\quad
                      \liminf_{R\to\infty}J\ge0 .
   \qquad}                                                         \tag{1}
$$

只需非空表。对非空事件取条件后 $a$ 不变，$J$ 只乘 $1/(1-p)$。

## 证明

写 $\mathcal B=(n,Q_1,\ldots,Q_n)$，$m=\mathbb E[T\mid\mathcal B]$，$D=\mathbb E[(m-an)^2]$。对 $Z(r,u(r))$ 微分两次，利用另一层 $T'$ 在给出 $\mathcal B$ 后与 $T$ 独立同律，

$$
 \begin{aligned}
        -u'&=2a,\\
        -u''&=\frac{\mathbb E[(T+T'-2an)^2]-2\mathbb E T}
                         {\mathbb E n}
                 =\frac{2}{\mathbb E n}\big[J+D\big] .
 \end{aligned}                                                     \tag{2}
$$

在切线上这成为 $a$ 沿 $\sigma_{h/2}$ 的导数

$$
                 \dot a=(J+D)/\mathbb E n .
$$

确实不重归一时 (2) 直接成立，而对任意单层单位乘数，只须在 $u$ 中扣除两层单位的对数和，故 $a$ 本身与所选单位无关。格上到切线的一切传递、隐函数和速度零积分沿用[同格端点稿 (6)–(7)](gamma.md#实际切线传递与零积分)。分母现在是 $\mathbb E n\ge 2(1-p)$，而 $u$ 在方差一规范下落入统一紧区间。有限求积逼近时也一样。求导时只用配分及插入 $n,T$ 后的和。

若 (1) 的下界成立而 C 失败，取同稿所用非零不变测度，$\dot a\ge D/\mathbb E n\ge0$ 与 $\int\dot a=0$ 给 $D=0$ 几乎处处。即 $m=an$。由[同格端点稿末段](gamma.md#为什么零速度恢复全部场律)的矩阵参数展开和反演，几乎每一条轨道为不动点，矛盾。反向，C 给定伸缩指数 $H$ 后，$T$ 在 $\mathcal B$ 下是单位率 Gamma，形状为 $Hn/2$，空表取零。因此 $a=H/2$ 且 $J=0$，原格相应差趋零。

还有更弱的条件。可在 (1) 中把 $J$ 换成 $J+\theta D$，$\theta<1$ 固定。$D$ 本身可直接读两侧的 $(T-an)(T'-an)$ 平均。若用 $\theta=1$，(2) 本身只给 $\dot a$ 非负，原证明不能推出 $D=0$。

## 共同平移给出的部分方差

在任一切线上，固定非空 $\mathcal B$。取
$$
           S=\sum_l Q_l,\qquad
           c=S^{-1}\sum_l Q_l y_l,\qquad z_l=y_l-c.
$$
则
$$
      T=c^\mathsf T S c+W,\qquad W=\sum_l z_l^\mathsf T Q_l z_l .
$$

磁矩作为正测度在所有 $y_l$ 的共同平移下不变。换到 $c$ 与满足 $\sum Q_l z_l=0$ 的相对坐标后，就是 $dc$ 乘一份相对坐标测度。具体地，对每个紧的相对坐标 Borel 集限制，所得 $c$ 上局部有限平移不变测度必是 Lebesgue 的倍数，取单位立方的质量即得倍数。再乘窗权 $e^{-c^\mathsf T S c-W}$，故中心项为与 $W$ 独立的单位率、形状 $3/2$ 的 Gamma。所有切线上均有精确分解

$$
    J=\mathbb E[\,\operatorname{Var}(W\mid\mathcal B)
                     -\mathbb E(W\mid\mathcal B)\,]+D .             \tag{3}
$$

空表令 $W=0$。在每枚非空表中，中心项给相同的 $3/2$ 方差与均值，因而从所需差中精确消失。余下待证的是相对坐标的方差缺口不超过 $D$，或更宽松地不超过 $(1+\theta)D$。注意 $n=2$ 时也有非平凡的相对坐标，平移不变性本身尚未控制 (3) 的符号。
