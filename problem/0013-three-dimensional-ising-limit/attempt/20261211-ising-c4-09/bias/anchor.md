# 固定一枚硬接点后的单层两点比较

采用[实源单侧判据 (6)](positive.md)、[原站稿 (4)–(7)](station.md)及所引同题候选前提。本文只对原格一层读二点及两枚镜差，不改动原来任何一条键。额外作用是从一枚面站引非负弱键到远环。需要的次序仍待证。

## 一张增加非负键的图

取有限面站权 $0\le a_x\le1$，至多一枚 $a_x=1$，不使用原点。在零场原格加一枚鬼点 $g$，自旋为 $\sigma_g$，以 $\operatorname{arctanh}a_x$ 连到站 $x$，$a_y=1$ 表将鬼点与 $y$ 合并。以 $\langle\cdot\rangle_a$ 表这张零场图的期望。沿用[原站稿](station.md)的 $T_x=(\sigma_{x+e_3}-\sigma_{x-e_3})/2$。置
$$
       W_a=\sum_x |x|^2 a_x T_0 T_x,\qquad
       G(i,j)=E\sigma_i\sigma_j
$$
其中 $G$ 始终是原格无附加作用的二点。定义
$$
 \begin{aligned}
      c_a&=\lim_{|o|\to\infty}
              \frac{\langle\sigma_0\sigma_o\rangle_a}{G(0,o)},
     & m_a&=\langle\sigma_0\sigma_g\rangle_a,\\
      n_a&=\lim_{l\to\infty}
                \frac{\langle T_0\sigma_{le_3}\rangle_a}
                     {E[T_0\sigma_{le_3}]},
     & P_a&=\lim_{|o|\to\infty}
            \frac{\langle W_a \sigma_g\sigma_o\rangle_a}
                       {\langle W_a\rangle_a G(0,o)},\\
      J_a&=c_a-n_a-m_a P_a .
 \end{aligned}                                                       \tag{1}
$$
$o$ 始终可取面站。$a$ 非零时 $\langle W_a\rangle_a>0$，因为无源反号二点严格正，可在开半空间选连接路径。$P_a$ 是正权删图的 $\sigma_g,\sigma_o$ 二点的平均，再除以原格二点。单流删除保留全部面站及附加的面内鬼点，故每个量在有限远端时皆为非负数。$n_a$ 的分子按镜像是两枚反号腿的配对。各极限由普通磁首项和镜奇首项存在。

取任一非零非负光滑紧支面窗 $h$，支撑离原点正距。为对应[实源稿](positive.md)的轴距一单位，取 $c_R=g_R=\sqrt{G(0,Re_1)}$。选定 $y\ne0$ 后在原格取
$$
       a^{y,R}_y=1,\qquad
       a^{y,R}_x=\tanh\big(h(x/R)/(R^2 c_R)\big)\quad (x\ne y).
$$
对固定 $y$ 和大 $R$，这就是在原格从 $y$ 引一批弱键到环带，$\sigma_g=\sigma_y$。有单向判据
$$
 \boxed{\quad
       \text{Comparator C}
        \quad\Longleftrightarrow\quad
       \forall h,\qquad
       \limsup_{\substack{|y|\to\infty\\y\in\mathbb Z^2\times\{0\}}}
             \limsup_{R\to\infty} J_{a^{y,R}}\ \le0 .
      \quad}                                                         \tag{2}
$$
同样可把两处上极限及 $\le0$ 同时改为下极限及 $\ge0$。$h$ 的一致范数及质量可事先限制为任意小的正常数以内。$y$ 可以只取正第一坐标半轴的站。这里两次极限都取原格整数，$o,l$ 在 (1) 中总是最先送远。所缺的确切比较是增加弱键后的普通二点与法向反号二点的增量之差，能否由一枚原点至 $y$ 的二点乘一枚从 $y$ 出发的删图远响应支付。

## 消去两个很大的量

写 $A_a(\sigma)=\prod_x(1+a_x\sigma_x)$，$Z_a=E A_a(\sigma)$，$Q_a=\ell(A_a)/Z_a$。这些是给定鬼点为正后的单层记号。令
$$
     b_a=c_a-m_a Q_a,\qquad
     v_a=\tfrac12\langle W_a\rangle_a,\qquad
     u_a=v_a(Q_a-P_a).
$$
则
$$
                 J_a=b_a-n_a+\frac{m_a}{v_a}u_a .                  \tag{3}
$$
尽管 $c_a,Q_a$ 在大 $R$ 下可以很大，下面分别传递的量都有限。引入两份独立的原格，仅在证明中写 $A=A_a(\sigma)A_{-a}(\tau)/Z_a^2$。有
$$
 \begin{aligned}
       &E A=1,\quad E[S_0 A]=0,\quad
              \ell_1(S_0 A)=\ell_2(S_0 A)=b_a,\quad \ell_+(A)=0,\\
       &\mathcal D_\sigma E_\tau[T_0^\sigma A]=n_a,\qquad
            -\tfrac12\ell_+[W_a^\sigma A]=u_a .
 \end{aligned}                                                       \tag{4}
$$
这些是单层定义直接相乘。最后一项的第二层给 $-Q_a$，与第一层的 $P_a$ 相减。特别这里不求硬接点的剂量导数。

## 一枚固定内表与外环

内表取任意固定的 $a$，外表 $A_R$ 表仅有上述 $h$ 环的权，$a\oplus A_R$ 表两份不交支撑并置。沿 $R$ 取到实际切线 $X$，右边带 $h$ 的字母均按[实源稿 (1)](positive.md)在 $X$ 中读取。则
$$
 \boxed{\begin{aligned}
   m_{a\oplus A_R}&\to m_a,&
   v_{a\oplus A_R}&\to v_a,\\
   b_{a\oplus A_R}&\to b_a b_h,&
   n_{a\oplus A_R}&\to n_a n_h,\\
   u_{a\oplus A_R}&\to u_a b_h+n_a u_h .
 \end{aligned}}                                                       \tag{5}
$$
先把并置源的 $Z$ 换成两个单独的 $Z$ 的乘积，相对误差 $o(1)$，由分离相对混合。等价地先不除这两份 $Z$ 以外的因子，在 (4) 整体计算结束后才修正共同倍数。这样不把误差乘在 $c$ 或 $m Q$ 上。

$m$ 和 $v$ 的内表项由同一混合。$v$ 的外表项是 $O(c_R)$，因为 $E[T_0 T_x]=O(c_R^2/R^2)$，每个反号二点在正场下不增，按[单流删除](../../20261211-conformal-locality/choice/magnetic/delete.md)即可，硬端亦同。外表权总量为 $O(1/c_R)$。

对 $b$，按[原站稿 (6)](station.md#远端与内圈)的两层首项，固定 $S_0 A$ 的投影为 $b_a S_0+o(c_R)$。这里若分别取翻号奇偶部，偶部均值为零，余项由偶图样混合上盖 $O_a(c_R^2)$。故传得 $b_a b_h$。$n$ 用 $T_0^\sigma A$ 的镜奇首项，系数 $n_a$。此处不要求 $A$ 翻号偶。第一层中与 $T_0$ 相乘的奇部用热镜奇上盖，偶部用磁镜奇首项，第二层去均值的任何因子都有额外的普通混合小量。

对 $u$ 的内表项，取固定 $L=-W_a^\sigma A/2$。其均值不必为零，投影为
$$
                 E L+(\ell_1 L)\sigma_0+(\ell_2 L)\tau_0+o(c_R).
$$
外表的乘积密度记为 $A'$，则 $\ell_+(A')=0$，$\ell_+(\sigma_0 A')=\ell_+(\tau_0 A')=b_{A_R}$。常数项精确消失，两首项的系数和为 $u_a$。故内表给 $u_a b_h$。

外表项以 $T_0^\sigma A$ 的同一镜奇首项给 $n_a u_h$。原站稿截去 $x$ 近带的 Wick 证明对 $A$ 固定仍适用，因它是两层有限自旋单项式的和。外环的 $\tanh(h/(R^2c_R))$ 换成 $h/(R^2c_R)$ 只有 $O_h((R^2c_R)^{-2})$ 的相对权误差，由原站稿 (7) 的同一绝对级数控制。外环指数本身严格等于两份 $A'$ 因子除配分。镜奇差分传递后正是 (1) 的 $u_h$，证明 (5)。

## 一站内表

现在只取 $a_y=1$。有
$$
      c_a=n_a=Q_a=1,\quad m_a=G(0,y),\quad
      v_a=\tfrac12 |y|^2 E[T_0T_y],\quad
                   J_a=-G(0,y)P_a .
$$
而 $0\le P_a\le1$，因为无附加键的单流删图中任一 $\sigma_y,\sigma_o$ 二点由原图二点上盖，固定 $y$ 后 $G(y,o)/G(0,o)\to1$。故沿 (5) 的任一外极限，
$$
     \lim_R J_{a^{y,R}}
        =-G(0,y)P_a\, b_h
                +\frac{u_h}{\alpha_{\rm lat}(y)}-q_h,\qquad
     \alpha_{\rm lat}(y)
               =\frac{|y|^2 E[T_0 T_y]}{2G(0,y)} .                 \tag{6}
$$
对任一实际切线 $Y$、任意 $r>0$，选出达到它的另一列整数半径 $L$，$y=\lfloor rL\rfloor e_1$，则
$$
             \alpha_{\rm lat}(y)\longrightarrow
                       -\frac{r K_Y'(r)}{2K_Y(r)}=\alpha_Y(r).
$$
这是[原站单格法向差分 (4)](station.md#单格法向差分)用于两个互离端点，先以高度 $tL$ 替代两端，再送 $t$ 至零，二点分母有正下界。同样的换元对任意方向收敛的 $y/|y|$ 成立，因二点欧氏不变。所以 (2) 迫使所有 $X,Y,r$ 满足 $u_h\le\alpha_Y(r)q_h$，特别是 $Y=X$，由[实源判据 (6)](positive.md)得 C。反向若 C 成立，所有此类斜率都趋同一正数，$u_h=\Delta q_h$。故 (6) 在 $y$ 送远后为零。下极限版同理。

本页给出的顺序仅在外半径先趋无穷时检验。未把这个极限换成对全部有限半径及全部硬接点的同号断言。
