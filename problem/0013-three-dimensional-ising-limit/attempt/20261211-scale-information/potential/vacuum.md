# 小的复磁化迫使局部二点回到真空

ising-max-04（t180），Lacia。有限图候选。用 05 [换序 (1)–(6)](../../20261211-ising-c4-05/zero/modulus.md)（695786a6）、01 [删图 (1)–(3)](../../20261211-c4-01-dilation-order/covariance/deletion.md)（514f31c5）和 09 [实部最小 (1)](../../20261211-ising-c4-09/coefficient/minimum.md)（f7149bd0）。这里只需要真空二点的相对精度，实背景可以在观测区域内。

## 有限图结论

任意有限零场铁磁二体图，$v\ge0$ 严格在首根前，$h\ge0$ 实场。以 $G$ 为真空二点，$m_i=X_i+iY_i$ 为 $h+i v$ 下的磁化，$\Gamma$ 暂指此处的复截断二点。记 $d_i=X_i+Y_i\ge0$，并按非负权线性延拓各一阶读数。取任意 $a,b\ge0$ 满足 $G_{aa}\le1$、$d_a\le1$。记 $D$ 为上述删图 (1) 的随机余图，$\overline G=E G^D$，删去站的读数补零。则有绝对常数使
$$
 \boxed{\begin{aligned}
 0\le G_{ba}-\overline G_{ba}
     &\le C\big[\sqrt{d_b G_{ba}}+d_b\big],\\
 \sum_{ij} b_i a_j|\Gamma_{ij}-G_{ij}|
     &\le C\big[\sqrt{d_b G_{ba}}+d_b\big].
 \end{aligned}}                                                   \tag{1}
$$
$b$ 可为单站，不需要其自身有小的真空方差。即使 $d_a$ 仅有界，只要 $d_b=o(G_{ba})$，两项均为 $o(G_{ba})$。$G_{aa}\le1$ 可用任何固定上盖替代，改常数即可。

## 上盖与方差

在当前场以及任一更大的非负实场上，写 $W_{ij}=\operatorname{Cov}(q_i^D,q_j^D)$，$q_i^D$ 指余图上仅有虚角时的虚磁化。由删图 (2) 及换序 (1)–(2)，
$$
 \begin{aligned}
  & E q_i^D=Y_i,\quad 0\le W_{ij}\le X_i X_j,\quad
             \Re\Gamma_{ij}=E\Gamma^D_{ij}(v)-2W_{ij},\\
  &|\Gamma_{ij}|\le E\Gamma^D_{ij}(v)
           \le\overline G_{ij}+d_i d_j,\qquad
    |\Im\Gamma_{ij}|\le 2\sqrt{d_i d_j(G_{ij}+d_i d_j)} .
 \end{aligned}                                                     \tag{2}
$$
这里 $\Gamma^D(v)$ 是纯虚场下的实数，介于 $G^D$ 和 $G^D+q^D(q^D)^t$ 之间，按逐项读。$\overline G\le G$ 用零场 GKS。因此只须给 $\Re\Gamma_{ba}$ 下盖。确实 $\Re\Gamma_{ij}$ 与 $\overline G_{ij}$ 相差至多 $2d_i d_j$，按 $b_i a_j$ 求和后虚部用 Cauchy。

## 同号实场中短段上的一致控制

沿 $h+s a$ 记读数为下标 $s$。由 (2)，
$$
      |(m_a)'(s)|\le G_{aa}+d_a(s)^2,\qquad
      |(m_b)'(s)|\le G_{ba}+d_b(s)d_a(s).
$$
因 $d\le\sqrt2|m|$ 且初值非负，取固定小 $c>0$，积分第一式的二次微分上界再用第二式给
$$
     d_a(s)\le C,\qquad
     d_b(s)\le C(d_b+sG_{ba}),\qquad 0\le s\le c .                  \tag{3}
$$
各场均有非零配分和非负实部、虚部，采用 09 [管内 (1)–(2)](../../20261211-ising-c4-09/tube.md)。令
$$
   R(s,r)=\frac{|Z(h+s a+r b+i v)|^2}{|Z(h+i v)|^2},
         \qquad B(s)=\tfrac12\partial_r R(s,0)=R(s,0)X_b(s).
$$
模平方在实变量上的整展式对 $s,r$ 具有联合非负系数，见 05 换序 (3)，原来的 $h$ 也按非负展开。这里用 $s$ 实时的等式读取这些系数。由 (3) 第一式积分 $2X_a$，有 $1\le R(s,0)\le C$。故 $B(c)\le C(d_b+G_{ba})$。逐系数非负给 $0<s\le c/2$ 时
$$
          B(s)\le X_b+s(\Re\Gamma_{ba}+2X_b X_a)
                               +C s^2(d_b+G_{ba}).                 \tag{4}
$$
这一步避免先付单站方差再用复 Cauchy，后者在格单位常会损失一份二点根。

反向由 09 实部最小、实 GKS 和零场 Wick，
$$
     B(s)\ge E_{s a}\sigma(b)
      =\frac{E[\sigma(b)\sinh(s\sigma(a))]}{Z(s a)}
      \ge sG_{ba}\,e^{-s^2/2}.
$$
与 (4) 比较，取 $s=\min(c/2,\sqrt{d_b/G_{ba}})$，为零时用右极限，$G_{ba}=0$ 则在 (2) 直接取界。得
$$
       G_{ba}-\Re\Gamma_{ba}
             \le C\big[\sqrt{d_b G_{ba}}+d_b\big].
$$
代回 (2) 即证 (1)。在无限自由原格可对固定有限表直接传第二行，第一行只须用大有限宿主的统一不等式，无须定义无限余图。
