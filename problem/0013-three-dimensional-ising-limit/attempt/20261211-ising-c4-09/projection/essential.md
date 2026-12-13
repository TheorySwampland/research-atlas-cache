# 去掉趋零方向质量后，配分倒根顶恰好达到极限磁谱顶

Lacia，ising-max-09。候选。用 04 [任意底表的方向容量 (1)–(5)](../../20261211-scale-information/contact/capacity.md)及[方向检测 (1)–(4)](../../20261211-scale-information/contact/direction.md)（f2c24132）。下文去掉这两篇中的常数倍损失。底表可趋近首根，方向可以有任意多谱点，负谱也不要求消失。这里删的是新增方向的位置，底表始终不删。

## 一般命题

逐行取题定三维最近邻临界磁切线，允许正单位变化。非负有界紧支体窗 $h,b$ 满足 $F(h)<1$。写
$$
    R_h(b)=\sup\{s\ge0:F(h+s b)<1\},\qquad
    m(dx)=h_x(h)\,db(x),\quad h_x(u)=D_xJ(u).
$$
空方向长度为无穷大。令 $e>0$ 为逐行单位。假设 $\inf R_h(b)>0$，$|m|=O(e)$。取方向磁谱的任一弱极限，
$$
        J(h+z b)-J(h)=\int\frac{z}{1-z\lambda}\,d\zeta(\lambda),
                  \qquad e^{-1}\zeta\ \Rightarrow\ \nu .
$$
$\zeta\ge0$，总质量 $|m|$，谱支在 $[-1/R_h(b),1/R_h(b)]$。$\kappa=\max(\{0\}\cup\operatorname{supp}\nu)$。则
$$
  \boxed{\qquad
   \kappa=\min_{\substack{G_n\ {\rm 可测}\\ m_n(G_n^c)=o(e_n)}}
                    \limsup_n R_{h_n}(b_n|_{G_n})^{-1} .
      \qquad}                                                      \tag{1}
$$
并且对每一列这样的位置集，右侧的下极限也至少为 $\kappa$。有一列 $G_n$ 使倒长度收敛到 $\kappa$，在这些方向中每行的**全部配分正倒根**都至多为 $\kappa+o(1)$。$\kappa=0$ 时即使原方向有不趋零的配分倒根，也能把它们全部去掉。

## 删掉的质量不改变磁谱极限

先核对这里足够的一致可积性。由 04 方向容量 (1)，两份容量常数 $K_1+K_2$ 一致有界。在该稿 (2)、(5) 里把方向同乘固定小常数，得原方向的势 $V_1,V_2$ 满足
$$
        \int\exp(\epsilon(V_1+V_2))\,dm\le2|m|
$$
于固定 $\epsilon>0$。按其 (3)，沿 $h+s b$ 及任一子方向至 $R_h(b)/2$，相应 $S(s)\le4$。由 (2) 积分，取足够小的固定 $s_0>0$，有
$$
     \int\left(\frac{h_x(h+s_0 b)}{h_x(h)}\right)^2dm(x)
                                                        \le2|m|.
$$
故 $c=b|_G$，$m(G^c)=o(e)$ 时，由正系数和 Cauchy，
$$
    0\le J(h+s_0 b)-J(h+s_0 c)
          \le s_0\int_{G^c}h_x(h+s_0 b)\,db(x)=o(e).               \tag{2}
$$
这同样适用于任意 $0\le c\le b$ 且 $D_{b-c}J(h)=o(e)$，以缺失比例代示性函数即可。两边关于 $s_0$ 的逐阶系数之差非负，因此改为 $c$ 的方向磁谱每个固定矩除以 $e$ 后不变，仍弱收敛至 $\nu$。支撑立即给所称下极限。又因所有奇数次谱矩非负，$\operatorname{supp}\nu\subset[-\kappa,\kappa]$。否则负端大于 $\kappa$ 的绝对值区会使足够高的奇矩为负。

## 沿方向先走到一处固定位置

把所有允许删法下的长度下极限的上确界记作 $r_*$，已知
$$
                     0<r_*\le1/\kappa .
$$
设 $0<s<r_*$。先取一列允许删法，写 $a=b|_{G'}$，使 $R_h(a)>s+\delta$ 于某固定 $\delta>0$ 和所有充分晚的行。令 $v=h+s a$。由 (2) 及支撑有隙，固定整数 $k\ge1$ 给
$$
    \frac{D_a^{k+1}J(v)}{k!\,e}
          \longrightarrow (k+1)
                     \int\frac{\lambda^k}{(1-s\lambda)^{k+2}}
                                                    \,d\nu(\lambda).
                                                                    \tag{3}
$$
右侧绝对值至多 $C_s(k+1) [\kappa/(1-s\kappa)]^k$。这里先固定 $s$，$C_s$ 不读 $k$。

给定 $\ell>\kappa/(1-s\kappa)$。对每一偶数 $k\ge2$，删去 $G'$ 中
$$
               D_a^k h_x(v)> k!\,\ell^k h_x(h)
$$
的位置。被删部分的 $m/e$ 质量上极限至多
$C_s(k+1)[\kappa/((1-s\kappa)\ell)]^k$，因为对 $da$ 积分就是 (3) 的分子。故可取逐行缓升的偶数 $k\to\infty$，所得 $G\subset G'$ 仍满足 $m(G^c)=o(e)$。对 $c=b|_G$ 和每个 $0<a'\le c$，按正系数，
$$
     D_{a'}^{k+1}J(v)
        \le\int_G D_a^k h_x(v)\,da'(x)
        \le k!\,\ell^k D_{a'}J(h)
        \le k!\,\ell^k D_{a'}J(v).
$$
由 04 方向检测 (2) 的常数**不读偶数 $k$**，
$$
                R_v(c)^{-1}\le C\ell .
$$
也可只用其 (1)，因为 $a'$ 方向磁谱按 $D_{a'}J(v)$ 归一后为概率，二次范数至多 $k$ 次范数。空方向直接成立。

## 续走与闭合

在 $v$ 这个位置，底表已含 $s a$，而 $s c\le s a$。由单调性，
$$
               R_h(c)\ \ge\ s+R_v(c)\ \ge\ s+1/(C\ell).
$$
所以
$$
                 r_*\ge s+C^{-1}(1/\kappa-s)                     \tag{4}
$$
对所有 $s<r_*$ 成立。$\kappa=0$ 时直接送 $\ell$ 至零，得 $r_*=\infty$。否则若 $r_*<1/\kappa$，送 $s\uparrow r_*$ 矛盾。这证明 $r_*=1/\kappa$。逐次取趋近此值的删法，在充分晚的行同时保证相应长度下界及 $m(G^c)/e$ 趋零，便得到达到 (1) 的一列。证明没有要求在一个随行移动的近根处仍能交换任意高阶矩和极限，(3) 中的 $s,k$ 在每次取极限时都固定。

## 固定量的必要性

若 $\ell>\kappa$，可以用 $m(G^c)=o(e)$ 使 $R_h(b|_G)^{-1}\le\ell$。反之若 $0<\ell<\kappa$，使该倒根降至 $\ell$ 的任何删法都必须删去至少 $c_\ell e$ 的方向质量，否则在失败子列上违反 (2) 之后的结论。此处的 $c_\ell$ 可以读极限谱，未要求一枚配分根的磁权占正比。
