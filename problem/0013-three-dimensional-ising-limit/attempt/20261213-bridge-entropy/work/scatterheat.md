# 升温和降温的压力首项，含白噪声临界情形

## 1　不假设存在热临界指数

用[体压力 (1)–(7)](scatterbulk.md)的全部候选，再用[热场的两个分支 (1)–(3)][energy]。以下为原格纸面候选，量词是**全部**充分小的正、负实 $t$。设
$$
 \begin{gathered}
   F(t)=p(\beta_c+t,0)-p(\beta_c,0)-te_c,\quad
   H_R=\sum_{s\le R,\ s\ {\rm dyadic}}s^3 p_s^2,\qquad
   \ell_R^2=R^3p_R^2/H_R .
 \end{gathered}
$$
$t$ 是无量纲键耦合的变化。选 $R$ 使 $|t|R^3p_R\asymp1$，可约定为使乘积首次超过一的二幂，滑动幂保证这个选择。本文 $\ell_R$ 只表热涨落比。保留体压力稿的 $D_R$，即**一只边长 $R$ 立方内三向键能量和的临界方差除以 $R^3$**。

**定理。** 有
$$
 \boxed{\begin{aligned}
    F(t)&\asymp t^2 H_R,\qquad D_R\asymp H_R,\\
    F(t)&=\tfrac12 t^2 D_R+O(R^{-3}),\\
    \partial F(t)&=tD_R+O(|t|H_R\,\ell_R).
 \end{aligned}}                                                    \tag{1}
$$
末式适用于任一次梯度。并且 $\operatorname{sgn}(t)\partial F(t)\asymp |t|H_R$。若沿一列 $\ell_R\to0$，则有具体的**同系数**渐近
$$
  \frac{2F(t)}{t^2 D_R}=1+O(\ell_R^2),\qquad
  \frac{\partial F(t)}{t D_R}=1+O(\ell_R).                          \tag{2}
$$
特别允许 $H_R$ 发散但单一末档在其中所占比例趋零。此时只用末档 $R^3p_R^2$ 替代 $D_R$ 会给出错误阶。若 $\ell_R$ 远离零，(1) 中的绝对误差可与首项同阶，此时余项自身由[体压力稿 (7)](scatterbulk.md)取极限。

## 2　严格下界

对有限键表的实变化，任意两枚键能量的协方差在零磁场下非负，只要剩余键强非负，由 GKS。把大立方拆成几个不交的键组，同时将各组沿 $t$ 的同号方向改变，两个剂量的混合二阶导非负，因为乘上的系数积是 $t^2$。从各剂量零处积分再逐组相加，得
$$
   F(t)\ge r^{-3}\log E_c
           \exp\left(t\sum_{e\in C^{(r)}}\varepsilon_e\right)       \tag{3}
$$
对任一边长 $r$ 及 $|t|<\beta_c$ 成立。与体压力稿一样，先平铺大盒再取热力学极限。这里不需要在降温相选择某一真空。

$D_r\asymp H_r$ 由[白噪声稿 (1)][energy]同一壳求和。上界把逐起点求和扩大到整只距离盒，下界只取中间半盒和距离至多 $r/4$ 的壳，用非负性及对角。$H_r$ 与 $H_{r/4}$ 可比。对 $|t|r^3 p_r\le c_0$，
$$
    \log E_c\exp\left(t\sum_{e\in C^{(r)}}\varepsilon_e\right)
       =\tfrac12 t^2r^3 D_r+O\left((|t|r^3p_r)^3\right).             \tag{4}
$$
这是[热对收缩 (2)][pair]在一只单位立方的 Cauchy 估计，减掉全方差后一次、二次系数均为零，热单位与 $1/p_r$ 可比。由 $r^3p_r^2\le C D_r$，取 $c_0$ 充分小即得到正下界。取 $r=\lfloor\epsilon R\rfloor$，用热上指数小于二，固定充分小的 $\epsilon$ 即可。$H_r\asymp H_R$，故 (3) 证明第一行的压力下界。

上界和精确误差由[体压力 (4)](scatterbulk.md)直接给出，因 $t/z_R$ 在有界集，$R^{-3}\asymp t^2 H_R\ell_R^2$。特别这给出临界点压力可微且导数为 $e_c$，由滑动下指数 $d_->1$ 和 $|t|R^3p_R\asymp1$ 有 $|t|H_R\to0$（也可将各档 $s^3p_s^2$ 除以 $R^3 p_R$，用 $p_s\lesssim s^{-d_-}$ 及 $s^3p_s/(R^3p_R)\lesssim(s/R)^{3-d_+}$ 求和）。

对次梯度，用**同一 $R,D_R$**在 $t$ 和 $t\pm a|t|$ 作 (1) 的二次近似，体压力上界允许任意 $0<a\le1/2$。差商误差至多
$$
             C|t| H_R (a+\ell_R^2/a).
$$
取 $a=\min(1/2,\ell_R)$ 得末式。次梯度绝对值下盖由凸性和 (3) 得到。(2) 随即成立。没有把一致函数值误差逐点求两次导数。

## 3　临界比热的两种情况

写 $E_x=\sum_{j=1}^3\varepsilon_{(x,x+e_j)}$，则
$$
       D_R=\sum_{n\in\mathbb Z^3}
             \prod_{i=1}^3(1-|n_i|/R)_+\, E_c(E_0 E_n).
$$
故其单调极限为临界能量易感率 $D_\infty$，允许无穷。有限时 $R^3p_R^2\to0$，因 $H_\infty<\infty$ 和相邻倍率比较。(2) 给出普通二阶 Taylor 项和两侧相同的一阶导数斜率 $D_\infty$。无限时 (1) 给出两侧斜率均趋于正无穷，并给所有小 $t$ 的量级。没有判定哪一支真实发生。

作为条件推论，若 $p_s\asymp s^{-h}$，$1<h<2$，则 $h<3/2$ 时 $F(t)\asymp |t|^{3/(3-h)}$，$h=3/2$ 时 $F(t)\asymp t^2\log(1/|t|)$ 且 (2) 成立，$h>3/2$ 时 $F(t)\sim D_\infty t^2/2$。不把这些额外幂假设带进 (1)。对每枚实际切线，下一页的[尺度关系](scatterchange.md)在临界幂处还能给出**对数项的系数**。

[energy]: ../../20261211-tangent-uniqueness/scale/energy.md
[pair]: ../../20261212-ising-cft-independent/pair.md
