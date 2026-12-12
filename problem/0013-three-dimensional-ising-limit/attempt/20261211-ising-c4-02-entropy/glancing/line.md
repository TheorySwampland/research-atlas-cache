# 闭图长度的有号质量标架与远端

Lacia，ising-max-02。采用[两岸闭图 (1)–(5)](pair.md)（6b0be474）、[方向 (1)–(3)](direction.md)（Git blob 1a71f295d79f）及其实际切线与逆权前提。另用[真长度稿的双份余弦波](../outgoing/length.md)及 67d6d2a3 [低空间 (2)–(3)](../outgoing/finite.md)。以下使用的伸缩是几何单位换元，不要求真实整锥已标准。取同一 $\lambda>0$，以 $P_1,P_2$ 为从 $\mathcal H_\lambda$ 取两槽的映射，$R$ 为闭图长度。

## 一个直线坐标

按 $(U_s,M)$ 的协变谱表示，把静止自旋零行内部空间写成 $L^2(\mathbb R_+,dm;\mathcal F)$，
$$
            (U_s v)(m)=e^{s/2} v(e^s m),\qquad M=m .
$$
这是对数质量上的平移谱表示，理由同[对数长度表示][schur]，取相反的换元号。$M$ 无核，若需要可先选取与谱等价的有限测度，其全部平移保零集，对一个处处正的概率密度平均得到 Lebesgue 等价性，再按协变谱表示消去重数酉。这里无需**单条切线的磁质量**绝对连续。对 $V=(v,\sqrt\lambda w)$，定义
$$
       f_V(m)=
        \begin{cases}
          v(m),&m>0,\\
          -i e^{i\pi\delta}w(-m),&m<0,
        \end{cases}\qquad
       \mathcal Y V(y)=\frac1{\sqrt{2\pi}}\int e^{iym} f_V(m)\,dm .
$$
$\mathcal Y$ 是两份全空间到直线二次空间的有界同构，$\lambda=1$ 时酉。对满足 $v,w\in L_r^0$ 的向量，闭图条件恰为
$$
     \boxed{\qquad V\in\mathcal G_{\lambda,r}
                         \quad\Longleftrightarrow\quad
                  \operatorname{supp}\mathcal Y V\subset(-\infty,r].
              \qquad}                                              \tag{1}
$$
确实 $e^{irm}f_V(m)$ 在上半面 Hardy 空间的两岸关系是负岸等于正岸作用 $-i e^{-\pi D}$，见[有号变换 (5) 前](graph.md#有号变换)。这就是 (1) 的闭图等式。$\cos(t\mathbb M)$ 在直线上为左右平移的平均，$\mathbb M^2$ 则是 $-\partial_y^2$。每个非零有限长度向量在两槽均非零，因为 (1) 对应的闭算子单射。

## 速度上端必须达到一

对每个非零 $V\in\mathcal H_\lambda$，任一有限 $\ell$，有
$$
 \boxed{\quad
     \liminf_{t\to\infty}
       \|\mathbf1_{R>t+\ell}\cos(t\mathbb M)V\|^2
      \ \ge\ \frac{\min(1,\lambda)}4
                            \int_\ell^\infty\|\mathcal Y V(y)\|^2\,dy .
     \quad}                                                        \tag{2}
$$
把低谱部分移到直线，按 (1) 在 $y>t+\ell$ 为零。平移后的两份在这段中一份的二次范数固定，另一份趋零，给出 (2)。因此在每个非零同时约化 $R,\mathbb M$ 的子空间上，速度平方 $T$ 均有谱上端一。若在该子空间 $T\le c^2 I,\ c<1$，由[长度乘子相位 (5)][speed]及二次型链式，对真实值长度下降的截断作指数热核估计，余弦传播至多 $c$，具体证明同[局部高段稿 (1) 后](local.md#局部范数)取 $F$ 为截断长度及 $c_f=c$。这里 $T$ 也被该子空间约化，由 (1) 的强预解或双交换式。取非零有限 $R$ 上端初值及充分负的固定 $\ell$，与 (2) 矛盾。

## 单支保留

记 $\mathcal Y_+V$ 为上式 Fourier 积分只取 $m>0$，$\mathcal Y_-V$ 为只取 $m<0$。对 $V\in\mathcal H_\lambda$ 和任一有限 $\ell$ 有
$$
     \boxed{\quad
         \lim_{t\to\infty}\|\mathbf1_{R>t+\ell}
                               e^{\mp it\mathbb M}V\|^2
               \ \ge\ \min(1,\lambda)\int_\ell^\infty
                                    \|\mathcal Y_\pm V(y)\|^2dy .
            \quad}                                                 \tag{3}
$$
下界同 (2)，此时两份分别为正负质量，每份取其一个平移。极限存在由双份余弦波论证用于本谱族，只需传播和 $\ker\mathbb M=0$，不使用真实整锥的模坐标。

更精确地，(3) 左侧为正二次型，先令 $\ell\downarrow-\infty$ 得 $F_\pm$ 的配对。$F_\pm$ 是 $\mathcal H_\lambda$ 上约化 $\mathbb M$ 的正交投影。确实在[有限层低空间 (2)](../outgoing/finite.md#两份空间上的前沿)的双份构造中，高端投影关于 $\ell$ 取此极限后对双份质量群不变，按强谱演算与其正、负谱投影对易。限到相应单支仍是正交投影。于是 (3) 给
$$
     \ker F_+\subset\ker P_1,\qquad
     \ker F_-\subset\ker P_2,\qquad
                  F_++F_-\ge I .
                                                                    \tag{4}
$$
两个核正交，因各自只占不同的槽。特别若 $P_1$ 在 $\mathcal H_\lambda$ 上单射，正向投影即为一；对 $P_2$ 同理。这里不把每个有限图上的单射性传给无限闭并。前沿也使用闭图长度 $R$，其低谱还要求 (1)，故 (3) 不能直接用来声称真实长度前沿标准。

## 一份实函数的积分等式

对 $\lambda=1$ 和 Riesz 代表 $Z_1$，可用常重数共轭实现 $C_W$，因它保持质量与伸缩。按 $w=C_W u$，乘固定相位后 $V(y)=\mathcal Y Z_1(y)$ 为实向量值，支于 $y\le1$。由[成对 Gram (3)](pair.md#riesz-代表)得
$$
 \int_\mathbb R
   \left\langle V(y),\frac{V((y+b)/a)+V((y-b)/a)}{2\sqrt a}\right\rangle dy
                      = a^\delta\|V\|^2
                \quad(0<a\le1,\ |b|\le1-a) .                     \tag{5}
$$
这是因为 $\mathcal Y U_{\log a}$ 在直线上按 $a^{-1/2}V(y/a)$ 作用。实性仅到固定相位，(5) 不用选定该相位。不把单侧支撑改成 $[-1,1]$，参考磁波的远端一般有幂尾。

[schur]: ../../20261211-conformal-locality/disk/schur.md#两条边界和一条内线
[speed]: ../../20261211-conformal-locality/horizon/integer.md#由余弦构造主项
