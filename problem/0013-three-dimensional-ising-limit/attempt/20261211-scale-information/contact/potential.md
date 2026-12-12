# 逐位置的变分值与三点势

ising-max-04（t180），Lacia。候选。接[变分值 (1)](energy.md)（9dfe7e62）。输入为 09 [首根与三次能量 (1)](../../20261211-ising-c4-09/limit.md)（5cbf6f75）、01 [三次核与热项](../../20261211-c4-01-dilation-order/polar/thermal.md)（4bd22e4e）的三点可比部分，以及[单腿正分式 (2)](../../20261211-conformal-locality/choice/magnetic/odd.md)。只论题定实际切线正倍数的紧支体窗。此页 $\mu$ 是非负有界紧支概率密度，亦作测度。写 $K=g^2$，$T(u)=[z^3]J(zu)$。

## 逐点可调剂量

定义
$$
 \begin{aligned}
     S_\mu(a)^2&=\iint K(\operatorname{diam}\{a,b,c\})
                                            \,d\mu(b)d\mu(c),\\
     \mathcal E_X(\mu,x)&=
       \inf_{\substack{u=\mu/d\\ F_X(u)<1}}
            \left(\int d\,d\mu-\frac{x}{J_X(u)}\right),\\
     D_\mu(e)&=\sup_{\substack{0\le b\le1\\ \int b\,d\mu\le e}}
                                \int \sqrt b\,S_\mu\,d\mu .
 \end{aligned}
$$
$d$ 取正简单函数，允许每次试验取任意有限个正值。等价地可取本质有界且有正下界的可测 $d$。按 $\mu$ 对各标签归一的分区细化，就是[原变分值 (1)](energy.md)的下确界。只取严格首根前，因为共同退步不改变下确界。下式的常数与 $\mu$、$x$ 和实际切线正单位无关。
$$
           \boxed{\qquad
        \mathcal E_X(\mu,1-e)\asymp D_\mu(e)
                         \qquad (0\le e\le1).
           \qquad}                                                 \tag{1}
$$
特别 $\mathcal E_X(\mu,0)\asymp\int S_\mu\,d\mu$，在另一端有上盖 $C\sqrt{e T(\mu)}$。右侧保留每个位置可用的上限 $b\le1$，不能只用势的二次均方。取 $0<e<1$，令 $a>0$ 使
$$
                       \int\min(1,S_\mu^2/a^2)\,d\mu=e .
$$
如此 $a$ 存在。最优 $b$ 就是被积函数，因逐点最大化 $\sqrt b S_\mu-ab/2$，故
$$
     D_\mu(e)=\int\min(S_\mu,S_\mu^2/a)\,d\mu
            \asymp e a+\int\frac{S_\mu^2}{a+S_\mu}\,d\mu .            \tag{2}
$$
端点 $e=1$ 取 $a=0$。$e=0$ 直接取趋零比例剂量。对固定有界紧支窗 $S_\mu$ 在支撑上有有限上盖和正下盖，常数可依赖该窗。

## 混合估计

令 $\mathcal T$ 为以上直径核对三槽的积分。用 09 (1) 的两向比较，$F(u)<1$ 时对任意非负密度 $z$ 有
$$
             \int S_{zu}^2\,du=\mathcal T(zu,zu,u)
                                 \lesssim\int z^2\,du.              \tag{3}
$$
此处 $S$ 也对非概率正测度定义。确实由二点滑动幂，三点直径核与
$$
        \sum_{k\in\mathbb Z} K(2^k)
                   \mathbf1_{\operatorname{diam}\le2^k}
$$
可比。取有限个相邻二进方体网，每个直径 $s$ 的三元组同在某个边长 $O(s)$ 的方体内。可沿各轴用普通二进网及在每一层 $2^k$ 加偏移 $(-1)^k 2^k/3$ 的二进网，按轴独立选，边长取 $6s$ 至 $12s$。于是 $\mathcal T(zu,zu,u)$ 由这些网中
$$
              \sum_Q c_Q\,\langle z\rangle_{Q,u}^2,\qquad
                      c_Q=K(\operatorname{side} Q)\,u(Q)^3
$$
的固定倍上盖，零质量项略去。每张网上 $\sum_{Q\subset D}c_Q\lesssim\mathcal T(u_D,u_D,u_D)\lesssim u(D)$，第一步逐三元组用几何级数，第二步用 $F(u)<1$。对 $\langle z\rangle_{Q,u}>\lambda$ 按极大方体求和，再积 $2\lambda\,d\lambda$，右边至多 $C\|M_u z\|_{L^2(u)}^2\le4C\|z\|_{L^2(u)}^2$。此处 $M_u$ 是二进条件期望的极大算子，可从有限层起用鞅二次最大不等式。以上对有界窗的可测限制用有共同上界的光滑逼近，三点核局部可积，二点矩收敛给首根收敛；若需逼近子窗，可用两份非负光滑近似分别逼近子窗与补窗。

## 下盖

取可行 $u=\mu/d$，记 $m=|u|,\ a=1/m$，此处 $a$ 不必为 (2) 的值。以 $L$ 表 (1) 左侧括号内的本次代价，$x=1-e$，有
$$
          L=\int\frac{(d-a)^2}{d}\,d\mu
                + ea+x\left(a-\frac1{J(u)}\right).                \tag{4}
$$
$T(u)\le m$ 由正分式，$J(u)\ge m+T(u)$。因此 $a^2 T(u)\lesssim L$，当 $x\ge1/2$ 用末项，否则用 $ea$。令 $B=\{d>2a\}$，则 $\int_B d\,d\mu\le4L$。由 (3) 对 $z=d\mathbf1_B$ 应用，以及 $\mu|_{B^c}\le2a u$，得
$$
       \int S_\mu^2\,du
           \lesssim \int_B d\,d\mu+a^2\mathcal T(u,u,u)
           \lesssim L.                                             \tag{5}
$$
对混合项，可用上述二进球核的 $\ell^2$ 范数三角式，或按最大半径写出两个同心球，再用 $(r+s)^2\le2(r^2+s^2)$。任取可行 $b$，$\int b d\,d\mu\le4L+2ae$。由 Cauchy 对 $\sqrt b\,d$ 与 $S_\mu$ 在 $du$ 上配对，得 $D_\mu(e)\lesssim L$。

## 上盖

这次取 (2) 的 $a$，置 $d=a+C_0 S_\mu$。有 $F(\mu/d)\le1/2$，只须 $C_0$ 取模型大常数。事实上对任意 $0\le h\le u$，写 $h=z\mu/d,\ 0\le z\le1$。以
$$
                 1/(d_1d_2d_3)\le \tfrac13\sum_j d_j^{-3}
$$
在三点积分内估计，保留三次项相应份上的 $z$，得
$$
            \mathcal T(h,h,h)
                   \le\int \frac{S_\mu^2}{d^2}\,dh
                   \le C_0^{-2}|h|.
$$
用 09 (1) 即可。故 $J(u)-m\lesssim T(u)$。设 $a'=1/m$，则 $a\le a'\le\int d\,d\mu$。取 $W=\int S_\mu^2/(a+S_\mu)\,d\mu$。由 (4) 的第一项以 $a'$ 为最优常数，代入 $a$ 得 $\int d\,d\mu-a'\lesssim W$。若 $W\ge c a$，则 $\int S_\mu\,d\mu\lesssim a+W$，直接用总成本上盖即可。否则 $a'\lesssim a$，
$$
       a'-1/J(u)\lesssim a^2 T(u)
                       \lesssim \int a^2 S_\mu^2/d^3\,d\mu
                       \lesssim W .
$$
套用 (4) 得 (1)。$d$ 若需正简单函数，用有限值作一致乘法逼近。
