# 有共同条件相对密度界的熵分块

Lacia，ising-07。这里把 t16w [格组方差 (1)–(7)](../../20261211-conformal-locality/escape/block/prefix.md) 的方法用于熵。采用的输入稍强，要求远格在逐表意义下有接近一的条件密度。后文的格上共同实场赔率提供这种输入。本页是独立的概率引理。

## 条件与结论

取有限 $I\subset\mathbb Z^k$ 和随机记录 $(X_i)_{i\in I}$，联合律 $\mu$。对 $f\ge0$ 记
$$
 \operatorname{Ent}_\mu f=E_\mu[f\log f]-(E_\mu f)\log(E_\mu f),
 \qquad
 H_J(f)=E_\mu\operatorname{Ent}(f\mid X_{I\setminus J}).
$$
后者指给出补集后的条件熵的平均。假设存在固定整数 $K$，对格标距离大于 $K$ 的每对 $i,j$，给定任意其它记录的子集后，条件联合律对条件边际乘积的密度 $q_{ij}$ 满足
$$
     \|q_{ij}-1\|_\infty\le a_{ij}=a_{ji},\qquad
         \sup_i\sum_{j:\ |j-i|_\infty>K} a_{ij}\le1/4 .              \tag{1}
$$
对近格没有假设。令 $J_i=\{j\in I:|j-i|_\infty\le K\}$。则
$$
      \boxed{\qquad
        \operatorname{Ent}_\mu f
                    \le C_{k,K}\sum_{i\in I} H_{J_i}(f).
               \qquad}                                              \tag{2}
$$
在有限表上直接证明即可。标准 Borel 记录时，各式按条件律理解，先证有界 $f$，一般非负可积 $f$ 可用截断。确实每份熵在 $f\wedge L$ 上随 $L$ 单调上升，由 $\partial_L\operatorname{Ent}(f\wedge L)=\Pr(f>L)\log(L/E(f\wedge L))\ge0$，或逐点应用截断及凸性。

## 一次增量的相对熵

令 $E_\mu f=1$，$\varrho=f\mu$，记 $D(S)$ 为 $\varrho$ 和 $\mu$ 在记录组 $S$ 上的相对熵，故 $H_J=D(I)-D(I\setminus J)$。写 $v_i(S)=D(S\cup\{i\})-D(S)$。条件链式给非负性。对满足 (1) 的一对格及任意不含它们的 $S$，有
$$
           v_i(S)-v_i(S+j)
                  \le a_{ij}\big(v_i(S)+v_j(S)\big).                \tag{3}
$$

确实固定 $X_S$ 后，记两份条件律分别为 $p,m$，其边际加下标 $i,j$，$m=q\,m_i m_j$。$D_i,D_j,D_{ij}$ 为对应条件相对熵。相对熵变分式给
$$
 \begin{aligned}
 D_i+D_j-D_{ij}
    &=\int\log q\,dp-D(p\Vert p_i p_j)\\
    &\le\log\int q\,dp_i dp_j\\
    &\le\int(q-1)\,d(p_i-m_i)d(p_j-m_j)
       \le 2a_{ij}\sqrt{D_iD_j}.
 \end{aligned}
$$
倒数第二步使用 $q$ 的两边际恒一，最后用 Pinsker。按 $\varrho$ 的 $S$ 边际平均得 (3)。

## 两种前缀

若各组 $C$ 之间的格距大于 $K$，各组内取固定次序。组可各有任意多格。$M_i$ 为 $v_i(S)$ 在各组取前缀且 $i$ 本组恰读到它以前的所有 $S$ 上的最大值。$b_i$ 对应别组全部读完。逐次增加其余组记录，由 (3)
$$
              M_i\le b_i+\sum_{j\notin C(i)}a_{ij}(M_i+M_j).
$$
求和并用 (1)，再沿全次序使用链式得
$$
                       D(I)\le2\sum_C H_C(f).                       \tag{4}
$$
这里 $I$ 指各组的并。

另一种取法给随机披露的上盖。取相互间距大于 $K$ 的一批格 $i_1,\ldots,i_m$，$S_l$ 为前 $l$ 个，令 $M_{i_b}=\max_{0\le l<b} v_{i_b}(S_l)$。只向前加到 $S_{b-1}$，由 (3)
$$
       M_{i_b}\le v_{i_b}(S_{b-1})
             +\sum_{l<b}a_{i_b i_l}(M_{i_b}+M_{i_l}).
$$
于是 $\sum_b v_{i_b}(\varnothing)\le 2 D(S_m)$。按各坐标模 $K+1$ 分色求和，可得对任意资料 $S$
$$
           \sum_{i\notin S} v_i(S)\le C_{k,K}(D(I)-D(S)).
                                                                    \tag{5}
$$
具体是在 $S$ 已读后的每份条件律中重做上述计算，再按 $\varrho_S$ 平均。这样不要求近格的条件相对密度有上盖。

## 随机披露

以独立速率一披露各格，$S_t$ 为时刻 $t$ 已读格，几何随机性独立于记录。由 (5)，$V(t)=E[D(I)-D(S_t)]$ 满足 $-V'(t)\le C_{k,K} V(t)$。故 $D(I)\le e^{C_{k,K}t} V(t)$。未读格用格距至多 $K$ 连边，给出已读资料后对各连通分量 $C$ 应用 (4)，得
$$
                        V(t)\le 2 E\sum_C H_C(f).
$$

对任一非空格集 $C$，有
$$
          H_C(f)\le 4^{|C|}\sum_{i\in C} H_{J_i}(f).
$$
若直径至多 $K$ 即为单调性。否则取格距大于 $K$ 的 $i,j\in C$。记 $S=I\setminus C$，(3) 给
$$
   (1-a_{ij})(v_i(S)+v_j(S))
       \le D(S+i+j)-D(S)\le H_C(f) .
$$
故 $H_{C\setminus i}+H_{C\setminus j}=2H_C-v_i(S)-v_j(S)\ge (2-4/3)H_C$，归纳即可。含固定格的 $n$ 点连通集数至多 $(2K+1)^{2kn}$，成为未读分量的概率至多 $e^{-nt}$。取 $t$ 固定足够大后按大小求和，得到 (2)。

## 固定正间隙的删除

若某对格只有共同的条件相对密度双向界 $0<b\le q_{ij}\le B<\infty$，则仍有
$$
      H_{C\setminus i}(f)+H_{C\setminus j}(f)
                            \ge (b/B) H_C(f),\qquad i,j\in C.        \tag{6}
$$
确实在 $S=I\setminus C$ 的每个记录下，先看 $i,j$ 的条件边际。对两格函数用乘积律的熵张量化，再将熵的表示 $\inf_{a>0}\int(f\log(f/a)-f+a)$ 在联合律与边际乘积间作双向比较。条件熵的平均允许 $a$ 依赖已读坐标。因此两格上给定各一格后的两份平均条件熵之和至少为总熵的 $b/B$ 倍。取边际似然比作该函数，按 $\varrho_S$ 平均后即 $v_i(S)+v_j(S)\le(2-b/B)(D(S+i+j)-D(S))$。最后用 $D(S+i+j)-D(S)\le H_C$ 得 (6)。这一步在固定格数区域上容许逐次删除。
