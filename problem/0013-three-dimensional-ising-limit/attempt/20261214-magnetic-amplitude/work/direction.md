# 用三个互离小球读原格实际选择的方向

本页补充[两中心和三中心](table.md)。那里给全部三次谱，本页只读实际靠近固定端的方向。采用[横面稿 (2)–(8)](layer.md)、[逐步速度](speed.md)、[剪切定标 (1)–(4)][unit]、[局部 Ward 余量 (3)][force]、[分离的归一化插入][peak]及各自候选前提。始终在同一临界原格工作。假定慢支，$u$ 是 $x_j/\|x_j\|$ 的极限。给出一种只在有限区域读到六阶磁矩的办法，同时得到 $c(u)$ 和 $C(u,u,u)$。若有快支，已有纯幂，无须读两个比。

## 有限模板与一次校准

在格站 $z$，写 $P_i,\bar P$ 如[固定定标][unit]。令
$$
 \begin{aligned}
   F_{ij}(z)&=\sigma_z\sigma_{z+e_i+e_j}
                         -\sigma_{z+e_i}\sigma_{z+e_j},\\
   \bar F_{ij}(z)&=\tfrac14\sum_{p,q=0}^1 F_{ij}(z-p e_i-q e_j).
 \end{aligned}
$$
对光滑紧支三维向量场 $v$ 及格中心 $a$，导数均在 $(z-a)/R$ 取值。设
$$
 \begin{aligned}
    L_R(v;a)&=3\sum_z\sum_i(\partial_i v_i)(P_i(z)-\bar P(z)),\\
    N_R(v;a)&=3\sum_z\sum_{i\ne j}(\partial_i v_j)\bar F_{ij}(z).
 \end{aligned}
$$
取非负光滑径向概率窗 $\phi$，支在充分小的固定半径 $\epsilon$ 球内。取
$v_0=(\partial_2\phi,-\partial_1\phi,0)$，
$v=\phi e_3$，$\psi=\partial_3\phi$，$b=e_1+e_2$。在校准远端只用一枚 $J=P_1-P_2$。定义
$$
  q_R=-\frac{E[L_R(v_0;0)J(R b)]}{E[N_R(v_0;0)J(R b)]},
      \qquad Z_R(a)=L_R(v;a)+q_R N_R(v;a).                         \tag{1}
$$
这里 $Z_R(a)$ 专指本页的一份键读数。$R$ 为大偶整数。下列公式中 $\epsilon$ 可取任何使所列四个固定几何积分非零、且小于 $1/10$ 的数。

确实，记 $q=l_D/l_F$。在各自小球外有固定正间隙的预测二次范数中，由[局部 Ward 式 (3)][force]，
$$
       L_R(v;a)+q N_R(v;a)
          =l_D \sum_z (\operatorname{div}v)((z-a)/R)\,A_R(z)
                                +O(R^{-\tau_0}),\qquad \tau_0>0 .   \tag{2}
$$
$A_R$ 是该稿的幂宽迹单元。因 $B_{ii}=-(P_i-\bar P)/l_D$，$B_{ij}=-\bar F_{ij}/l_F$，左边为 $-3l_D$ 倍无迹部分的梯度配对。$v_0$ 的散度为零。$J(R b)$ 先预测至自己周围的分离小壳，二次范数为 $O(R^{-3})$。两份给定各自外壁的预测可同时代入，因两小盒不交。故
$$
      E[(L_R(v_0;0)+q N_R(v_0;0)) J(R b)]=O(R^{-3-\tau_0}).
$$
另一方面 $R^3 E[L_R(v_0;0)J(R b)]$ 的极限为某个非零常数乘
$$
       \int \partial_{12}\phi(x)\,K(b-x)\,dx,\qquad
 K(y)=|y|^{-6}\operatorname{Tr}(H I_y H I_y),\quad
 H=\operatorname{diag}(1,-1,0),\quad I_y=I-2 yy^\top/|y|^2 .
$$
这是固定端[非零应力][stress]的二点式与剪切定标。对 $y_3=0$，
$K(y)=-2|y|^{-6}+4(y_1^2-y_2^2)^2|y|^{-10}$，$\partial_{12}K(b)=-4$，故充分小的窗给非零积分。因此 (1) 的分母最终非零，$q_R=q+O(R^{-\tau_0})$。由普通窗的有界预测，(2) 允许直接换 $q_R$，无需事先知道任一剪切单位。

## 两枚纯数和磁配对

写 $e=e_3$。$x_i$ 分别取 $0,e,3e$，只取两项时用头两个。定义
$$
 \begin{aligned}
   k_2&=-\iint\psi(y_1)\psi(y_2)
                    |x_1+y_1-x_2-y_2|^{-6}\,dy_1dy_2,\\
   k_3&=-\int \prod_{i=1}^3\psi(y_i)
             \prod_{1\le i<j\le3}|x_i+y_i-x_j-y_j|^{-3}
                                         \,dy_1dy_2dy_3,\\
   k_m&=-\int\psi(y)
       |e+y-e_1/2|^{-3}|e+y+e_1/2|^{-3}\,dy .
 \end{aligned}
$$
在窗趋向点时三者分别趋于 $42,5/54,-6(5/4)^{-4}$。第二个数可对 $[ab(a+b)]^{-3}$ 在 $a=1,b=2$ 施加 $-\partial_a^2\partial_b+\partial_a\partial_b^2$ 得到。取 $k_2,k_3>0,\ k_m<0$ 的固定窗。令
$$
 \begin{aligned}
   X_2(R)&=-E[Z_R(0)Z_R(R e)]/k_2,\\
   X_3(R)&= E[Z_R(0)Z_R(R e)Z_R(3R e)]/k_3,\\
   X_m(R)&=\frac{ E[Z_R(R e)\sigma_{R e_1/2}\sigma_{-R e_1/2}]}
                         {k_m E[\sigma_{R e_1/2}\sigma_{-R e_1/2}]} .
 \end{aligned}                                                       \tag{3}
$$
只取离散站和有限格片。以 $w_j=|f(x_j)|$ 表[横面稿](layer.md)的步速，$\tau=\log B$，$R_j\le R<R_{j+1}$，$a_R=l_D w_j/\tau$。则
$$
 \boxed{\begin{aligned}
         X_2(R)&=a_R^2(1+o(1)),\\
         X_3(R)&=a_R^3(C(u,u,u)+o(1)),\\
         X_m(R)&=a_R(c(u)+o(1)).
 \end{aligned}}                                                       \tag{4}
$$
所以后两者除以 $X_2^{3/2}$、$\sqrt{X_2}$，分别给选中方向上的两枚系数。$\ell=3$ 当且仅当第一个比值有非零极限，此时极限必负，且
$$
 \boxed{\displaystyle
     \lim_{R\to\infty}\frac{\log(R^\Delta\sqrt{G(R)})}{\log\log R}
                =\lim_{R\to\infty}\frac{-2 X_m(R) X_2(R)}{X_3(R)} .}  \tag{5}
$$
右侧不用输入 $\Delta$ 或 $l_D$。左侧极限为零不排除更低阶的迭代对数。

## 符号和多端传递

按[逐步速度 (4)](speed.md)，$f(x_j)/w_j\to-u$。按[横面稿 (5)](layer.md)的正源约定，迹插入除以 $w_j$ 的极限是 $-O_u/\tau$。故 (2) 在除以 $a_R$ 后的分离配对极限是
$$
                     -\int\psi(y) O_u(x+y)\,dy,\qquad a=Rx .
$$
因 $w_j\gtrsim j^{-2}$，严格幂误差都可吸收。由[横面稿 (3)–(5)](layer.md)外壁上的预测除以步速后二次范数一致有界。对两端或三端配对，先将各自的预测同时代入，把每份代表分配到互不相交的小壳。给定球壁后的条件独立允许同步替换。沿任意子列取这些二次有界代表的弱极限，再用[分离密度强收敛][strong]把乘积一起传给极限。具体可先将联合相对密度按分离区域逼近成有限个张量积，误差由各自边际二次范数的乘积支付。更明确地，分离三端的两个预测的乘积，在剩余一端的外域上具有一致二次上盖，由这两个预测之间相对密度有界。先对第一端的弱代表用核强收敛，条件到外域后的强收敛允许将这一端近似为极限的固定有界局部柱函数。保持其它端不动，误差用上述乘积二次上盖支付。再对第二、三端依次作此替换，每次先固定先前选定的柱函数，最后在极限中按相反次序撤去近似。小壳间可留任意充分大的固定相对间隙。分离插入唯一，故每条子列给出同一答案。这证明 (4) 前两行。最后一行先将两枚原格磁点各投至自己的小壳，按[磁点格差][pin]用固定窄窗逼近并传到极限。两点距离一，分母恰消除磁单位，所得三点积分即 $k_m c(u)$。

当 $\ell>3$，[二次项 (7)](layer.md)给 $C^\sharp(u,u)=0$。当 $\ell=3$，同稿 (8) 给 (5) 及符号。因此 (4) 另有一个实用的检查，在 $c(u)$ 很小的情况下，可先由三枚剪切的配对判断是否落在二次慢支。本页没有得出实际原格的 $X_m/\sqrt{X_2}$ 必趋零。

[unit]: ../../20261212-ising-trace-ward/unit.md
[force]: ../../20261212-ising-trace-ward/force.md
[stress]: ../../20261211-conformal-locality/radial/coefficient.md
[pin]: ../../20261212-ising-trace-ward/pin.md
[peak]: ../../20261211-conformal-locality/choice/drift/peak.md
[strong]: ../../20261211-tangent-uniqueness/box/kernel.md
