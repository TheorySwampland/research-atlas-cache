# 最低半径以前的网宽损失，同时读全部内标

ising-max-04（t180），Lacia。候选。用 09 [最低半径 (1)–(5)](../../20261211-ising-c4-09/projection/trough.md)（23f75239）、[共同孔 (1)–(4)](../../20261211-ising-c4-09/projection/commonhole.md)（fcb7bd89）、[原格法向 (1)](../../20261211-ising-c4-09/projection/grid.md)（ce6d9a5b）、本端[局部权 (2)–(3)](harnack.md)（6fa2cc58）、[一阶响应 (4)](moment.md)（f2248b16）、[预算稿](budget.md)（4daceb07）。本页 (1)–(4) 不用严格三次差。最后的 (5) 才用[相对退步 (1)](expense.md)。

## 最低半径给的导数上盖

两张实际切线的真格首根比极值表 $F_Z(z)=F_W(w)=1,\ w=\rho z$，二点根全尺度一致可比，$g=g_Z$，网宽 $l$。按 09 最低半径稿选 $Z$ 的 $x,r$，$l\lesssim r$。记 $f_Z=z,f_W=w$。对固定 $A\ge1$、任一侧 $U$ 和非负下表 $u\le f_U|_{Q_{Ar}(x)}$ 设
$$
          L^{U}_{s}(y;f_U)=
          \frac{h_y^U(f_U|_{Q_s(y)})}
                     {1+g_U(s)^2 J_U(f_U|_{Q_s(y)})^2}
$$
沿用恰根延拓。则
$$
 \boxed{\begin{aligned}
   L_r^{U}(y;f_U)&\lesssim_A g_l/g_r
        &&(y\in Q_{Ar}(x)\ \text{且在有源格}),\\
   \frac{D_u J_U(u)}{1+g_r^2 J_U(u)^2}
               &\lesssim_A (g_l/g_r)^{1-\eta}
                                 \min\{J_U(u),1/g_r\},
 \end{aligned}}                                                    \tag{1}
$$
$\eta>0$ 为一阶响应 (4) 的固定指数。第一行小侧不需有源格。第二行允许每行独立选 $u$，不必在 $Q_{Ar}$ 中保持任何原格对称性。

对 $Z$ 固定上述 $y$，取 $Y_y(s)=g_s L_s^Z(y;z)$ 的任意最低点。由最早条件它在 $r/2$ 以后；由最低半径 (2) 首行及固定倍比较，任意 $s>0$ 均有
$$
                 Y_y(s)\gtrsim_A Y_y(r).                           \tag{2}
$$
同格密度上盖和局部权的固定倍夹层给 $L_l^Z(y;z)\lesssim1$，代入 $s=l$ 即得小侧。大侧用原格法向 (1) 最后一行。$r$ 至多为宿主边长的固定倍。

对 $u$ 用半宽 $2Ar$ 的相应局部权及包含单调，
$$
      H(y)=\frac{h_y^U(u)}{1+g_r^2 J_U(u)^2}
               \lesssim_A L^{U}_{r}(y;f_U)
               \lesssim_A g_l/g_r\qquad(du\text{ 几乎处处}).
$$
这里可以将 $u$ 扩大到以 $y$ 为心、半宽 $2Ar$ 的全限制，权 $W$ 与所用分母倒数可比。对 $H^\eta$ 积分用一阶响应 (4) 的两行取小，将余幂用上确界，即得 (1)。恰根由 $b u$ 送 $b\uparrow1$。

## 任意方向的损失

对 $0\le a\le u$ 且 $J_U(u)<\infty$，从 $u$ 减去 $a$，有
$$
 \boxed{\quad
   \arctan(g_r J_U(u))-\arctan(g_r J_U(u-a))
        \lesssim_A g_l |a|,\qquad
   \arctan(g_r J_U(u))-\arctan(g_r J_U(e^{-t}u))
       \lesssim_A t (g_l/g_r)^{1-\eta}\min\{1,g_r J_U(u)\}.
      \quad}                                                       \tag{3}
$$
第一项沿 $u-ba$ 用 $H$ 的上盖积分。第二项用 (1) 于 $e^{-b}u$，$0\le b\le t$，$t\ge0$。恰根继续由极限成立。

在共同孔 (1) 的 $h_U$ 上，$g_r J_U(h_U)\asymp1$，不用反正切也可读 (3)。所以若
$$
       (1-\rho)(g_l/g_r)^{1-\eta}\longrightarrow0 ,
$$
则 $Z$ 侧内表由 $z$ 退到 $w$ 的磁荷相对损失消失。反过来若损失有正下盖，则由滑动幂的上指数 $\beta$，
$$
               r/l\gtrsim (1-\rho)^{-1/[\beta(1-\eta)]}.           \tag{4}
$$
同一 $r$ 单位下的任意固定半径也有 (3)，常数允许依赖该半径。$r$ 为最低点的半径，与共同孔最后的单位只差固定倍。

## 在更小的盒子上找到损失

另有相对退步稿的全部前提。若 $u\le f_U|_{Q_{Ar}}$，$t\downarrow0$ 且 $J_U(u)-J_U(e^{-t}u)\ge\epsilon J_U(u)>0$，$g_r J_U(u)\le B<\infty$，则存在边长 $s\le2Ar$ 的立方 $P$，满足
$$
   \boxed{\quad
      T_P(u|_P)\ge\tau,\qquad
    \arctan(g_s J_U(u|_P))-\arctan(g_s J_U(e^{-t}u|_P))
                        \ge c_{A,B,\epsilon}>0 .
     \quad}                                                        \tag{5}
$$
确实可在相对退步 (1) 取 $v=u$，顶盒半宽 $Ar$，原损失换成 $p$ 仍有固定相对下盖，右侧的 $t$ 趋零，故有上式。这一结论也可把两处 $u|_P$ 换成 $f_U|_P$，依该稿 (2)。此时 $P$ 上的 $T_P$ 只有下盖，不断言上盖。若另知所有较大半径上 (3) 足以给出小量，(5) 才能强制选到更小的 $s$。
