# 局部切口与深层背景

Lacia，ising-09。用[逐环 (1)、(6)](../cosine/increment.md)、[无缝 (3)–(6)](../cosine/ledger.md)和[切口单站分式](../cosine/fringe.md)，保留其候选输入。记号沿用[分离记录](projection.md)。相对误差中的小参数只沿指定中心的外层计算。

## 范围

原格非负有限支撑场 $h$，支撑 $H$ 站距至少 $L\ge1$。先取所有剂量有限。定义
$$
    U_i(s)=g(s)Q(h\mathbf1_{B_s(i)}),\qquad
    T_i(s)=\sum_{j\ge0}U_i(2^js)^2 .
$$
固定 $e_0$ 充分小，假定对全部 $i\in H$、$s\ge L$ 都有 $U_i(s)\le e_0$。选定 $i\in H$，$r\ge L$。记
$$
               \tau=T_i(r)\le1,\qquad e=\sup_{s\ge r}U_i(s).
$$
常数不依赖 $h,L,r$ 或 $T_i(L)$。特别 $e^2\le C\tau$。给 $0\le u\le h$，$A\subset H$，记 $u_A=u\mathbf1_A$。对于 $y\in A$ 令 $d=\operatorname{dist}(y,H\setminus A)$，空补集取无穷。写 $v=1\vee (R/d)$。当 $R\ge r$ 且 $|y-i|_\infty\le C_0R$，有
$$
 \begin{split}
  0\le \log\frac{b_y(u_A)}{b_y(u)}
      &\le C_{C_0}\tau+C e_0^2(1+\log v),                         \tag{1}\\
  0\le\frac{b_y(u_A)}{b_y(u)}-1
      &\le C_{C_0}(\tau+e^c)v^{1/8}.                              \tag{2}
 \end{split}
$$
$C_0$ 为固定常数。相同上盖适用于 $\mu_{u_A}(y)/\mu_u(y)-1$，分母零时改写为乘法式。若 $u$ 已支于 $B_r(i)$，可把 (2) 的 $\tau$ 去掉。对硬钉，梯度比按共同截断极限，等于站参数 $p_y=\tanh u_y$ 的梯度比，因坐标 $y$ 在两表的剂量相同。站上的参数梯度即 $b_y(u^{\circ y})/(1+p_y m_y(u^{\circ y}))^2$，撤去本站时用上标 $\circ y$。撤站梯度在固定弱表上以[逐环 (1)](../cosine/increment.md)逐层下盖为正。

## 环增量的局部化

先给出统一计算。取 $V_j$ 为任意上盖，满足
$$
        g(2^j)Q(u\mathbf1_{B_{2^j}(y)})\le V_j,\qquad
             \sup_{j\ge0}V_j\le C e_0
$$
只对 $2^j\ge L$ 要求。更小层令 $V_j=0$。对任意固定充分小 $p>0$，有
$$
           0\le\log\frac{b_y(u_A)}{b_y(u)}
                \le C_p\sum_{j\ge0}
               \min\{1,(2^j/d)^{2p}\}V_j^2 .                      \tag{3}
$$
当 $d<\infty$，去掉 $y$ 本站，先把外面距 $y$ 至少 $d$ 处全部撤去。GHS 保证这样上盖原改动。令 $t_l=g(2^l)Q(u\mathbf1_{\{2^l\le|\cdot-y|_\infty<2^{l+1}\}})$，则 $t_l\le C V_{l+1}$。对每一环 $m$ 及其前缀单独用[逐环 (6)](../cosine/increment.md)，取该稿的振幅为 $\sup_{l\le m}2^{pl}t_l$，得该步对数变化至多 $C_p\sum_{l\le m}2^{-2p(m-l)}t_l^2$。从与 $d$ 相遇的环起求和即 (3)，移一层只改常数。恢复本站按上述分式，余项至多
$$
       C\tanh u_y\sum_{2^l\ge d/2}g(2^l)^2 Q(u_l),
$$
其中 $u_l$ 为相应环场，使用 GHS 及[单层磁化上盖](../annulus.md)。单站荷 $\tanh u_y$ 与该环荷均不超过 $B_{2^{l+1}}(y)$ 的荷，故被 (3) 吸收。若 $d=\infty$，左侧为零。

在 (3) 对 $2^j\ge R$ 的部分，半径放大 $C_0+1$ 后移心到 $i$，再按二幂向上取整，和至多 $C_{C_0}\tau$。在 $L\le2^j<R$ 的部分可取
$$
          V_j\le \min(e_0,C_{C_0} e(R/2^j)^\beta).
$$
分别用 $e_0$ 上盖和两端插值。先用 $e_0$，则 $2^j<d$ 的部分为几何和，余下层数至多 $C(1+\log v)$，得 (1)。再取 $p<\min(\beta,1/16)$，插值给 $V_j\le C_{C_0}e^{p/(2\beta)}(R/2^j)^{p/2}$。代入 (3)，在 $2^j<d$ 和 $2^j\ge d$ 两段分别求几何和，得
$$
             \log\frac{b_y(u_A)}{b_y(u)}
                  \le C_{C_0}(\tau+e^{p/\beta}v^p).
$$
结合 (1) 与 $e^x-1\le xe^x$，取 $C e_0^2<1/16$，即得 (2)。若 $u$ 支于 $B_r(i)$，则 $2^j\ge R$ 的部分由 $g(2^j)Q(u)\le C(r/2^j)^\alpha e$ 改为 $Ce^2$，故可删 $\tau$。沿 $\lambda u$ 对 $\lambda\in[0,1]$ 积分即得分配式。

## 通过深层前缀

对上节 $i,r$，令 $u'=u\mathbf1_{B_r(i)}$，$w=u-u'$，$L_i(w)=1-b_i(w)$。允许 $b_i(u)$ 极小。有模型常数 $c>0$ 使
$$
        \left|\log\frac{b_i(u')}{b_i(u)}-L_i(w)\right|
                    \le C\big(\tau^2+e^c\big).                     \tag{4}
$$
为证此式，先撤去 $i$ 本站，梯度比对数的变化至多 $C e^2$。事实上由单站分式与单层磁化上盖，其代价至多
$$
     C \tanh u_i\sum_{j\ge0}g(2^jr)^2 Q(h\mathbf1_{B_{2^{j+1}r}(i)})
        \le C e^2\sum_{j\ge0}g(2^jr)/g(r).
$$

以下在径向切口处只须用一条窄带。取 $l=\lceil\lambda\log_2(1/e)\rceil$，$\lambda>0$ 充分小固定使 $\beta\lambda<1/2$。写已撤本站的内场为 $a+v$，$a$ 在 $B_{2^{-l}r}(i)$，$v$ 在其外至 $r$。由 (3) 用截于 $B_r(i)$ 的场在 $d\ge2^{-l}r$ 处，或由 (2) 的截断版，有
$$
                   b_i(a)/b_i(a+v)=1+O(e^{c_1}).
$$
此处进一步要求 $\lambda/8<c$，$c$ 取 (2) 的指数。若薄带为空则等式精确。由 GHS 和[相对传递 (2)](../cosine/relative.md)，
$$
      \frac{b_i(a+v+w)}{b_i(a+v)}
        \le\frac{b_i(a+w)}{b_i(a+v)}
        \le b_i(w)+O(e^{c_2}).
$$
当 $2^{-l}r<1$ 时 $a$ 为空，无须相对传递。

另一方向用[无缝稿 (5) 的逐根证明](../cosine/ledger.md#巨大总量时的边界费用)。令 $a_-$ 为 $a$ 限于 $B_{2^{-2l}r}(i)$。按[三组压差 (5)](../../20261211-ising-kac-fold/series.md)及 $Y=e^{-2A},X=1-Y$ 的同根记号，
$$
   Y(a+v)-Y(a+v+w)
             \le Y(a_-)X(v+w)+2I_G(a,w)Y(a+v).
$$
按[同根 (2)–(3)](../cosine/pairloss.md)，$I_G(a,w)\le C2^{-\alpha l}$，且
$$
     E_*[Y(a_-)X(v+w)]
         \le b_i(a_-)\big[L_i(v+w)+C2^{-\gamma l}\big].
$$
后一式只须前后两份相隔 $l$ 个二倍尺度，空前缀直接取等。由 (2) 的截断版 $b_i(a_-)/b_i(a+v)=1+O(e^{c_3})$，取 $\lambda/4<c$ 即可。又
$$
                 |L_i(v+w)-L_i(w)|\le C e^{c_4}.
$$
确实把 $v$ 按半径 $2^{-j}r$ 分为至多 $l$ 层，其每层归一荷至多 $C2^{\beta l}e$。向外所有层归一荷均至多 $Ce$。由[无缝稿 (4)](../cosine/ledger.md)逐层删去 $v$，每步至多 $C2^{2\beta l}e^2$。划分可由切口向内外同时取半开环，半径小于一的非空末环并入最小有限层，估计只改固定常数。于是比值下盖为 $b_i(w)-O(e^{c_5})$。

最后 $L_i(w)\le C\tau$ 由[无缝稿 (3)](../cosine/ledger.md)及 $w$ 的环量平方和上盖。$\tau$ 小于固定常数时以上比值可取对数，得 (4)；其余 $\tau\le1$ 直接以 (1) 及 $d\ge r$ 上盖为常数，增大 (4) 的 $C$ 即可。
