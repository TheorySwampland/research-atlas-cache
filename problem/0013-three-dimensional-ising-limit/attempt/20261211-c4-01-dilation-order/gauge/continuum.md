# 切线上的相对三次公式与保留剂量比例的截断

ising-01 · Lacia。新候选。依赖[原格相对式 (1)](capacity.md)、t13s [正实测度延拓 (1)–(3)][meas]、[滑动幂 (2)][power]、t13v [分离三标传递 (4)][point]。对另一条实际切线或另一正常数场单位时公式不变。以下 $Q=Q_X$、$g(r)^2=K_X(r)$ 均取本场的单位，盒按最大范数。取紧支非零正测度 $h$，在 $0<r\le1$ 满足 $h(B_r(x))\le C_h r^d$，其中 $d>\beta$，$\beta<3/4$ 为滑动幂上端。可特别取非负有界紧支体窗。不要求 $C_h$ 在变动的窗列上有共同上界。

## 磁荷与梯度

记 $P_X$ 为三次型，密度是负四点累积量送走一条远腿再除以六。定义
$$
 \begin{aligned}
  e_X(h)&=\sup_{x,\ r>0}g(r)Q(h|_{B_r(x)}),\\
  V_X(h)&=\max_{0\le w\ll h}
       \left\{\tfrac32|w|-\tfrac12\int (dw/dh)^3\,dh-P_X(w)\right\},\\
  b_X(h;x)&=DQ_X(h)[\delta_x]
 \end{aligned}
$$
其中最后一项指[延拓稿][meas]的连续梯度密度。设极大权为 $w$，则 $w\le h$，$|w|=V_X(h)$。按[09 端变分稿 (1)、(4)][var]，
$$
 \begin{aligned}
   (dw/dh)^2&=\left(1-\tfrac23 D P_X(w)\right)_+,\\
   V_X(h)^{-2}
         &=\inf_{\substack{\nu\ll h,\ \nu\ge0\\|\nu|=1}}
                  \left\{\int (d\nu/dh)^3\,dh+2P_X(\nu)\right\}.
                                                                    \tag{1}
 \end{aligned}
$$
原稿取有界体窗。给定此处的测度，三标核在 $h^{\otimes3}$ 中可积，由直径核上盖与 $2d>2\beta$。$w\le h$ 范围内的三次型弱星连续，同样可把积分核按有限和的矩形函数逼近。正锥上的凸性由[原格证明](capacity.md#导数及硬端)中的全三次型传递。故原稿的存在唯一、极化和射线计算仍成立。

当 $e_X(h)\to0$ 时，一致有
$$
 \boxed{\quad
          Q_X(h)=(1+o(1))V_X(h),\qquad
       \int\left|b_X(h;x)-(dw/dh)^3(x)\right|\,dh(x)=o(Q_X(h)).
       \quad}                                                      \tag{2}
$$
场、单位、支撑、总质量都可以随列变。特别地，不要求 $g(r)h(B_r(x))$ 一致小，不要求 $F_X(h)$ 有界，也不要求 $|h|=O(Q_X(h))$。精度与[原变分稿 (2)][var]在后者失效时不同。

### 格上传递

对每一项先固定整数 $L$，沿取得该场的格宽分母 $R$ 及磁单位 $u_R$，在 $L\mathbb Z^3$ 上用其网格胞 $C_i$ 取
$$
             p_i=u_R h(C_i),\qquad h_i^{\rm lat}=\operatorname{arctanh}p_i .
$$
固定 $h,L$ 后 $\max p_i\to0$。格上两份物理测度 $p/u_R$、$h^{\rm lat}/u_R$ 都弱趋于 $h$，满足[测度稿 (1)][meas]的球质量上盖，常数允许依赖 $h,L$。因此 $Q_{\rm lat}/u_R\to Q_X(h)$。

原格变分值除以 $u_R$ 趋于 $V_X(h)$。确实把 $w_i/p_i\in[0,1]$ 赋给对应的整枚格胞，取 $L^\infty(h)$ 弱星子列，局部三次项下半连续。非局部项离开对角时按分离三标传递，直径至多 $\delta$ 的项以 $C_{h,L}\delta^{2d-2\beta}$ 支付，先取 $R$ 充分大。仅两点靠近、第三点保持分离时核有界，且该区质量随近距趋零。全同标在原格被删，其物理费用至多 $C \max_i p_i^2 |h|$。反向对连续极大权取各胞质量，局部立方项不增，非局部项仍传递。

固定 $L$ 时原格小量的上极限至多 $e_X(h)$。若取球半径 $l\ge L$ 且 $l/R\to0$，用 $Q_{\rm lat}(h|_B)\le\sum_{i\in B}p_i$ 及滑动幂，费用至多 $C_{h,L}(l/R)^{d-\beta}$。若 $l/R\to\infty$ 用整表质量和滑动幂。若 $l/R$ 留在正紧区间且碰支撑，沿子列可令物理球心、半径趋于 $x,r$。物理限制测度的任一极限被 $h|_{B_r(x)}$ 支配，$B_r$ 在这里取闭球。用[实测度传递][meas]与单调性即可。由此对原窗列第 $n$ 项先取 $L=n$，再选 $R$ 足够大使上述两值有相对误差至多 $1/n$，小量增加至多 $1/n$，应用[原格式 (1)](capacity.md)即可得 (2) 首项。

方向导数可直接重作[原格证明 (9)](capacity.md#导数及硬端)。沿 $h-sv,\ 0\le v\le h$，局部立方项系数在 $h$ 单位下从一变为 $(1-s\,dv/dh)^{-2}$，故 $V_X(h-sv)$ 余项至多 $Cs^2 V_X(h)$。$Q_X(h-sv)$ 同样有 $Cs^2 Q_X(h)$ 余项，固定实测度从原格正实部及正规族传递至 $|s|<1$，实导数用[测度稿 (3)][meas]。$e_X$ 沿此方向不增，故两式相减后可对任意 $0\le v\le h$ 一致比较，得到 (2) 次项。

## 截去无效剂量

固定 $0<c<C<\infty$。对每枚 $h$ 取 $c h$ 的变分极大权 $w$。给定 $M\ge1$，
$$
       h_M=h\wedge (M w/c),\qquad z_M=(dh_M/dh)z \quad (z\ll h).
$$
测度的最小值按相对密度逐点读取。则
$$
 \boxed{\begin{aligned}
   &|h_M|+P_X(h_M)\le C_{M,c} Q_X(h),\qquad
                  \sup_{x,r}g(r)h_M(B_r(x))\le C_{M,c} e_X(h),\\
   &0\le Q_X(z)-Q_X(z_M)
           \le \big(C_{c,C} M^{-2}+o(1)\big) Q_X(h)
                                     \quad(c h\le z\le C h).
 \end{aligned}}                                                     \tag{3}
$$
第二行使用 $e_X(h)\to0$，$M$ 先固定，$z$ 此处为非负实测度。第一行沿此种列取充分晚的项。各尺度上 $Q_X(c h|_B)\le\max(1,c)Q_X(h|_B)$ 由射线凹性给出。由 (1) 的极值方向，$2P_X(w)\le |w|$，且对每个 $B$ 有 $w(B)\le V_X(c h|_B)$，同[原格 (2)–(3)](capacity.md)的证明。于是用 (2) 的一致相对式即得第一行。也可先取最坏小球子列应用 (2)，不需要一个固定窗的收敛速度。

因为 $w\le c h_M$，把 $w$ 代回 $V_X(c h_M)$。在截断生效处，新增局部三次代价至多 $w/(2M^2)$，故
$$
       0\le Q_X(c h)-Q_X(c h_M)
              \le (1/(2M^2)+o(1)) V_X(c h).
$$
$z_M\le z$，若 $c h\le z\le C h$，则 $z_M\ge c h_M$、$z-z_M\le C(h-h_M)$。从小窗向大窗沿两线段同时积分，GHS 给
$$
       Q_X(z)-Q_X(z_M)\le \frac Cc\big(Q_X(c h)-Q_X(c h_M)\big).
$$
这就证明 (3)。不能只给 $z\le C h$ 而省去共同的正下界。

## 相对精度的共同树

此段只取有界紧支体窗，依赖 [09 端共同树 (1)][tree]。可取一列有限分区树 $\mathcal T$，叶上按 $z_M$ 的质量，内部节点先加子值 $y$，再作 $y\mapsto y/\sqrt{1+2\lambda y^2}$，$\lambda\ge0$。当 $e_X(h)\to0$，可令 $M\to\infty$ 充分慢，并有
$$
 \boxed{\qquad
          \sup_{ch\le z\le C h}
       |Q_X(z)-Q_{\mathcal T}(z_M)|=o(Q_X(h)).
       \qquad}                                                      \tag{4}
$$
$\lambda$ 和各分区对这段全部 $z$ 固定。事实上 $P_X(h_M)\le (M/c)^3 |w|/2$，$|h_M|\ge |w|/c$。因此对固定 $M$ 用共同树稿，得到 $o_{M,c,C}(|h_M|)$ 的统一精度，结合 (3) 后再取对角列即可。若有固定有限枚场 $X_i$，各径向二点统一双向可比，取每一场自己的 $w_i$ 之和代替 $w$；此时截断代价只减小，第一行的三次项用三点能量的准次可加及比较，各 $Q_{X_i}(h)$ 由[任意正源容量 (2)][compare]双向可比，局部小量同样可比。故可使用同一分区及各自系数。

对固定 $c,C$ 和 $|z|\le C h,\ \Re z\ge c h$ 的复窗，(4) 也成立。先让树的实段结果同时用于所有固定正紧区间，即对角取 $c\downarrow0,\ C\uparrow\infty$。若有复窗违例，令 $a=\Re z,\ d=\Im z$，沿 $a+\zeta d$ 的窄竖条带 $|\Re\zeta|<c/(2C)$ 比较。真实场的磁荷有正实部。树递推仍有正实部，因为 $\Re y>0$ 时 $y/\sqrt{1+2\lambda y^2}$ 是 $[(1/y)^2+2\lambda]^{-1/2}$ 中实轴取正的支，空分枝恒为零。两者除以 $Q_X(h)$ 后在 $\zeta=0$ 实值有共同上盖，由正实部得正规族。实段上一致趋同，故在 $\zeta=i$ 也趋同。这个证明允许随列选择任意复窗。沿固定宽度的同类邻域用 Cauchy 还可读固定阶导数。

## 谱后果

给正窗 $h$ 写
$$
 F_h(s)=\frac{Q_X(\sqrt s\,h)}{\sqrt s\,Q_X(h)}
          =\int_{[0,\infty]}\frac{1+x}{1+s x}\,d\pi_h(x) .
$$
这是[磁荷正谱][spectrum]乘 $(1+x)^{-1}/Q_X(h)$，$x$ 是平方倒根，所以 $\pi_h$ 是概率。在无穷点以 $1/s$ 读核。沿 $e_X(h)\to0$，取 $\pi_h$ 的任一弱极限 $\pi$ 及对应 $F$。有一份概率 $\nu$ 满足
$$
       \boxed{\qquad F(s)^2=
                 \int_{[0,\infty]}\frac{1+x}{1+s x}\,d\nu(x).
               \qquad}                                             \tag{5}
$$
事实上对每一棵树用[平方谱稿][square]的扇区归纳，$Q_{\mathcal T}(\sqrt s\,h_M)^2/s$ 为 Stieltjes 函数。将其在一处的值归一为一，即有右侧的概率表示。由 (4) 及弱紧性，先在正轴传递，恒等式延至割去非正实轴的平面。

特别地 $\pi$ 不会在 $0<x<\infty$ 有原子，在 $+\infty$ 也无原子。固定 $a>0$，$s=-a+i\epsilon$ 时右侧为 $O_a(\epsilon^{-1})$，故左侧的 $F$ 为 $O_a(\epsilon^{-1/2})$。对 $-\Im F$ 用每一项非负，得 $\pi(\{|x-1/a|\le\epsilon\})\le C_a\sqrt\epsilon$。另 $s\downarrow0$ 时 $F(s)^2\le1/s$，故 $\pi(+\infty)=0$。于是对任意固定 $0<l<L<\infty$，
$$
   \limsup_{e_X(h)\to0}\ \sup_{l\le y\le L}
            \pi_h([y-\epsilon,y+\epsilon])\le C_{l,L}\sqrt\epsilon .
$$
先固定 $\epsilon$，取中心聚点后用闭区间弱上半连续性即可。这里不限排名或首根，按所选剂量的磁荷归一。若 $e_X(h)$ 在某个子球不趋零，以上结论未给该尺度下的控制，仍未解决 Comparator C。

[meas]: ../../20261211-tangent-uniqueness/field/cube/measure.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[point]: ../../20261211-ising-kac-fold/extremal/point.md
[var]: ../../20261211-ising-c4-09/deform/value.md
[tree]: ../../20261211-ising-c4-09/deform/tree.md
[compare]: ../../20261211-scale-rigidity/capacity/continuum.md
[square]: ../../20261211-ising-c4-09/deform/square.md
[spectrum]: ../../20261211-ising-c4-09/coefficient/kernel.md
