# 去掉两点共用的外部读数后，剩余高度等于区间内的加权和至常数倍

Lacia，ising-max-04（t180）。候选。用[核的加权和 (1)](weighted.md)（201a15cf）、[同一近表 (1)](frame.md)（303270a3）、[扣项 (1)、(3)](regularpart.md)（d5ec02f6）、[高荷段 (5)](track.md)（ece7ecb7）和 09 [两点求和 (1)–(2)](../../20261211-ising-c4-09/projection/kernel.md)（fa576d9b）。先做单场。估计的误差容许读大端那一层，不读小端层数。

## 一列二幂尺度

在任一题定实际切线的正单位取 $v\ge0$ 非负有界紧支体窗，$F(v)<1$。用 $Q_s=Q_s(x)$，$\ell_s=g_s\sup_{Q_s}1/h_i(v)$，$v_s=v|_{Q_s}$，$T_s=g_s J(v_s)$，$\tau_s=\min(1,T_s)$。$h_i=D_iJ$。沿用扣项式
$$
  B_s(x)=\frac{q_x(v)-q_x(v_s)
           +\mathbf1_{\{T_s\ge1\}}h_x(v_s)/J(v_s)}{h_x(v)},\qquad
                 q_x=-D_x\log M .
$$
这里 $B_s$ 不表 $\ell$ 的尾和。令异点 $y$ 的距离 $d=|x-y|_\infty\le s$，$r$ 遍历从 $s$ 向下的二幂档，置
$$
    K[d,s]=\sum_{d\le r\le s}\tau_r\ell_r,\qquad
    p_{xy}=\sqrt{\Gamma_{xy}/(h_x h_y)},\qquad
                     k_{xy}=J_{xy}/(2h_x h_y).
$$
存在共同 $c,C>0$，给定任意 $\epsilon>0$ 有 $C_\epsilon<\infty$，使
$$
 \boxed{\begin{aligned}
       c K[d,s]-E&\le k_{xy}-B_s(x)
                              \le C K[d,s]+E,\\
             E&=\epsilon p_{xy}+C_\epsilon\ell_s .
        \end{aligned}}                                             \tag{1}
$$
同式允许 $d$ 为 $s$ 至固定倍 $s$，此时和为空，由扣项 (3) 及同档比较。该式与直接对两个完整高度各取双向上盖有区别，尤其当共同外部有任意大贡献时。

## 高荷的初段

取足够大的固定 $M$。从 $s$ 向下走到第一枚 $T_a\le M$，只查 $d\le a\le s$ 的二幂档。在此前的各档及存在时的终点，
$$
             \sum_{a\le r\le s}\ell_r\lesssim\ell_s,\qquad
                       |B_s(x)-B_a(x)|\lesssim\ell_s .             \tag{2}
$$
若未遇到，取末档作为 $a$，仍有 (2)。第一行的和式用
$$
        \ell_r\asymp
           g_r h_x(v_r)/[(1+T_r^2)h_x(v)] .
$$
这是局部权同尺度比和盒中存在低局部权点，见[增量 (1)](load.md)（f2c24132）。从连续的大荷档取任一子段，$T$ 在中间实半径也有充分大的下盖，由荷单调及滑动幂。按高荷段 (5) 的证明，右边按倍率向外至少以固定正幂增长至常数。末档单用同倍比较。这给第一式，第二式由扣项 (1) 求和。无需在高荷跳跃处对 $q$ 本身的增量给上盖。

## 读首个有界端点

若 $a/d$ 不超过先定的大常数 $L$，则 $K[d,s]\lesssim_L\ell_s$，由 (2) 和同档比较。用扣项 (3) 的近点式得 $|k_{xy}-B_s(x)|\le\epsilon p_{xy}+C_{\epsilon,L}\ell_s$，即够。

若 $a/d>L$ 且 $L>2$，必有 $T_a\le M$。在同一近表 (1) 换 $v'=v_a$，
$$
        k_{xy}-B_a(x)
              =\frac{h_x(v_a)}{h_x(v)}k_{xy}(v_a)
                              +O_M(\ell_a)+o_{L\to\infty}(p_{xy}).
$$
加权和 (1) 给中间正项与 $K[d,a]$ 双向可比。确实直到 $a$ 每档的内表完全相同，按 $h_x(v)$ 作共同分母。在 $a$ 以后荷固定、$T_a\le M$，由滑动幂其和至多 $C_M\tau_a\ell_a$。二幂起点可移到从 $s$ 开始，相邻档的 $\ell$ 可比，$\tau$ 向上只会掉固定倍。先定 $L$ 消去超过 $\epsilon$ 的相对误差，再用 (2) 即得 (1)。

另记 $K_s^+=\sum_{r\ge s}\tau_r\ell_r$（同一二幂列）。若 $d\asymp s$，
$$
        p_{xy}\lesssim K_s^++\ell_s,\qquad
        |k_{xy}-B_s(x)|\le\epsilon K_s^++C_\epsilon\ell_s .         \tag{3}
$$
首式由 09 [低荷段 (1)](../../20261211-ising-c4-09/projection/quiet.md)（c3325f73）及两点求和，后式由 (1)。以后可以只在检验点之间使用 $k$，无需让 $B_s$ 随 $s$ 单调。
