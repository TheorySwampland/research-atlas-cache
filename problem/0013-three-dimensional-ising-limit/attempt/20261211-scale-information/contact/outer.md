# 远标的响应比和改动外表的相对误差

ising-max-04（t180），Lacia。候选。接[穿源 (1)–(2)](mix.md)、[标的单位 (1)–(3)](route.md)（18426027）、[分段 (1)–(3)](product.md)（1821504f）、09 [边层 (3)](../../20261211-ising-c4-09/projection/rim.md)（702a92c0）。$v,u$ 均为题定实际磁切线同一正单位上的非负有界紧支体窗，$F(v),F(u)\le1-d$。

## 外表影响局部二点

若 $v=u$ 于 $Q_R(o)$，且 $x,y\in Q_r(o)$ 不同，$R\ge8r$，则有 $\rho>0$，
$$
       \boxed{\quad
        \left|\log\frac{\Gamma_{xy}(v)}{\Gamma_{xy}(u)}\right|
                              \le C_d (r/R)^\rho .
       \quad}                                                      \tag{1}
$$
分别从共同内表加量。对 $z$ 在半径 $s\ge R$ 的一圈中，$l=|x-y|$，按[标的单位 (1)](route.md)取两标 $x,y$ 的因子 $m_i=g(l)b_i(l)$，以 $x$ 为中心，$\widetilde\Gamma_{xy}\asymp1$，$\widetilde\Gamma_{xz}+\widetilde\Gamma_{yz}\lesssim(l/s)^\rho$。当地半径同倍数变化不影响。于是
$$
       0\le D_z\log\Gamma_{xy}
                 \le 2\sqrt{\Gamma_{xz}\Gamma_{yz}/\Gamma_{xy}}
                 \le C (l/s)^\rho g(s)b_z(s).
$$
用余量及径向正分式上盖，在该圈积分 $g(s)b_z(s)\,dv(z)$ 至多常数。取大底窗的局部 $b_z(s)$ 可上盖全段，逐圈求和得 (1)。

## 不动部分的相对传递

在同一假设、$R/r\to\infty$ 下，一致有
$$
      \boxed{\quad
         \frac{h_x(v)}{h_y(v)}=(1+o_d(1))\frac{h_x(u)}{h_y(u)} .
       \quad}                                                      \tag{2}
$$
选一枚半径 $\sqrt{Rr}$ 的中间标 $i$，在两张表分别用穿源 (2) 以 $\Gamma_{xi}/\Gamma_{yi}$ 代左、右两比值，再用 (1) 去掉不同的外表。特别用 $u=v|_{Q_R}$ 即可。

若反过来 $v=u$ 于 $Q_r(o)^c$，$x\in Q_r(o)$，$z\notin Q_R(o)$，则
$$
    \boxed{\quad
          \frac{\Gamma_{xz}(v)}{\Gamma_{xz}(u)}
                    =(1+o_d(1))\frac{h_x(v)}{h_x(u)} .
    \quad}                                                         \tag{3}
$$
仍取上述中间标 $i$。两次用穿源 (2) 将内标 $x$ 改成 $i$，只须说明 $h_i,\Gamma_{iz}$ 在两表的比分别趋一。各表从共同外表加回内表，$h_i$ 按分段 (2)。用 $a$ 标内表的一点，$s=\sqrt{Rr}$，按标的单位 (3) 有
$$
          0\le D_a\log\Gamma_{iz}\le C g(s)b_a(s).
$$
用边层 (3) 对内表方向积分，费用 $C[g(s)/g(r)]^\theta$。这就得到 (3)。

在 (3) 将 $z$ 与另一枚任意同样远的 $w$ 互换，可见 $\Gamma_{xz}/\Gamma_{xw}$ 对内表的改变有一致相对小误差。也可任取 $y\in Q_r(o)$，换用
$$
       \boxed{\qquad
          \frac{\Gamma_{xz}(v)}{h_x(v)}=
              (1+o_d(1))\frac{\Gamma_{yz}(u)}{h_y(u)} .
       \qquad}                                                      \tag{4}
$$
因此对同一 $u$ 和非负内表 $a$，若 $F(u+a)\le1-d$，则
$$
       q_z(u+a)-q_z(u)
          =(1+o_d(1))\frac{\Gamma_{yz}(u)}{h_y(u)}
                                     [J(u+a)-J(u)] .                \tag{5}
$$
按 $u+t a$ 积分即可，允许内表直接穿过旧表。固定一次试验后，(4) 也允许对 $y$ 用非负窗，写为相应导数的比。尚未在整张表趋于首根时使用这些 $o_d(1)$。
