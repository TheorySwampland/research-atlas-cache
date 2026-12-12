# 任意窄的首根区间足以作相邻倍率检验

Lacia，`ising-01`。候选。用[截顶传递 (3)](cap.md)代替[包络稿 (5)](../motion/envelope.md)所需的全排名方差积分。保持题定三维临界最近邻无限体积自由态。本稿只用首根后的一枚交错根作齐次读数。对固定的非零正窗，有效区间可以任意窄，给出的线性余量与区间相对宽度同阶。完整 C 尚缺所需的余量上盖。

## 一枚交错根

取非负非零光滑紧支体窗 $f$，下文常数允许依赖 $f$。设 $Z$ 为实际磁切线的任意正倍数。写
$$
     y_{j,Z}=1/\lambda_{j,Z}(f),\qquad
     R_Z(t)=J_Z(t f)/t,\qquad
     R_Z(t_{\chi,Z})=-\chi,\quad
       y_{1,Z}<t_{\chi,Z}<y_{2,Z},\qquad
     T_\chi(Z)=1/t_{\chi,Z}\quad(\chi>0).
$$
按[交错根 (1)](../audit/transfer.md)及[磁荷正谱](../../20261211-scale-rigidity/zero/orthogonal.md#非紧支窗及极点质量)，$R_Z$ 在该间隔内从负无穷严格增至正无穷。$R_{a Z}(t)=R_Z(at)$，故 $T_\chi$ 是正连续一次齐次的场单位读数。

存在 $\delta,c_0,C_0>0$，可取 $\delta<1/2$，使所有此类场及 $\chi\ge C_0$ 都满足
$$
 \begin{aligned}
    y_{2,Z}/y_{1,Z}&\ge1+2\delta,\qquad
       0<t_{\chi,Z}/y_{1,Z}-1\le C_0/\chi,\\
    \frac{c_0}{\chi}
       &\le\partial_{\log\chi}\log T_\chi(Z)\le\frac{C_0}{\chi}.
 \end{aligned}                                                     \tag{1}
$$
确实先用 $F_Z(f)=1$ 规范。按切线紧性、首两根连续与单纯性、[根处严格磁腿](../../20261211-scale-rigidity/zero/remote.md)，第二根一致离开一，第一极点展开为
$$
           R_Z(t)=\frac{p_Z}{1-t}+O_f(1),\qquad p_Z\asymp_f1 .
$$
正则部分及其一次导数在共同小邻域内一致有界。这可用该固定窗的 $M,H$ 和导数在切线上连续及 Cauchy，亦可扣掉正极点后用谱间隙和谱总量。于是 $t_{\chi,Z}=1+p_Z/\chi+O_f(\chi^{-2})$，且 $\partial_{\log\chi}\log T_\chi=\chi/(t_{\chi,Z}R'_Z(t_{\chi,Z}))\asymp_f \chi^{-1}$。换单位保留全部结论。

## 只比较有上限的相对根距

沿用[截顶稿](cap.md)宏观对 $(X,Y)$、任一共同短距极限 $(A,B)$。不要求两者相同。$M(c)$ 只在 $F_Y(v)/\lambda_{k,Y}(v)\le c$ 的正体窗与排名上比较 $\lambda_{k,X}/\lambda_{k,Y}$。$b$ 只取反向首根上确界。令
$$
          u=\min(1,c-1),\qquad \chi=C_f/u,\qquad c>1 .
$$
有只依赖模型及 $f$ 的 $C_f<\infty$ 充分大、$\epsilon_f>0$ 使
$$
  \boxed{\quad
       T_{M(c)b\chi}(A)\le M(c)\,T_\chi(B),\qquad
       \log M(c)-\log\frac{T_\chi(A)}{T_\chi(B)}
          \ \ge\ \epsilon_f u\,\min\{1,\log[M(c)b]\}.
  \quad}                                                            \tag{2}
$$
这里即便 $c$ 接近一，$M(c)$ 也仍允许任意大的排名，只限制相对根距。$C_f,\epsilon_f$ 不依赖场对、二点可比常数或 $c$。同样适用于固定的正光滑紧支窗紧族，闭包不含零。

令 $A'=A/M(c)$，宏观 $X$ 同除。则 $F_{A'}(f)\le F_B(f)$。记 $t=t_{\chi,B}$。由 (1) 先取 $C_f$ 足够大使
$$
           t/y_{1,B}\le1+\tfrac12\delta u,\qquad
           tF_B(f)<c,\qquad
           t<y_{2,A'}.
$$
末项只用 $y_{2,A'}\ge(1+2\delta)y_{1,A'}\ge(1+2\delta)y_{1,B}$。不需要 $B$ 的第二排名在截顶以内。并且磁荷正谱总量为 $\int f$，故
$$
         \frac{J_B(t f/c)}{t}
            \le \frac{\int f}{c(1-(tF_B(f)/c)^2)}
            \le \frac{C'_f}{u}<\chi .
$$
最后一步仍可预先增大 $C_f$。

若 $y_{1,A'}\ge t$，则 $t_{M(c)b\chi,A'}>t$。若 $y_{1,A'}<t$，两边在 $t f$ 正好各过一根，且 $-J_B(t f)>J_B(t f/c)$。由[截顶传递 (3)](cap.md)用所有宏观首根，有
$$
                    J_{A'}(t f)\le M(c)b\,J_B(t f).
$$
故 $R_{A'}(t)\le-M(c)b\chi$，按单调性 $t_{M(c)b\chi,A'}\ge t$。两种情形都给 (2) 第一项。令 $D=M(c)b\ge1$，由 (1) 得
$$
       \log[T_{D\chi}(A)/T_\chi(A)]
                   \ge c_0(1-D^{-1})/\chi
                   \ge c'_0 \min\{1,\log D\}/\chi .
$$
合并即得第二项。

## 膨胀包络

沿用[包络稿 (1)–(7)](../motion/envelope.md)全部前提，包括非定常出口所需的 07 端候选，不用该稿的全排名方差余项。写 $\mathcal K$ 为同一探针方差一定标的实际切线紧集，$S_h X=X(e^h\,\cdot)$，$\sigma_h$ 为再定标的伸缩流。保留二点定义的 $B(h)$ 和最小平均指数 $d$。置
$$
 \begin{aligned}
     m_{c,X}(h)&=\sup_{f,j:\ F_X(f)\le c\lambda_{j,X}(f)}
                             \frac{\lambda_{j,S_h X}(f)}{\lambda_{j,X}(f)},\\
     Q_c(h)&=\sup_{X\in\mathcal K}m_{c,X}(h),\qquad
     w_c(h)=\log Q_c(h)+d h,\\
     d_X(h)&=\min\{1,\log [m_{1,X}(h)m_{1,X}(-h)]\}.
 \end{aligned}
$$
$Q_c$ 不是以同一个固定窗 $f$ 定义，固定窗只用作 (2) 的探针。$m_{1,X}$ 只读首根。全部 $c\ge1$ 均有 $w_c\ge0$。若 Comparator C 失败，则存在 $C,\eta>0$ 使任意 $c>1$ 同时满足
$$
  \boxed{\qquad
       |s-t|\le\eta\quad\Longrightarrow\quad
       w_c(s)+w_c(t)\ge C\min(1,c-1)|s-t| .
  \qquad}                                                          \tag{3}
$$
所以若能找到 $c_i>1,\ 0<|s_i-t_i|\to0$ 使两项和为 $o(\min(1,c_i-1)|s_i-t_i|)$，即可得到 C。$c_i$ 可以趋于一。反之 C 成立时 $w_c\equiv0$。原格读数也可按[包络稿 (3)](../motion/envelope.md)选取，但截顶需按同一子列的 $Y$ 侧极限核对，不能对全上极限分别挑选分母和排名。

**证明。** 在任一场固定步长的比较中，两个截顶参数的参考场为 $X$。反向首根上确界就是 $m_{1,X}(-h)$，由所有正窗保质量伸缩的双射。令 $Z$ 为 $X$ 的任一负端聚点。$S_h Z,Z$ 可作为相应的共同短距极限，两边同时更换一份正单位无碍。故 (2) 给
$$
         \log m_{c,X}(h)-\log\frac{T_\chi(S_h Z)}{T_\chi(Z)}
                           \ge\epsilon_f \min(1,c-1)d_X(h).          \tag{4}
$$
$d_X$ 是偶的、次可加的。只用两枚首根的[小时间检出 (6)](../motion/envelope.md#检出小时间的进动)原样适用。

取[最优平均 (4)](../motion/envelope.md#速率与最优平均)的伸缩流不变概率 $\pi$。以任一固定光滑正窗的首根倒数为连续一次齐次读数，平均对数比是 $-dh$，故 $\log Q_c(h)\ge-dh$。若支撑含非固定点，在 $\pi$ 几乎处处的 $X$ 用负端回返取 $Z=X$。将 (4) 左端的 $m_{c,X}$ 放大为 $Q_c$ 后积分，对 $T_\chi$ 再用一次最优平均。得 $w_c(h)\ge\epsilon_f\min(1,c-1)\int d_X(h)\,d\pi$。用次可加性与小时间检出给 (3)。不需要在闭截顶上先断言 $m_{c,X}$ 的可测性，$d_X$ 由首根上确界下半连续。

若 $\pi$ 集中在全流不动点，取指数正好为 $d$ 的一枚 $P$。由[固定点出口 (1)](../terminal/exit.md)在 C 失败时有非定常 $X$，$\sigma_{-t}X\to P$。在 (4) 取 $Z=P$，由齐次性左端为 $\log m_{c,X}(h)+dh$，故 $w_c(h)\ge\epsilon_f\min(1,c-1)d_X(h)$。再次用次可加性及小时间检出，得到 (3)。反向与包络稿相同。

## 还缺的步骤

(3) 避开了相对于首根任意远的排名。它没有排除相同列中相对于首根越来越近、数目越来越多的根。特别地，[反复微胞替换](../../20261211-ising-c4-09/cascade.md)恰允许这一形态。(2) 中探针随 $c\downarrow1$ 靠近首根，所得余量也按 $c-1$ 缩小，尚不能把 (3) 直接推到 $c=1$。
