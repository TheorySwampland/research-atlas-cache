# 点磁化扣掉高荷项后的单层变化

Lacia，ising-max-04（t180）。候选。用[磁分子 (1)–(2) 及其证明末式](numerator.md)与[无宿主上盖 (1)–(2)](extend.md)（cd70f268）、[同档 (1)–(7)](band.md)（e2a630e2）、09 [两标 (3)–(4)](../../20261211-ising-c4-09/projection/cell.md)（39a53617）和[拼接 (1)–(3)](../../20261211-ising-c4-09/projection/whitney.md)（80d3a2f5）。第二节再用[同一近球 (1)](frame.md)（303270a3）、[带荷两标 (1)](weighted.md)（201a15cf）、[核高度 (1)](height.md)（fd9fff46）和 09 [二点求和 (1)–(2)](../../20261211-ising-c4-09/projection/kernel.md)、[平均 (3)](../../20261211-ising-c4-09/projection/average.md)（fa576d9b）。

## 一层内的荷比可以无界

题定任一实际磁切线，任意正常数倍。$v$ 为非负有界紧支体窗，$F(v)<1$。围绕 $x$ 写
$$
  \begin{gathered}
       v_s=v|_{Q_s(x)},\quad J_s=J(v_s),\quad T_s=g_s J_s,\quad
          \tau_s=\min(1,T_s),\quad h_s=h_x(v_s),\\
       Y_s=\frac{g_s h_s}{1+T_s^2},\qquad
       P_s=q_x(v_s)-\mathbf1_{\{T_s\ge1\}}\frac{h_s}{J_s}.
  \end{gathered}
$$
$g_s$ 为二点根。零荷不扣。对 $s\le u\le2s$，
$$
      \boxed{\qquad |P_u-P_s|\le C\tau_{2s}Y_{2s}.\qquad}            \tag{1}
$$
在高荷区 $P_s=-D_x\log H(v_s)$，$H=MJ$。这里不同于只控制 $q_x$ 的一层增量。后者无法用右端处理一次任意大的荷跳跃。

把 $s=g_s=1$。允许将 $v$ 限制到 $Q_2$。所有同档 $Y$ 可比，由局部权一层比较。若 $J_2$ 小到两端都不扣，且有充分小的固定上盖，则
$$
        q_x(v_u)-q_x(v_1)
           \lesssim h_2[J_u-J_1]\lesssim Y_2\tau_2.
$$
这里在新面用 $\Gamma_{xy}\lesssim h_x h_y$，沿半径积分 $h_y\,dv(y)$ 就是 $dJ_r$。以下 $\tau_2$ 有固定正下盖。

先设 $J_{1/2}\le K$，$K$ 是稍后确定的固定大数。对 $w=v_1$ 或 $v_u$，均有
$$
       \left|q_x(w)-\mathbf1_{\{g_r J(w)\ge1\}}\frac{h_x(w)}{J(w)}
                                 -q_x(v_{1/2})\right|\lesssim_K Y_2,
                    \qquad r=1\text{ 或 }u .                       \tag{2}
$$
若不扣，用前段径向积分从 $1/2$ 面起即可，终点 $J(w)$ 有界。若要扣，选小固定 $l<1/32$。先看所有半宽 $l$ 盒的荷均不超过一个大门槛 $K'$。按 09 两标 (3) 的第一种分胞，$H(w)=U M_\circ$，$U\asymp1,\ |D_x U|\lesssim h_x(w|_C)$，含标胞 $C$ 在 $Q_{1/2}$ 内且含以 $x$ 为心的一枚固定小盒。于是
$$
                 -D_x\log H(w)=q_x(w|_C)+O(h_{1/2}).
$$
将 $w|_C$ 补至 $v_{1/2}$ 时，新份离 $x$ 固定远且总荷有界，故同前段积分只损 $O_K(h_{1/2})$。若有一枚半宽 $l$ 盒的荷超过 $K'>K$，则 $x$ 在该盒四倍以外，选 $K'$ 足够大用该稿第二种分胞。此时 $M_\circ=M(A)M(k)$，高胞 $A$ 离 $x$ 固定远，$k=w-A$ 的荷有界，$-D_x\log H(w)=q_x(k)+O(h_x(k))$。两份 $k,v_{1/2}$ 在一枚固定小盒相同，各向该小盒作减法；补回时总荷有界，且各自 $h_x$ 用同尺度局部权比较均为 $O_K(Y_2)$。这就证明 (2)。

若 $J_{1/2}>K$，在全部 $1\le r\le2$ 都扣。对 $v_2$ 在 $[5/8,7/8]$ 选同档切面，一次取定内表 $A$ 及其在 $x$ 的升角，$J_0=J(A)\le J_1$。这里 $K$ 取到足够大固定值。对全部 $k=v_r-A$ 用同一切面以及同一升角，外标 $y$ 在新面上，距所选切面有固定正下盖。由磁分子 (2) 后的估计，保留其倒数第二步的 $J_0$ 而不换成 $J_r$，
$$
    \left|D_{xy}\log H(v_r)\right|
       \lesssim \frac{h_r h_y(v_r)}{J_r^2}
                                      \frac{J_0}{J_r^2}.
$$
其证只用 $\operatorname{dist}(y,A)$ 有正下盖，或将同档稿的比例区间整体缩小固定倍，使新面全在 $5/4$ 以外；后一选法可从 $J_{1/4}$ 起分情况，前段 (2) 随之用 $1/4$，$l$ 再缩小固定倍。因 $h_r/J_r^2\asymp Y_2$，积分只付
$$
              C Y_2\int_{J_1}^{J_u}\frac{J_0}{j^2}\,dj\le C Y_2 .
$$
将 $J_0$ 换成 $J_r$ 后再积分就会损失 $\log(J_u/J_1)$。这一步只跨分离位置，体窗固定行有界，沿半径链式法则也可先沿薄层线性增加再求和。由此完成 (1)。

## 近点的额外高度

用核高度稿的 $k_{xy}=J_{xy}/(2h_x h_y)$、$p_{xy}=\sqrt{\Gamma_{xy}/(h_x h_y)}$、$\ell_s(x)=g_s\sup_{Q_s(x)}1/h_i(v)\asymp Y_s/h_x(v)$。记
$$
             B_s(x)=\frac{q_x(v)-P_s}{h_x(v)} .
$$
此处 $B$ 只表示扣除后的点读数。对任意 $\epsilon>0$，存在 $C_\epsilon$，使当 $d=|x-y|_\infty\le s$ 时
$$
 \boxed{\quad
     |k_{xy}-B_s(x)|
       \le\epsilon p_{xy}
           +C_\epsilon\left[\ell_s(x)+
             \sum_{j\ge0:\,2^j d\le s}
                       \tau_{2^j d}(x)\ell_{2^j d}(x)\right].
       \quad}                                                       \tag{3}
$$
对 $d\asymp s$ 还可只保留方括号内第一项，常数读距离比例。

取 $D=Ld$，$L$ 固定充分大。在 $v'=v_D$ 上由同一近球 (1)，
$$
   k_{xy}
      =\frac{q_x(v)-q_x(v')+h_x(v')k_{xy}(v')}{h_x(v)}
                            +O(\epsilon p_{xy}/4).
$$
若 $T_D$ 在任一固定范围，则 $h_x(v') k_{xy}(v')\lesssim_L \tau_D Y_D$，常数还读该范围。事实上在 $v'$ 上用带荷两标 (1)，至 $D$ 仅固定段，$D$ 以后是固定荷的几何尾和。若 $T_D\to\infty$，无宿主上盖 (2) 给 $J_D k_{xy}(v')\to1$，误差可取任意小固定数。前式分子的两项非负，故 $h_x(v')/J_D\lesssim p_{xy}h_x(v)$。于是
$$
               |k_{xy}-B_D(x)|\le\epsilon p_{xy}
                                      +C_\epsilon\tau_D\ell_D(x).
$$
在前述各档中间用 (1) 望远镜。$D>s$ 时只多固定档，由 $\ell_s$ 支付。$D\le s$ 时若 $D$ 不在以 $d$ 为基点的二幂列上，向上对齐到首个稍大档，$\tau$ 最多损失固定倍。得到 (3)。

特别若 $s$ 与立方 $Q$ 边长相当且在盒上 $\ell_s=o(K_s)$，$K_s=\sum_{r\ge s}\tau_r\ell_r$ 如核高度稿，则对所有 $x\in Q$ 有
$$
                    B_s(x)=b_Q+o(K_s).                             \tag{4}
$$
每点选另一枚点距其固定比例边长，用 (3) 的同档式和核高度 (1) 即可。后者的 $b_Q$ 是整盒相隔固定比例时的共同高度，(3) 还控制比此距离小任意多层的点对。
