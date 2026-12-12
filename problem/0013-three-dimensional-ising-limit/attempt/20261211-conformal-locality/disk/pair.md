# 两侧独立插值与盘的逆模范数

取[单轴图 (1)–(6)](shift.md)、[中心 (1)–(6)](center.md)的候选输入。这里不要求波被时间反射固定，允许两个截锥有任意不同的曲率。以 12 [两端插值 (1)–(7)][dilation]的记号给出全图最小解的谱读数。只用开楔及 06 [双截锥交 (1)][intersection]的外正则盘。不同曲率由一次纵向推进及改变半径获得。

## 全图公式

令 $A,B$ 分别为正曲率乘两方向的抛物线荷，$D$ 为相应两截锥的交。在 $\mathcal L=L^2(\mathbb R_+,ds;\mathcal H)$ 上令
$$
  E_A(s)=\mathbf1_{\{s<A\}},\quad E_B(s)=\mathbf1_{\{s<B\}},\quad
  Lh=(E_A h,E_B\mathcal B h),\qquad
  \mathcal B(s,t)=J_0(2\sqrt{st}).
$$
$\mathcal H$ 限真空的正交补。$A,B$ 作用在 $\mathcal H$，$L$ 作用到 $E_A\mathcal L\oplus E_B\mathcal L$，内积按复空间读。取 $\xi\in\operatorname{Dom}S_D$，$\eta=\Delta_W^{1/4}\xi$。则
$$
 \boxed{\begin{aligned}
     g_A(s)&=e^s E_A(s)\eta,\qquad g_B(s)=e^s E_B(s)\eta,\\
     \|\Delta_D^{1/4}\xi\|^2
          &=\|\eta\|^2+2\min\{\|h\|^2:
                              Lh=(g_A,-g_B)\}.
 \end{aligned}}                                                       \tag{1}
$$
窗差可用同一式取极限，包括中心稿的单磁点及其有限线性组合。这里时间反射一般不固定 $D$。若 $\eta$ 来自双复参数的磁点，可沿内紧域用 (1) 的闭图延拓，仍需有四分之一次模幂的向量值解析延拓。单有 $\eta$ 的全纯性不够。

具体对 $D$ 内部的实光滑窗先用中心稿 (4)–(6) 的第一槽变换 $\mathcal V$。整个楔图的直积分中，两缺口的投影在该变换下分别为
$$
               E_A,\qquad \mathcal B E_B \mathcal B .
$$
后者用 $\mathsf T E_A\mathsf T$ 对第一方向先改用第二份曲率，再用 $\mathsf T Q_+\mathsf T=Q_-$。在 $\xi$ 自己的正侧，投影后的向量是 $\sqrt2 g_A$。反侧把 $\xi$ 换成 $\mathsf T\xi$，则 $\eta$ 换成 $\mathsf T\eta$。用[反射式 (6)](center.md)换回原位得 $-\sqrt2\mathcal B g_B$。故到两缺口闭和的投影，正是这两份投影数据所确定的唯一最小范数原像。这已经得到 (1)，因为两缺口闭和是盘图在楔图内的正交补。

为免一般图向量在 $\lambda\downarrow0$ 时的楔图投影平方不可积，以上“整个直积分”可先按每个 $\omega$ 读。需要直积分的只有两份缺口投影及到其闭和的投影。后者由图距离积分有限，前者由包含有限。逐纤维闭和与直积分中的闭和相同，可对两正交投影之和在零点外取谱投影。若 $\xi$ 只在 $\operatorname{Dom}S_D$，中心稿 (4) 中可用原曲率，先测 $r$ 的内紧段，再按 (5) 去掉。上述处理对两份曲率分别给出 (1)。

## 插值形式

置 $G=(g_A,g_B)$，令
$$
             C=\begin{pmatrix}
                 0&E_A\mathcal B E_B\\
                 E_B\mathcal B E_A&0
               \end{pmatrix}.
$$
于是
$$
 \boxed{\quad
       \min_{Lh=(g_A,-g_B)}\|h\|^2
              =\|(1-C)^{-1/2}G\|^2 .
           \quad}                                                    \tag{2}
$$
实际上 $LL^*=1+C$，第二槽变号后即为 $1-C$。极分解给 (2)，该式有限等价于有原像，取最小时只需投到 $(\ker L)^\perp$。由谱演算，
$$
 \begin{aligned}
 \|(1-C)^{-1/2}G\|^2
      &=\|G\|^2+\langle G,CG\rangle+
                                  \|(1-C)^{-1/2}CG\|^2,\\
 \langle G,CG\rangle
      &=2\Re\iint e^{s+t}J_0(2\sqrt{st})
                           \langle E_A(s)\eta,E_B(t)\eta\rangle ds\,dt .
 \end{aligned}                                                       \tag{3}
$$
第二行一般按有界窗极限。有稍大曲率指数图时可绝对积分。特别第一行中最后一项非负，保留两侧高次相互作用。

采用 Laplace 变换 $\widehat h(z)=\int_0^\infty e^{-zs}h(s)ds$，在右半平面 Hardy 范数取 $dy/(2\pi)$。由 12 [两端插值 (3)][dilation]，$\widehat{\mathcal B h}(z)=z^{-1}\widehat h(1/z)$。令 $\mathscr S$ 为 $e^{-zA} H^2$ 与 $e^{-B/z} H^2$ 的交。可将 (1) 写成
$$
 \boxed{\qquad
    \|\Delta_D^{1/4}\xi\|^2=
                      2\min\{\|F\|_{H^2}^2:F\in\mathscr S,\ F(1)=\eta\}.
             \qquad}                                                \tag{4}
$$
为证，写
$$
                 F(z)=\frac{\eta-(z-1)\widehat h(z)}{z+1}.
$$
这是 $F(1)=\eta$ 的一般形式，因为 $(z-1)/(z+1)$ 是一阶 Blaschke 因子。两项正交，常值分子那一项的范数平方为 $\|\eta\|^2/2$。作 Laplace 反演，$F$ 的原像在 $s<A$ 上为零等价于 $h=e^s\eta$ 在该处成立。详细地逐谱点取 $a$，要求
$$
    h(s)=e^{-s}\eta+2\int_0^s e^{r-s}h(r)dr,\quad 0<s<a ,
$$
该 Volterra 方程的唯一解就是 $e^s\eta$。对 $z^{-1}F(1/z)$ 作相同计算，$h$ 换成 $-\mathcal B h$。这就得到 (4)。这也是 06 [双条带 (3)][hardy]在中点评价的表达，未用模时间的 Taylor 展开。

## 同时谱

若 $A,B$ 强对易，联合谱上两份标量因子为 $e^{-az},e^{-b/z}$，交恰为两者乘积的像。可先取 $A+B\le j$，在 $|z|\ge1$ 提出第一份再消第二份，反区先提第二份，所得全纯商的两片 Hardy 上盖都只多付 $e^j$。在虚轴上等距，最后撤谱截断。这给
$$
              \|\Delta_D^{1/4}\xi\|^2=\|e^{A+B}\eta\|^2.              \tag{5}
$$
更一般地把 (1) 右边看作纯算子泛函，允许取任意非负强对易对。最小原像在右半平面为
$$
      \widehat h(z)=\frac{\eta}{z-1}
           -\frac{2e^{-zA-B/z}e^{A+B}\eta}{(z-1)(z+1)} .
$$
这是在 (4) 的交中取 $F(z)=2 e^{-zA-B/z}e^{A+B}\eta/(z+1)$ 得到的。$A=B$ 为高角共同极限，和 12 [共向极限 (1)][limit]一致。仅有强预解收敛不能自动对 (2) 的无界逆取极限。

[dilation]: ../../20261212-ising-12-scale-flow/dilation.md
[intersection]: ../../20261211-c4-06-exterior-response/disk/intersection.md
[hardy]: ../../20261211-c4-06-exterior-response/disk/hardy.md
[limit]: ../../20261212-ising-12-scale-flow/limit.md
