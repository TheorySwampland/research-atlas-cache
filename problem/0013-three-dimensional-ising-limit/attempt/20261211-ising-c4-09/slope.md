# 实外场下远端磁响应的导数

本端 ising-c4-09。采用 [三阶稿 (1)、(6)](third.md) 和 [t13s 远端磁荷](../20261211-tangent-uniqueness/transport/charge.md) 的极限定义。原格先在真实无限自由态上取任意有限实场 $h$，$Q(h)$ 为远端磁荷，$b_i(h)=\partial_i Q(h)$。以下不含硬钉。

## 同一背景的三条上界

写 $G_{ij}$ 为零场二点，$\Gamma_{ij}$ 为当前实场的截断二点。则 $0\le b_i\le1$，且
$$
 \boxed{\displaystyle
    \frac{|\partial_j b_i|^2}{4}
       \le\min\big\{
         b_i b_j(G_{ij}-\Gamma_{ij}),
         \ \Gamma_{ij} b_j(1-b_i),
         \ \Gamma_{ij} b_i(1-b_j)
                 \big\}.}                                        \tag{1}
$$

事实上在三阶稿 (1) 中依次令三个标记中的一个为远站 $y$，同除 $G(0,y)^2$，送 $|y|\to\infty$。有限支撑读数的远端矩极限直接给
$$
 \Gamma_{iy}/G(0,y)\to b_i,\qquad
 \kappa_{ijy}/G(0,y)\to \partial_j b_i .
$$
只需对有限多自旋图样的概率分别使用定义。未将任意有号实场下的 $\Gamma$ 替换成零场核。固定 $b_i,b_j$，取关于 $\Gamma_{ij}$ 的最佳上盖，还得
$$
       \frac{|\partial_j b_i|^2}{4}
                   \le G_{ij} b_i b_j(1-\max(b_i,b_j)).
                                                                    \tag{2}
$$
若 $b_i\ge b_j$，用 (1) 的第一项和第二项，以 $\Gamma_{ij}=b_i G_{ij}$ 为分界即可。去掉 $b$ 因子只给 [t13v 梯度稿 (3)](../20261211-ising-kac-fold/derivative.md) 的量级。当 $h=t e_i$ 且 $j=i$ 时，$b_i=1-m_i^2$，$\partial_i b_i=-2m_i b_i$，三项均为等号。

## 延展窗与积分

在任一实际切线 $X$ 的实窗指数倾斜下，取紧支非负光滑概率窗 $f,g$，令
$$
      b_f=DQ_X(h)[f],\quad k=K_X(f,g),\quad c=\Gamma_h(f,g).
$$
按上节使用三阶稿 (6) 在格上先将第三个窗送到无穷远。两个格窗的站权取和为一的格胞积分，$h$ 的站权另乘 $u_s$。磁荷除以 $u_s$ 后换为 $Q_X$，二阶导数带 $u_s$，协方差带 $u_s^2$，正好匹配。按 [磁荷与指数矩传递](limit.md) 取格极限，得到 (1)、(2) 对应的窗版本，其中 $G_{ij},\Gamma_{ij}$ 换为 $k,c$，并将 $\partial_j b_i$ 换为 $D^2Q_X(h)[f,g]$。实背景 $h$ 可有任意符号。

特别地令 $h(t)=h+t g$，对任意 $s<t$，
$$
 \begin{aligned}
 |\sqrt{1-b_f(t)}-\sqrt{1-b_f(s)}|
    &\le\sqrt{\big(Q_X(h(t))-Q_X(h(s))\big)
              \big(m_f(t)-m_f(s)\big)},\\
 |\arcsin\sqrt{b_f(t)}-\arcsin\sqrt{b_f(s)}|
    &\le\sqrt{k(t-s)\big(Q_X(h(t))-Q_X(h(s))\big)} .
 \end{aligned}                                                      \tag{3}
$$
$m_f(t)$ 表 $h(t)$ 下 $X(f)$ 的磁化。首式用 (1) 第二项，末式用 (2)。对根号先加正则项 $\epsilon$，对反正弦先把参数 $b$ 换成 $(b+\epsilon)/(1+2\epsilon)$，导数分母分别为 $2\sqrt{1-b+\epsilon}$、$2\sqrt{(b+\epsilon)(1-b+\epsilon)}$。分别积分、Cauchy–Schwarz 后去正则项。首式同样适用于任意由一端到另一端的有序线段。

这两项控制同一律在实源空间的变化。要用于 [t13v 同源交叉 (4)](../20261211-ising-kac-fold/crossing.md)，仍缺不同尺度读数之间的比较。
