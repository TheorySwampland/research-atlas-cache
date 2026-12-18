# 有限相对熵所能指定的全部磁化剖面

在[有号外场](tilt.md)的临界原格，记 $\mu$ 为零场律，$\mathcal H_G$ 为外场 Hilbert 空间。以下结论不需要纯幂、C 或共形协变。定义对偶空间
$$
  \mathcal D_G=\left\{m\in\mathbb R^{\mathbb Z^3}:
      \|m\|_*=\sup_{0\ne f\ {\rm 有限支撑}}
         \frac{|\sum_x f_xm_x|}{\|f\|_G}<\infty\right\}.
$$
它就是[逆能量][energy]的有限支撑完备化，
$\|m\|_*^2=\int|\widehat m(k)|^2/\widehat G(k)\,d_*k$。这里 $\widehat m$ 按分布理解。确实三角多项式在两侧的加权二次空间都稠密，可用有限测度下的连续函数稠密性和一致逼近。由 $\int \widehat G=1$，反变换作用于可积函数，$m_x\to0$，$|m_x|\le\|m\|_*$。特别下式右侧是一张开集。

## 陈述

令 $\mathcal P(h)=\log E_\mu e^{X_h}$。有全局实解析双射，逆也实解析，
$$
    \boxed{\quad
      \nabla \mathcal P:\mathcal H_G\ \longrightarrow\
           \mathcal U_G=\{m\in\mathcal D_G:\ \sup_x|m_x|<1\},
                    \qquad h\longmapsto (E_{\mu_h}\sigma_x)_x.
        \quad}                                                       \tag{1}
$$
这里梯度按对偶配对读取。对于任何 $\sup_x|m_x|<1$ 的剖面，以下等价。

* 有一份自旋概率律 $\nu$ 使 $D(\nu\|\mu)<\infty$ 且 $E_\nu\sigma_x=m_x$ 对每个 $x$ 成立。允许任意概率律。
* $m\in\mathcal D_G$。
* 有一份与零场等价的确定性有号外场 Gibbs 律实现该剖面。

条件成立时，唯一达到相对熵最小值的律是 (1) 给的 $\mu_{h(m)}$。记最小值为 $\mathcal I(m)$，有
$$
 \boxed{\begin{aligned}
       \mathcal I(m)&=\langle h(m),m\rangle-\mathcal P(h(m))
                        \ge c\|m\|_*^2,\\
       \mathcal I(m)&=\tfrac12\|m\|_*^2+O(\|m\|_*^4)
                                             \qquad(\|m\|_*\to0).
 \end{aligned}}                                                       \tag{2}
$$
没有声称与 $\mu$ 奇异的外场 Gibbs 律不能碰到同一剖面。

## 局部反演和一致曲率

[有号次高斯][sg]给 $\mathcal P(f)\le C\|f\|_G^2$。每个有限相对熵的 $\nu$ 对有限支撑 $f$ 都满足
$$
         D(\nu\|\mu)\ge \langle f,m\rangle-\mathcal P(f)
                    \ge\langle f,m\rangle-C\|f\|_G^2 .
$$
只需与归一的零场指数倾斜作比较。优化实倍数即得 (2) 下界及对偶必要性。

$h\mapsto E e^{X_h}$ 的整个复化由同一上盖及 $L^q$ 矩界局部绝对展开，实轴为正。故 $\mathcal P$ 实解析，一阶导数为所述剖面，二阶导数是倾斜下的协方差。对任一固定 $M$ 有
$$
         c_M\|f\|_G^2\le D^2\mathcal P(h)[f,f]
                    \le C_M\|f\|_G^2,\qquad \|h\|_G\le M .           \tag{3}
$$
上界用密度二阶矩和 $X_f$ 的四阶矩。下界令 $\|f\|_G=1$，零场下 $X_f\ge1/2$ 和 $X_f\le-1/2$ 的概率均有正常下界，由对称及四阶矩。再用
$$
        \mu(B)^2\le\mu_h(B)\,E_{\mu_h}\!\left[(d\mu/d\mu_h)^2\right]
                  =\mu_h(B)\exp(\mathcal P(h)+\mathcal P(-h))
$$
可知这两个事件在倾斜下仍各有统一正下界，即得方差下界。任一有限能量外场的单点磁化都严格在 $(-1,1)$ 内，结合属于 $\mathcal D_G$ 后的无穷远消失，得到像落于 $\mathcal U_G$。每个 Hessian 由 (3) 是从 Hilbert 空间到对偶的有界同构。严格凸及解析逆映射定理给单射、开像和局部解析逆。

## 大剖面无需全局小量

取 $\delta_0>0$ 充分小，每个 $\|m'\|_*<2\delta_0$ 的剖面都有局部逆，且逆的外场范数至多一。相应密度有统一有限相对熵，因它的二阶矩有统一上盖。给定 $m\in\mathcal U_G$，取有限支撑的 $a$ 使 $\|m-a\|_*<\delta_0$，令 $\Lambda=\operatorname{supp}a$。取充分小的 $\delta>0$ 使 $\|m'-m\|_*<2\delta$ 时 $\sup_x |m'_x|<1$ 且 $\|m'-a\|_*<2\delta_0$。

先用局部逆实现 $m'-a$，然后只换 $\Lambda$ 内的自旋。在外面保留刚得到的边际，内部改用独立符号，均值恰为 $m'_x$，与外面独立。所得律在每一站均实现 $m'$，且相对于 $\mu$ 的熵至多为与 $m'$ 无关的 $C_m$。事实上外边际的相对熵至多为旧总熵，内部的给定外部相对熵由零场有限能量上盖 $C|\Lambda|$，因给定外部后每份指定内部图样的零场概率至少 $e^{-C|\Lambda|}$。这是构造比较律的一步，不要求这份比较律满足 Gibbs 条件。

因此对一切 $h\in\mathcal H_G$，
$$
              \mathcal P(h)-\langle h,m\rangle
                              \ge\delta\|h\|_G-C_m .
$$
先对有限支撑 $h$ 将 $m'$ 在上述球内取到增加 $\delta\|h\|_G$ 的方向，然后在范数下延拓即可。由弱下半连续性与有界球的弱紧性，左边存在最小点。其 Euler 方程给 (1) 的满射。代入[密度 (2)](tilt.md)即得 (2) 第一行的等式。局部逆和零场对称给 $\mathcal P(h)=\frac12\|h\|_G^2+O(\|h\|_G^4)$，在原点 Hessian 是 Riesz 同构，取凸共轭得第二行。

## 熵最小点

对任意实现 $m$ 且相对熵有限的 $\nu$，有
$$
       D(\nu\|\mu)=D(\nu\|\mu_{h(m)})+\mathcal I(m).
$$
对 $X_{h(m)}$ 的期望可用有限支撑逼近。确实任一外场差 $b$，由 $|X_b|$ 的次高斯指数矩及熵不等式，
$E_\nu |X_b|\le C(1+D(\nu\|\mu))\|b\|_G$，取指数参数 $\|b\|_G^{-1}$ 即可，零差另计。故 $E_\nu X_{h(m)}=\langle h(m),m\rangle$。第一项非负且等号只在同律时成立。另一方面，等价的外场 Gibbs 律按[外场二择 (1)](tilt.md)必出自有限能量场，确有有限熵。这就证明全部等价。

[energy]: ../../20261211-critical-magnetic-path/paper/energy.tex
[sg]: ../../20261211-tangent-uniqueness/rigidity/subgaussian.md
