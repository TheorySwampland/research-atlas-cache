# 容量相当且外部总磁化小的扩集

取固定原格，$A\subset S$ 为有限集。沿用[三次容量](../capacity.md)的全正硬钉磁荷 $C(A)$，$q_r=G(0,re_1)$，$g_r=\sqrt{q_r}$，$B=\max_{i\in S}\sum_{j\in S\setminus\{i\}}G(i,j)$。用 $m_i(D)=E[\sigma_i\mid\sigma_D\equiv+]$。常数只依模型，不要求间距下盖，$B$ 亦可大。

**扩集。** 存在 $A\subset D\subset S$，使
$$
 \boxed{\qquad
      C(D)\le C_0 C(A),\qquad
      \sum_{i\in S\setminus D}m_i(D)\le C_0 B C(A).
        \qquad}                                                     \tag{1}
$$
还可用同一个 $D$ 使
$$
        \sum_{i\in S\setminus D}m_{ki}(kD)
                      \le C_0 k^{b-2a} B C(A)\qquad(k\ge1),           \tag{2}
$$
采用[逐站硬翻稿](profile.md)的滑动幂。此处**不取** $D=A$。某些站阵很密集，$A$ 对近处站的总磁化直接求和可能远大于右端。

## 一枚连续变化的三次势

下文半径 $r,s$ 取 $1,2,4,\ldots$，以 $Q_r(i)$ 表最大范数闭盒。写
$$
 K_s(i,j,l)=\prod_{\alpha=1}^3
  \left(1-
    \frac{\max(i_\alpha,j_\alpha,l_\alpha)
              -\min(i_\alpha,j_\alpha,l_\alpha)}s\right)_+,\qquad
 K=\sum_s q_s K_s .
$$
$K$ 与[三次容量](../capacity.md)中的核逐项可比，因只须在直径四倍以上取第一项作下盖。对非负有限权 $w$，写
$$
       P_w(i)=\sum_{j,l}K(i,j,l)w_jw_l,\qquad
       E_K(w)=\sum_i w_iP_w(i).
$$
有
$$
       P_w(i)\asymp \sum_s q_s w(Q_s(i))^2 .                        \tag{3}
$$
上盖由支撑给出。反向在第 $4s$ 档内取 $j,l\in Q_s(i)$ 即可。

若 $A$ 非空，在全体支于 $A$ 的非负权上最大化 $|w|-E_K(w)/3$。对角项保证最大值达到。沿单坐标变动得
$$
     P_w(i)\ge1\quad(i\in A),\qquad
     P_w(i)=1\quad(w_i>0).
$$
于是 $E_K(w)=|w|$，$\max_i w_i\le C$。按[三次容量 (1)](../capacity.md)，将 $w$ 缩小固定倍即得 $|w|\le C C(A)$。反向由同稿取近极值权，缩小固定倍后目标值至少为 $c C(A)$，故 $|w|\asymp C(A)$。又由 (3) 知
$$
           w(Q_s(i))\le C/g_s\qquad(i\in\mathbb Z^3).
                                                                    \tag{4}
$$
盒内有质量时移到其中任一有质量的站并将半径加倍即可。记 $P=P_w$。

## 局部高势集的容量

对任意非负有限权 $v$、有限集 $H$，若在 $H$ 上均有
$$
                 \sum_s q_s v(Q_s(j))^2\ge u>0 ,
$$
则
$$
                       C(H)\le C_1 |v|/\sqrt u.                    \tag{5}
$$
确实，取 $H$ 自己的上述平衡权 $w_H$。每个 $j\in\operatorname{supp}w_H$ 至少有一个 $s$ 使
$$
            v(Q_s(j))\ge c\sqrt u\, w_H(Q_s(j)),
$$
否则逐项平方求和与 (3) 及 $P_{w_H}(j)=1$ 矛盾。对每个中心取这样一盒，按半径从大到小依次选，只在尚未覆盖的中心选盒。选中盒覆盖全部中心，且重叠度至多八。确实，含同一点的选中盒按中心相对该点所在正负卦限分组，零坐标依固定规则归组。同组较晚中心必已落在较早盒内。对选中盒求和即得 (5)。

取 $t\in[1/4,1/2]$，置
$$
                  D_t=\{i\in S:P(i)\ge t\}.
$$
它包含 $A$，且由 (3)、(5) 得 $C(D_t)\le C C(A)$，对全部 $t$ 一致。接下来只为总磁化选择一枚 $t$。

## 以径向振幅支付外部总磁化

若 $j\in Q_{2r}(i)$，对 $s> r$ 用 $K_s$ 在首站的 $C/s$ Lipschitz 性。该差非零时另两站都在 $Q_{4s}(i)$。故
$$
 \begin{aligned}
    P(j)-P(i)
       &\le \sum_{s\le r} q_s w(Q_s(j))^2+F_r(i),\\
    F_r(i)&=C\sum_{s>r}\frac rs g_s\,w(Q_{4s}(i)).
 \end{aligned}                                                      \tag{6}
$$
此处先得 $(r/s)q_s w(Q_{4s}(i))^2$，再用 (4)。设 $D_{ir}(t)=D_t\cap\{j:r\le |j-i|_\infty<2r\}$。若 $i\notin D_t$，则 $u=t-P(i)>0$。当 $u>2F_r(i)$，在 $D_{ir}(t)$ 上的近处和至少为 $u/2$，由 (5) 用 $v=w\mathbf1_{Q_{4r}(i)}$ 得
$$
                 C(D_{ir}(t))\le C w(Q_{4r}(i))/\sqrt u .
$$
其余 $u$ 用整盒容量上盖 $C/g_r$。因此
$$
   \int_{1/4}^{1/2}\mathbf1_{\{i\notin D_t\}}
                       q_r C(D_{ir}(t))\,dt
       \le C q_r w(Q_{4r}(i))+C g_r F_r(i).                         \tag{7}
$$
积分只付 $\int_0^{1/2}u^{-1/2}du$。当 $i\in A$，左端为零。其余 $i$ 有 $w_i=0$。先对 $r$ 求和，注意
$$
             \sum_{r<s} g_r\, r/s\le C g_s
$$
由滑动上指数 $b<1$ 成立。因此 (7) 的右端之和至多为
$$
        C\sum_s q_s w(Q_{4s}(i))
                       \le C'\sum_{l\ne i}G(i,l)w_l .
$$
再对 $i\in S\setminus A$ 求和至多为 $C B |w|$。可选定同一个 $t$，使得
$$
                \sum_{i\in S\setminus D_t}\sum_r
                         q_r C(D_{ir}(t))\le C B C(A).             \tag{8}
$$
由[逐站硬翻的细层上盖](profile.md#细层上盖)，
$$
              m_{ki}(kD_t)\le C k^{b-2a}\sum_r q_r C(D_{ir}(t)).
$$
因此 (8) 同时给 (1) 和 (2)，$A=\varnothing$ 时直接取空集。

## 任意两表的隐号耦合

采用[先平均标签](marginal.md)的两层和表 $Z_i=\sigma_i+\tau_{ki}$、远端读数 $L_X,L_Y$，也允许[隐号稿 (2)](hidden.md)中的有限远根。只须 $B$ 为足够小常数，$k\ge1$ 任意。对任意两表 $z,z'$，设 $A=\{i:z_i\ne z'_i\}$，**不要求**两表有序。则存在条件耦合，使两层的全部改动落在 $D\cup V$，其中 $D$ 满足 (1)–(2)，$V\subset S\setminus D$ 为随机集，满足
$$
                    E|V|\le C B C(A).                             \tag{9}
$$
特别有
$$
 \boxed{\quad
 \begin{aligned}
   |E[L_X\mid Z=z']-E[L_X\mid Z=z]|&\le C C(A),\\
   |E[L_Y\mid Z=z']-E[L_Y\mid Z=z]|&\le C k^b C(A).
 \end{aligned}
 \quad}                                                             \tag{10}
$$
确实，先任意耦合 $D$ 上的完整分配。在 $D$ 外只剩共同零标签的隐号未给出。两表在外部使用同一套隐号输入时，$i$ 的条件正率差至多为 $C[m_i(D)+m_{ki}(kD)]$，先在两层各用正负夹逼、[共同实场差](../../box/posterior.md)，再用有限能量比较两层半对数赔率。输入本身有错配的影响矩阵仍用[隐号稿 (4)](hidden.md)。在外部取共同热浴的平稳耦合，列和 $C B$ 可吸收，故由 (1)–(2) 直接得到 (9)。$D$ 内可以全部错配，对第一层全部改动付 $C C(D)+C |V|$，对第二层付 $C k^b C(D)+C|V|$，即得 (10)。

作为应用，在[分层网格 (6)](net.md)的正概率上集耦合中，记 $A=\{i:Z_i<Z'_i\}$，可把该式改为
$$
   E[J(Z)\mid\mathcal U]\ge
             c\,E C(A)-C\,E[C(A)\mathbf1_{\{Z\notin\mathcal G\}}].
                                                                    \tag{11}
$$
只须有一种该类有序耦合使坏基点上的期望容量占比充分小。这一比例尚未由不带权的坏率推出。(9) 的 $D$ 内支付全容量，故也不能直接代替[先平均标签 (2)](marginal.md)的有方向比较。
