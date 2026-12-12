# 首根有余量时两点由两处局部响应支付，分段增长只付一次常数

ising-max-04（t180），Lacia。候选。用本端[共同外标 (1)–(3)](harnack.md)（6fa2cc58）、[一层 (1)](moment.md)（f2248b16）、01 [删根 (4)](../../20261211-c4-01-dilation-order/covariance/incidence.md)（545845c2）。以下只作单场比较。

## 任意两点

取题定实际磁切线任意正单位，非负有界紧支体窗 $v$ 满足 $F(v)\le1-d$，$0<d<1$。$x\ne y$，$R=|x-y|_\infty$，写
$$
              h_{x,R}=h_x(v|_{Q_R(x)}),\qquad h_x=D_x J.
$$
则
$$
 \boxed{\begin{aligned}
   \Gamma_{xy}(v)&\asymp_d g_R^2 h_{x,R} h_{y,R},\\
   0\le D_y\log h_x(v)&\le C_d g_R h_{y,R}.
 \end{aligned}}                                                     \tag{1}
$$
$R$ 可在局部响应中换成任意预定倍数，因 $J(v|_B)\lesssim_d|v|_B\lesssim_d1/g_B$，此处 $g_B$ 指取盒半宽的二点根。于是 $L_R(x;v)\asymp_d h_{x,R}$。注意 $h_x(v)$ 本身仍可能比局部量大任意倍。

取 $a,b$ 分别在 $Q_{R/8}(x),Q_{R/8}(y)$ 均匀抽点。由正分式 $q_a(v)\lesssim_d G(a,v)$ 的点标版，平均后
$$
             E_a q_a(v)+E_b q_b(v)\lesssim_d g_R .
$$
近处先积标，真空核可积；外圈每个二幂半宽 $s$ 至多付 $C g_s$，用球质量界和滑动幂求和。又两枚局部 $h_{a,R},h_{b,R}$ 的体积平均均至多 $C_d$。确实按单调性以 $Q_{2R}(x)$ 或 $Q_{2R}(y)$ 为底表宿主，对归一体积概率除以 $C g_R$ 作方向，可在固定正长度上加量仍保持首根余量，按正系数和单腿上盖即得。故可选一对使
$$
        |a-x|_\infty, |b-y|_\infty\ge R/16,\qquad
         h_{a,R}+h_{b,R}\le C_d,\quad q_a(v)+q_b(v)\le C_d g_R .
$$
于是 $c g_R^2\le\Gamma_{ab}\le G_{ab}+q_a q_b\le C_d g_R^2$。用共同外标 (3) 第三行，先将 $a$ 换成 $x$、再把 $b$ 换成 $y$，得 (1) 第一行。又由该式第二行 $h_y(v)/h_x(v)\asymp_d h_{y,R}/h_{x,R}$。代入
$D_y\log h_x\le2\sqrt{\Gamma_{xy}h_y/h_x}$ 即得 (1) 末行。

## 外点看增删

记 $Q_r=Q_r(o)$。若 $b\le v$ 支在 $Q_r$，$|y-o|_\infty=s\ge2r$，则
$$
       \boxed{\qquad
              0\le\log\frac{h_y(v)}{h_y(v-b)}
                      \le C_d (g_s/g_r)^\theta ,
                              \qquad \theta=\theta(d)>0 .
                 \qquad}                                         \tag{2}
$$
在 (1) 沿 $b$ 积分，用 $h_{x,|x-y|}\le h_x(v|_{Q_{4s}})$，得上盖 $C_d g_s D_bJ(v|_{Q_{4s}})$。按 09 [边层 (3)](../../20261211-ising-c4-09/projection/rim.md)（702a92c0），最后的方向导数至多 $C_d |b|^\theta(1/g_s)^{1-\theta}$。用 $|b|\lesssim1/g_r$ 得 (2)。同法只取固定倍间隔给出删去不碰 $y$ 的整个同尺度盒只收一个固定倍数，无关更外层的放大。

## 内点看分段

令 $0<r<R$。在同一 $v$ 中有
$$
    \boxed{\quad
       h_o(v|_{Q_R})
        \asymp_d h_o(v|_{Q_r})\,
                        h_o(v|_{Q_R\setminus Q_r}).
          \quad}                                                    \tag{3}
$$
常数不读 $R/r$。取 $|y-o|_\infty=3r$。$V=v|_{Q_R}$，$k=v|_{Q_R\setminus Q_r}$。按 (2)，$h_y(V)\asymp_d h_y(k)$。对 $V,k$ 分别用共同外标 (3) 第二行，把局部半宽换成 $r$。此时两份 $y$ 处限制相同，$o$ 在 $k$ 中的局部读数为一，在 $V$ 中的为 $h_o(v|_{Q_r})$，即得 (3)。这只给任意一处分段的统一误差，不主张任意多段的乘积只付一个常数。另有
$$
    \boxed{\quad
       q_o(v|_{Q_R})-q_o(v|_{Q_r})
           \asymp_d\int_{Q_R\setminus Q_r} g_{s(y)}^2
              h_o(v|_{Q_{s(y)}})
              h_y(v|_{Q_{s(y)}(y)\cap Q_{s(y)}})\,dv(y),
                  \quad s(y)=|y-o|_\infty .
          \quad}                                                    \tag{4}
$$
这是在新增面用 (1) 第一行和径向积分。可把最后一项在同尺度上放大取上盖。
