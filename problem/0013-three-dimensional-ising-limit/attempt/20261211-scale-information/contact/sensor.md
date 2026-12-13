# 两份任意原格标签的联合计数指数由退步整表的同一带标矩阵读取

Lacia，ising-max-04（t180）。候选。接[原格标签 (1)](tag.md)（890ab594）、[正底表二元表示](pencil.md#固定虚角上的二元表示)（227ae59a）、09 [中央体标 (1)–(4)](../../20261211-ising-c4-09/projection/palm.md)、[整数截面 (1)–(2)](../../20261211-ising-c4-09/projection/integer.md)（4c9eb4af）、[总次数 (1)–(5)](../../20261211-ising-c4-09/projection/calendar.md)（c745d116）与[谱段 (1)](../../20261211-ising-c4-09/projection/bands.md)（779a6f64）。只用单场。条件标记 $b$ 只出现在底角，另取一枚中央体标 $m$，因此两种位置权可以同时作为两个变量。

## 用低响应体标读取实际补根长度

采用 09 整数截面的全部条件。$n\to\infty$，$d=D_bF(f)$，$t=d/n$，$w_x=f-x b$，取
$$
    x=n^{-3/4},\qquad y=n^{-1/2},\qquad
    L=D_mF(f)/d\asymp1 .
$$
对任意 $a=t h f,\ 0\le h\le C$，$D=R_{f-a}(b)\le C/n$，有一致加性公式
$$
 \boxed{\quad
     \frac{n x^2}{L}\big(q_m(w_x)-q_m(w_x-a)\big)
                           = nD+O_C(n^{-1/4}) .
       \quad}                                                       \tag{1}
$$
特别对外访项条件于标记数 $n$，右侧即原计数 $tL_{\rm slot}(h)$ 的负对数 Laplace 变换加 $o(1)$，$L_{\rm slot}$ 计全部原槽。无需位置与 $b$ 分离，也不要求 $D$ 的下盖。

确实从 $w_1-a$ 加 $b$ 的首根为 $1+D$，其余正倒根因包含仍有固定隙，负端有统一界。由体标和正系数，$q_m(w_1-a)+\Gamma_{mb}(w_1-a)\lesssim1$，后者在固定小退步已可由中央体标 (2) 上盖。沿 $b$ 的正分式（整数截面 (1) 的证明）遂给同一留数 $L_a\ge0$ 满足
$$
            q_m(w_u-a)=\frac{L_a}{u+D}+O(1)
                                \qquad(0<u\le1/2).
$$
余项只读首枚之外的总分式质量和固定根隙，首枚的常数扣项也有界。$a=0$ 时留数是 $L$。在 $u=y$ 比较，
$$
    0\le q_m(w_y)-q_m(w_y-a)
               \le\Gamma_{ma}(w_y)\lesssim1/(ny^2)\lesssim1
$$
由中央体标 (2) 对所有位置的上盖。故 $L_a=L+O(n^{-1/2})$。回到 $u=x$ 后乘 $nx^2/L$，主项为 $nD/(1+D/x)$，两个误差至多 $C(n x^2+n x n^{-1/2})$，得 (1)。这一步若只在 $x$ 比较留数，误差未必会消失。

## 两块的共同表示

令 $0\le h_1+h_2\le 1$ 为任意两份非负位置权，可逐行改变。给定 $N_b=n$ 的一列上设
$$
           (t L_{\rm slot}(h_1),t L_{\rm slot}(h_2))
                                  \Longrightarrow (X_1,X_2),
     \qquad \pi(h_i)\to p_i,\qquad p=p_1+p_2.
$$
$\Psi(s_1,s_2)=-\log E\exp(-s_1 X_1-s_2 X_2)$。取 $w_x$ 上 $t h_i f$ 的两块表示及占第一块的投影 $P_n$，矩阵 $T_n$，体标向量乘 $\sqrt{n x^2/L}$ 后记 $e_n$。逐行选足够晚的有限逼近，$T_n\succeq-o(1)I$。则
$$
 \boxed{\begin{aligned}
      &\|P_n e_n\|^2\to p_1,\qquad
                   \|(I-P_n)e_n\|^2\to p_2,\\
      &\Psi(s_1,s_2)
         =\lim_n\langle e_n,(W_n^{-1}+T_n)^{-1}e_n\rangle,
       \quad W_n=s_1P_n+s_2(I-P_n),\qquad s_i>0 .
       \end{aligned}}                                               \tag{2}
$$
第一行用 $n x^2\Gamma_{m,t h_i f}(w_x)/L=(1+o(1))\pi(h_i)$，由 09 中央体标 (2)。第二行是 (1) 和二元公式，负端模由 $F(t(h_1+h_2)f)\le t$ 控。对正参数紧集逆矩阵有共同上盖，故可先取可数稠密参数和所需谱段，局部复邻域也一致有界，(2) 允许任意固定阶微分。对总方向的正谱，有限逼近可要求在每个固定正门槛以上与 $w_x$ 上该方向的实际倒根按排名一致相差 $o(1)$。逐行确实只有有限枚，先取避开谱点且趋零的门槛，再用固定行沿该方向的整函数收敛。未取 $T_n$ 的一致范数上盖。

令 $\xi$ 为 09 总次数给 $X_1+X_2$ 的紧化谱，补足总量 $p$。由 (2) 在 $s_1=s_2$ 及 Stieltjes 唯一性，$T_n$ 在 $e_n$ 上的谱将负端置零后趋于 $\xi$。给出一个位置检验。令 $v_s(r)=1/(1+s r)$，$s>0$ 时 $v_s(\infty)=0$，$v_0=1$。存在 $L^2(\xi)$ 上的正收缩 $B$，使
$$
       \partial_1\Psi(s,s)=\langle v_s,Bv_s\rangle,\qquad
       \partial_2\Psi(s,s)=\langle v_s,(I-B)v_s\rangle
                                                          \quad(s>0),
       \qquad \langle1,B1\rangle=p_1 .                             \tag{3}
$$
确实 $u_{n,s}=(I+sT_n)^{-1}e_n$ 的各对内积趋于 $v_s$ 的相应内积，包括 $s=0$。在非负有理数上取子列使投到第一块的 Gram 矩阵收敛，因投影只减范数，它给这些 $v_s$ 张成空间上的正收缩型，连续延拓后正交补取零即可。微分 (2) 得 (3)。只对给定两份作表示，未断言多份共用投影。

对任一实数 $a_1,a_2$，写 $A_n=a_1P_n+a_2(I-P_n)$。二阶导数还给
$$
 \boxed{\quad
    -\tfrac12\partial_{(a_1,a_2)}^2\Psi(s,s)
      =\lim_n\langle A_n u_{n,s},
                          T_n(I+sT_n)^{-1} A_n u_{n,s}\rangle .
       \quad}                                                       \tag{4}
$$
这是从 $W_n(I+T_nW_n)^{-1}$ 在 $W_n=sI$ 微分两次所得。右边只在正 $s$ 取极限，因此允许真实近根比所读的时间尺度更近。
