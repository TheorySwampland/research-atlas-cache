# 各局部磁荷都小时的径向导数与三次幂

本端 Lacia。采用[原格分配 (1)](../cosine/packet.md)、[外势二次式 (1)–(3)](../cosine/exterior.md)、[停胞 (1)–(4)](../cosine/stopping.md)及其候选前提。新增的是用停胞各自的导数极小性，在分块后比较两张质量分布。可含硬钉，求导参数是站场的双曲正切。未得有强胞时的相同估计。

## 结论

在原格取任意非零非负有限支撑站场 $h$，支撑表 $H$ 站距至少 $L\ge1$，用最大范数。记 $Q=Q(h)$ 为原格远端磁荷，$g(s)^2=G(0,\lfloor s\rfloor e_1)$，置
$$
    p_i=\tanh h_i,\qquad M=\sum_i p_i,\qquad
    E_i=p_i\partial_{p_i}Q,\quad E=\sum_i E_i,\qquad
    e=\sup_{x,\ s\ge L} g(s)Q(h\mathbf1_{B_s(x)}).
$$
单站导数把其余 $p$ 固定，硬钉取 $p_i=1$ 及左导数。对任意 $\kappa>0$，有一致下界
$$
      \boxed{\qquad
       \liminf_{e\to0,\ L\to\infty}
            \frac{E/M}{(Q/M)^{3+\kappa}}\ \ge\ 1 .
        \qquad}                                                     \tag{1}
$$
等价地，任取 $0<\eta<1$，对充分小的 $e$ 与充分大的 $L$ 有 $E/M\ge(1-\eta)(Q/M)^{3+\kappa}$。$Q/M$ 可以趋零。若另有 $\max_i h_i\to0$，则 (1) 的 $E$ 也可换成 $DQ(h)[h]$，$M$ 换成 $\sum_i h_i$，由逐站参数比一致趋一。若 $Q/M$ 有统一正下界，可在先取列极限后让 $\kappa\downarrow0$。

令 $b_i=\partial_{h_i}Q$，$m_i^\circ$ 表撤去本站后的原格磁化。单站分式给
$$
    E_i=\frac{p_i b_i(h^{\circ i})}{(1+p_i m_i^\circ)^2}
             \le \mu_h(i)=h_i\int_0^1 b_i(s h)\,ds .
$$
确实在最后的积分中改用 $\tanh(s h_i)$，分母沿路非减，撤站梯度由 GHS 非增。因而 $E\le Q\le M$，一枚站单独成表时 $E=Q=M$。对固定表，配分的正性及各自旋图样的磁荷使 $Q$ 与 $E_i$ 在包括 $p_i=1$ 的闭盒连续，故以下只证有限场。

## 选择极小子表

固定 $a=3+\kappa$。反设有一列使
$$
                \frac{E M^{a-1}}{Q^a}\le1-\eta .
$$
每张先在自身非空子表上极小化此比，沿用同一记号。子表的弱条件仍成立。此时 $E>0$，由[实场下盖 (2)](../../20261211-ising-kac-fold/weak.md)即得。特别
$$
      E/Q\le1-\eta,\qquad
      E_C/E\ \ge\ (Q_C/Q)^a (M_C/M)^{1-a}                         \tag{2}
$$
对每个非空子表成立。下标 $C$ 始终表示把其它站全部撤去后用本表重算，$\sum_{i\in C}E_i$ 则保留全场背景。这两个数通常不同。

## 让低外势点各自成为单站

记 $U_i(s)=g(s)Q(h\mathbf1_{B_s(i)})$，$T_i(s)=\sum_{l\ge0}U_i(2^l s)^2$。固定小 $\tau>0$，先令 $e\to0,L\to\infty$，再令 $\tau\downarrow0$。下文 $o(\tau)$ 采用这一顺序。仿照[停胞稿](../cosine/stopping.md)取
$$
    s_i=\min\{2^n L:n\ge0,\ T_i(2^n L)\le\tau\},\qquad
    r_i=\min_{j\in H}(s_j+|i-j|_\infty).
$$
所有点都有 $r_i\ge L$、$|r_i-r_j|\le |i-j|_\infty$ 和 $T_i(r_i)\le C\tau$。若 $T_i(L)>\tau$，由 $T_i(s_i)\ge\tau-e^2$ 仍有 $T_i(r_i)\ge c\tau$。其它点称为低势点，此时 $r_i=L$，在同样的随机二幂停胞中必各自成单站，因为末胞边长不超过 $r_i/10$。全部点仍有[停胞稿 (2)](../cosine/stopping.md)的切口概率上盖。

写 $\mu=\mu_h$，对三个站令 $D$ 为其直径，
$$
    \chi(i,y,z)=\mathbf1_{\{2D\ge\max(r_i,r_y,r_z)\}},\qquad
    R_i=\tfrac12\sum_{y,z}\chi(i,y,z)\rho(i,y,z)\mu(y)\mu(z),
                 \qquad P=\tfrac13\sum_i\mu(i)R_i .
$$
$\rho$ 是[三标核](../cosine/stretch.md)。于是
$$
  0\le R_i\le C\tau,\qquad R_i\ge c\tau\quad(T_i(L)>\tau).          \tag{3}
$$
上盖及高势点的下盖逐点按[停胞稿 (4)](../cosine/stopping.md)即可，下盖只用该点的外势下盖。上盖中半径在 $L/2$ 至 $L$ 的非平凡项只需用 $e$，因为不同站相距至少 $L$。

对每个 $i$，以 $C(i)$ 表随机末胞，记 $E_i^C$ 为该站在其胞内单独读出的量。可取一张共同的末胞表使
$$
    \sum_C Q_C= Q+P+o(\tau)Q,\qquad
    \sum_i|E_i^C-E_i(1+R_i)|=o(\tau)E .                            \tag{4}
$$
第一式为[停胞稿 (3)](../cosine/stopping.md)，只需外势上盖。第二式直接使用该证明在 $s=1$ 的逐点期望估计。因为本坐标的参数不动，
$$
       E_i^C/E_i=b_i(h\mathbf1_{C(i)})/b_i(h),
$$
所以期望绝对误差逐点至多 $o(\tau)E_i$。若 $r_i=L$ 附近的内球比较碰到起始层，删掉该层只费 $O(e^2)$，与所引证明中的固定倍半径改动相同。对两项归一绝对误差相加取期望，即有共同选择。

## 胞内几乎常数的代价

若 $i,i'$ 在同一胞，则
$$
                   |R_i-R_{i'}|=o(\tau) .                          \tag{5}
$$
确实 $|i-i'|_\infty\le r_i/10$，$r_{i'}\asymp r_i$。任一截断中直径至少是 $c r_i$。对固定大 $B$，直径至多 $B r_i$ 的项由球荷上盖和全几何核上盖共至多 $C_B e^2$。直径更大时由 Lipschitz 界两侧都取 $\chi=1$。核在直径单位下的碰撞延拓与切线紧性给变化至多
$$
             [\omega(1/B)+o_{L\to\infty}(1)]\,g(D)^2 ,
                 \qquad \omega(v)\to0\quad(v\downarrow0),
$$
见[同窗稿 (2) 后的扰动估计](../cosine/cubic.md)。按从 $r_i$ 起的二幂球求和，只乘 $C T_i(r_i)$。先固定 $B$ 再令其增大，得到 (5)。

## 分配的近等号

记 $z_C=M_C/M$，$y_C=Q_C/Q$，$x_C=E_C/E$，$Y=\sum_C y_C$，$X=\sum_C x_C$。由 (2)、(3)、(4)，
$$
  1\le Y\le 1+C\tau,\quad
  1\le Y^a\le\sum_C y_C^a z_C^{1-a}\le X\le 1+C\tau .
$$
两端常数可依 $a$。由 $t^a-1-a(t-1)\ge c_a(t-1)^2$ 对 $t\ge0$ 成立，取 $t=y_C/z_C$ 后按 $z_C$ 求和，得 $\sum_C |y_C-z_C|\le C_a\sqrt\tau$。又 $x_C\ge z_C+a(y_C-z_C)$，右侧与左侧之差按绝对值求和至多 $C_a\tau$，故 $\sum_C|x_C-y_C|\le C_a\sqrt\tau$。

两张全场分配在各胞上的和分别受 $x_C,y_C$ 上盖。对 $E_i$ 用 GHS，对 $\mu$ 用[分配式 (1)](../cosine/packet.md)。因两张全场分配各自归一后总和均为一，遂有
$$
      \sum_C\left|
          \sum_{i\in C} E_i/E-\mu(C)/Q
                \right|\le C_a\sqrt\tau .                          \tag{6}
$$
每枚低势单站胞都有 $x_C/y_C=Q/E\ge1/(1-\eta)$，故低势点在 $\mu/Q$ 下总质量至多 $C_{a,\eta}\sqrt\tau$。由 (3)，$P/Q\ge c'\tau$。

最后由 (3)、(5)、(6) 可在每胞任选一个 $R_i$ 作代表，从而
$$
       X=1+\sum_i R_i E_i/E+o(\tau)
         =1+\sum_i R_i\mu(i)/Q+o(\tau)
         =1+3P/Q+o(\tau).
$$
可是 $Y^a=1+aP/Q+o(\tau)$，与 $X\ge Y^a$、$a>3$ 矛盾，证毕。

(1) 控制径向导数总量，不给任意指定站的下盖。宽阔的强场内部仍可出现极小梯度。
