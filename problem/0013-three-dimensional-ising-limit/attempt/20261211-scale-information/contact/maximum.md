# 用一份固定磁荷门槛以上的最大导数判定首根余量

ising-max-04（t180），Lacia。候选。用[相对退步 (1)–(4)](expense.md)、[一阶余量 (1)](margin.md)（a999252f）、[一阶响应 (4)](moment.md)（f2248b16）及 09 [单腿正谱及球质量](../../20261211-ising-c4-09/limit.md)（5cbf6f75）。与一阶余量稿的区别在于不以各盒实际质量作分母，且只查达到固定门槛的盒子。新增条件是相对退步稿的低荷层总和，未给任意实际切线的任意窗作同样替换。

## 全半径

沿用相对退步稿的真极值列、单位、$f$、$0\le v\le f$。用各侧自己的 $g$，$D$ 为边长 $s$ 的任意立方，$v_D=v|_D$。记
$$
 \begin{aligned}
     \mathcal A(v)&=\sup_{D:\ T_D(v_D)\ge\tau}
                                       g_s E_D(v_D;0),\\
     \mathcal B(v)&=\sup_{0<u\le v}D_uJ(u)/J(u).
 \end{aligned}
$$
第二式在 $F(v)=1$ 时取无穷。$v=0$ 时两个上确界用零。$\tau$ 取相对退步 (1) 的常数，可再缩小至小于 $1/2$。充分晚的行有
$$
 \boxed{\quad
    1+\mathcal A(v)\asymp 1+\mathcal B(v),\qquad
     \mathcal A(v)\le B\ \Longleftrightarrow\
                     F(v)\le1-c\quad\text{按统一有界性理解}.
       \quad}                                                       \tag{1}
$$
右边是说任一方向均可用另一侧常数选得 $B<\infty$ 或 $c>0$。$F(v)<1$ 时 $\mathcal A(v)\le C/(1-F(v))$，反向的 $c(B)$ 尚未给出最优数量级。

第一项从 $g_sJ W(g_sJ)\lesssim1$ 得一向。反向固定 $0<u\le v$，$F(u)<1$。只须取一枚足以含 $u$ 的大立方 $D$，使 $g_s J(u)\le1$，此时
$$
                 \frac{D_uJ(u)}{J(u)}
                    \lesssim \frac{E_D(u;0)}{p_D(u)}
                    \lesssim 1+\mathcal A(v).
$$
用的是相对退步 (1) 的**任意下表**。若 $F(v)=1$，令 $u=b v$，$b\uparrow1$；单极点使左边趋无穷。另一种读法是在包含全表的立方上 $g_s E_D(v;0)=c_*/(g_s p_*)$，随边长趋无穷。

由径向正分式及 Cauchy，
$$
        J(u)^2\le |u|D_uJ(u),\qquad
        D_uJ(u)\le\frac{1+F(u)^2}{1-F(u)^2} J(u).
$$
故 $\mathcal A(v)\le B$ 给 $D_uJ(u)\le C(1+B)^2 |u|$，适用于每个 $u=v_D$，用一阶余量 (1) 即可。反向直接用第二个分式上盖。

## 只查有限范围

更局部地，若边长至多 $R$ 时的 $\mathcal A$ 至多 $B$，则存在 $c_B>0$，任何边长 $s\le c_B R$ 的立方 $P$ 都满足
$$
                 F(v_P)\le1-c_B .                                 \tag{2}
$$
确实任取 $0<u\le v_P$。即使 $F(u)=1$，也可先用 $b u$。若 $g_R J(u)\ge1$，在边长 $R$ 的任一包含立方 $D$，由 (2) 的包含单调性（相对退步稿）及上面的 Cauchy，
$$
          B\ge g_R E_D(u;0)\gtrsim \frac1{g_R |u|}
                                   \gtrsim g_s/g_R ,
$$
与 $s/R$ 充分小矛盾。于是 $g_R J(u)<1$，用原证明在这一枚 $D$ 处理全部 $u$，即得 (2)。$c_B$ 要同时满足半径限制和一阶余量所得的结论。

尤其若 $\mathcal A$ 仅在 $v$ 支撑的一枚宿主的边长内有上盖，不能把 (2) 的 $c_B R$ 直接改成 $R$。固定非零有界体窗调到首根，半径足够小时 $T_D$ 一致小于门槛，半径限制在两端有界的区间时 $E_D$ 由恰根延拓和连续性有上盖，整表却没有余量。

## 对退步参数取平均

还可在 $t>0$ 时定义
$$
        \mathcal A_t(v)
            =\sup_{D:\ T_D(v_D)\ge\tau} g_s E_D(v_D;t).
$$
若 $F(v)<1$，则有
$$
 \boxed{\qquad
     1+\mathcal A_t(v)\asymp
            1+\sup_{0<u\le v}
                  \frac{J(u)-J(e^{-t}u)}{t J(u)}
                  \qquad(0<t\le1).
   \qquad}                                                         \tag{3}
$$
相对退步 (1) 与足够大立方仍给从左到右的控制。反向对 $x=g_s J(u)\ge y=g_s J(e^{-t}u)$，有 $\psi(x)-\psi(y)\lesssim(x-y)/x$，分 $y\ge x/2$ 和 $y<x/2$ 即得。$F(v)=1$ 时取 $u=bv$ 送 $b\uparrow1$，两边都与 $1/t$ 同阶；左边直接取足够大宿主，使 $g_sJ(e^{-t}v)\ll1$。同一式子若将两侧的尺度均固定在原宿主以内，则右侧只能以该宿主的 $p_D$ 替代 $J$。
