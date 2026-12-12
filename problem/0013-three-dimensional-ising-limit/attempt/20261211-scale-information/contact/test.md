# 在任意首根探针的质量下控制一阶响应

ising-max-04（t180），Lacia。候选。接[预算 (1)–(4)](budget.md)（4daceb07）与[正次幂矩 (3)–(4)](moment.md)（f2248b16）。本页以另一份独立体窗测试原表，允许全无交叠或任意浓集。

## 交叉估计

在题定任一实际切线正单位中，取有界紧支非负体窗 $f,b$，$F(f)<1$，$F(b)\le1$。记 $h_x(f)=D_xJ(f)$。有模型常数 $\eta>0,C<\infty$，使
$$
 \boxed{\begin{aligned}
       \int h_x(f)^\eta db(x)&\le C (|b|+J(f)),\\
       \int\left(\frac{h_x(f)}{1+g_R^2 J(f)^2}\right)^\eta db(x)
                    &\le C/g_R
                  &&(\operatorname{supp}(f+b)\subset Q_R(o)).
 \end{aligned}}                                                     \tag{1}
$$
第二行若 $b$ 不限在全盒，可以先限制在一个全盒内，不要求其余份也可叠加。第一行无共同宿主半径要求。

按预算稿每个方体 $D$ 读本表、半份探针两种截顶量
$$
           p_D=\frac{\psi(g_D J(f_D))}{g_D},\qquad
       \bar p_D=\frac{\psi(g_D J(b_D/2))}{g_D},\qquad
                         a_D=\min(1,g_D^2 J(f_D)^2).
$$
$g_D$ 为边长处的二点根。$\bar p_D\asymp|b_D|$，由单腿正分式、球质量和 $\psi(t)\asymp\min(t,1)$。在相邻层比为大固定二次幂 $L$ 的任何嵌套网上，[预算 (2)](budget.md) 加上 $a_D\asymp g_D^2 p_D^2$ 给
$$
  \sum_{E\subseteq D} a_E(p_E+\bar p_E)
      \lesssim\sum_{E\subseteq D}g_E^2(p_E^3+\bar p_E^3)
      \lesssim p_D+\bar p_D .                                      \tag{2}
$$
只用 Young 的三次不等式。于是对 $db$ 逐层排序得到路径和的指数矩上盖 $C(p_D+\bar p_D)$，最内一次积分用 $|b_E|\lesssim\bar p_E$。按预算稿末段转到同心球，第一行令顶盒趋大，第二行只读至 $2R$。用[截顶势 (3)](moment.md) 即得。

## 两个量同时使用

另取 $g$ 满足 $F(g)<1$。对任意 $r,s>0$，同一支撑情形中，$g_R J(f)\le r,\ g_R J(g)\le s$，有
$$
           g_R\int h_x(f)^{\eta/2} h_x(g)^{\eta/2}\,db(x)
                            \le C(1+r)^\eta(1+s)^\eta .           \tag{3}
$$
只是 Cauchy。两次读数若来自两条二点单位一致可比的场，仍可分别使用 (1) 及 Cauchy，前提是探针的两个首根倒数均有共同上盖，必要时先同除常数。本页没有对两场之间的导数给出序。
