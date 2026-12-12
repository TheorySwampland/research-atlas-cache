# 有号磁荷的二次外推与全尺度相位序

Lacia，ising-01。候选。沿用[有号计数 (1)–(6)][cone]的三维实际切线、正场单位、体窗及上游前提。下文直接比较两条实际切线。它们不必共同回返，也不必是另一对场的共同短距极限。所得参数有固定因子损失，不能认作[全排名 (1)][count]的最优常数。

## 一条场上的外推

记 $F=\lambda_1$ 为首个正 Lee–Yang 根的倒数，$J=H/M$ 是远端正弦磁荷与特征函数之比，$P(f)=[t^3]J(tf)$，$k$ 为有号整数计数。正窗的总质量记 $|f|$。令 $B<\infty$。有只依赖 $B$ 和模型的 $s,c,C>0$，使得对任意一条实际场和任意两枚非负光滑紧支窗，
$$
 \boxed{\quad
   F(U)\le B,\quad F(V)\le s,\quad M(U-V)\ne0,\quad k(U-V)=0
   \quad\Longrightarrow\quad
   J(U-V)\ge |U|-|V|+cP(U)-CP(V).
 \quad}                                                        \tag{1}
$$
两窗不要求分开。这里 $F(U)$ 允许超过一。

由[三标估计 (3)–(4)][cubic]及二分盒估计，$P(f)$ 与 $\sum_Q K(r_Q)f(Q)^3$ 两侧可比，故 $P(f+g)\le C(P(f)+P(g))$。正窗上所有混合三次项非负。以 $P(U,U,V)$ 表对称极化，代入 $aU+V$ 再除以 $3a^2$，得到
$$
        P(U,U,V)\le C aP(U)+ C a^{-2}P(V) \qquad (a>0).          \tag{2}
$$
[离散磁荷表示 (2)][pick]给 $P(f)\le F(f)^2 |f|$，并且在 $F(f)<1$ 时有
$$
        0\le J(f)-|f|-P(f)\le \frac{F(f)^2}{1-F(f)^2}P(f).
$$
由[删图 (2)–(3)][delete]的虚磁化逐系数非负，先送远标、再按[磁泛函传递 (3)][charge]送格距，固定窗上的 $J$ 在零附近对正方向有非负多元 Taylor 系数。故 $J(tU-V)$ 在零源展开的五阶及更高项的绝对值之和由最后一式在 $f=tU+V$ 的右边控制，只要 $F(tU+V)<1$。特征函数在这个范围无零，也可用[无零管][tube]得到。

令 $H(t)=J(tU-V)$。若 $U\ne0$，由[有号相位 (1)–(5)][phase]，$H$ 是 Pick 函数。$s<1$ 时 $k(-V)=0$，故由单向穿越和末端计数，整个 $[0,1]$ 上没有极点。于是 $H'''\ge0$，可由 Herglotz 表示逐项求导，正测度的核为 $6/(x-t)^4$。若 $U=0$ 则 $H$ 为常数，结论一样。取 $0<s<1/4$，以节点 $0,s,2s$ 作二次 Lagrange 插值，记在一处的外推为 $L_s H$。由余项公式
$$
                  H(1)\ge L_s H,\qquad L_s(t^3)=3s-2s^2 .
$$
三个外推系数的绝对值和不超过 $C s^{-2}$。当 $F(V)\le s$，同一 $s$ 取充分小时，三个节点均有 $F(tU+V)\le (2B+1)s\le1/2$。故余项经外推后的绝对值至多
$$
                   C_B(s^3P(U)+P(V)).
$$
精确外推一次项和三次项得到
$$
 H(1)\ge |U|-|V|+(3s-2s^2)P(U)-3P(U,U,V)
          +3P(U,V,V)-P(V)-C_B(s^3P(U)+P(V)).
$$
先把 $s$ 取小，再以 (2) 的 $a$ 充分小吸收混合负项，得 (1)。

## 两场同时保留计数和磁荷序

令 $X,Y$ 为任意两条实际切线的正常数倍，设
$$
        L=\sup_{r>0} g_X(r)/g_Y(r)<\infty,\qquad
        N=\sup_{r>0} g_Y(r)/g_X(r)<\infty .
$$
存在仅依赖模型的 $A>1$，使得只要 $q\ge A L,\ p\ge A N$，则对所有非负光滑紧支体窗 $u,v$，写 $z=u-pv,\ w=qu-v$，在两个终点均非根时有
$$
 \boxed{\quad k_X(z)\le k_Y(w).\quad}                           \tag{3}
$$
若整数相等，二者均为零，且有只依赖模型的 $c_0>0$ 使
$$
 \boxed{\begin{aligned}
     J_Y(w)-qJ_X(z)
       &\ge (pq-1)|v|+c_0\{P_Y(qu)+qP_X(pv)\},\\
     pJ_Y(w)-J_X(z)
       &\ge (pq-1)|u|+c_0\{pP_Y(qu)+P_X(pv)\}.
 \end{aligned}}                                                  \tag{4}
$$
特别地，相位序
$$
        \theta_{X,d}(u-pv)\le\theta_{Y,e}(q u-v)
           \qquad (d,e>0,\ 1/q\le e/d\le p)                     \tag{5}
$$
对任意 $u,v$ 成立。在两个终点均非根且输入非平凡时严格。以 (5) 的端点系数及 $d\downarrow0$ 取极限，可反向恢复 (3) 与 (4) 左侧非负。此反向不声称定量余量。

证明 (3) 用[计数稿 (1)][count]及[有号计数 (6)][cone]。后者的常数记为 $b>0$。略去辅助项碰根的情形，有
$$
     k_X(z)\le k_X(u)-k_X(bp v)\le k_Y(bq u)-k_Y(v)\le k_Y(w).
$$
中间两对逐项比较在 $A$ 充分大时成立，并可强化为 $k_Y(bq u)\ge k_X(4u)$ 与 $k_X(bp v)\ge k_Y(4v)$。若整数相同，则 $k_X(4u)=k_X(u)$，故 $k_X(u)=0$，因为从任何首根之后前进超过 $2/F_X(u)$ 必再过一根，见[最大间隔 (10)][gap]。同理 $k_Y(v)=0$。由此
$$
     F_X(pv)\le1/b,\quad F_Y(qu)\le1/b,\qquad
     F_X(u)+F_Y(v)\le C/(bA).
$$
若有辅助项碰根，将两窗同乘趋于一的正常数，所得闭估计仍成立。取 $B=1/b$ 并增大 $A$ 使后两枚首根符合 (1)。用 $Y$ 上的 (1) 及 $X$ 上交换正负窗的 (1)，得
$$
 \begin{aligned}
    J_Y(w)&\ge q|u|-|v|+cP_Y(qu)-C P_Y(v),\\
    J_X(z)&\le |u|-p|v|-cP_X(pv)+C P_X(u).
 \end{aligned}
$$
由三标直径核的比较，$P_X(u)\le C_1 L^2 P_Y(u)$，$P_Y(v)\le C_1 N^2 P_X(v)$。于是 $q C P_X(u)\le c P_Y(qu)/2$ 及 $p C P_Y(v)\le c P_X(pv)/2$，只需 $A$ 再增大一个固定因子。代入并用 $pq\ge1$ 即得 (4)。由整数和反正切的分解得 (5)，根处用连续性。若两边在同一有号排名同时为根，按[有号计数稿 (5)][cone]的两种相位导数即矛盾，因为 $pq>1$。

## 作为比较参数

称一对正数 $(p,q)$ 对 $X,Y$ 成立，若 $pq\ge1$ 且 (5) 对所有测试和允许的 $d,e$ 都成立。即使在最优参数下，该条件也含有相同计数时磁荷对 $(a,b)=(J_X(z),J_Y(w))$ 满足 $b\ge q a,\ a\le p b$。上文说明这对任何两条可比切线都可以实现。它强于仅有 (3)。在最优参数处不预设 (4) 的严格版本。

* 若 $(p,q)$ 对 $X,Y$ 成立，则 $(q,p)$ 对 $Y,X$ 成立，用整体翻号。
* 若再有 $(r,s)$ 对 $Y,Z$ 成立，则 $(pr,qs)$ 对 $X,Z$ 成立。对输入 $u-prv,\ qs u-v$ 取中间窗 $q u-rv$，并将 $[1/(qs),pr]$ 内任一数分解为 $[1/q,p]$ 与 $[1/s,r]$ 中两数之积，连续相位序可直接传递。
* 给定任意一族 $(X_i,Y_i)$，只要 $\sup_i L_i$ 与 $\sup_i N_i$ 有限，对整族同时成立的参数集非空、闭，且 $q\ge\sup_i m(X_i,Y_i)$、$p\ge\sup_i m(Y_i,X_i)$。因此有一对使乘积最小。闭性直接在 (5) 中对 $d>0$ 固定，$e/d$ 随参数在相应闭区间中逼近。这里无须假设单调增大某一参数仍可保持 (5)。
* 对固定的 $h$，取所有实际切线 $X$ 与 $Y=X(e^h\,\cdot)$，不另外重取单位。以上条件由[滑动幂][power]统一满足。正向和反向均适用。它把[共同短距相位序 (4)][cone]推广到**包括游走在内的全部切线**，代价是重新选择参数。若在 $h=\log 2,\log 3$ 都能证明全族最小乘积为一，则两倍率下每枚切线只差正单位，由伸缩连续性和非公度性得全体尺度律，接 [07 消漂候选][drift] 得 Comparator C。该乘积等号待证。

[cone]: ../rank/cone.md
[count]: ../rank/count.md
[cubic]: ../rank/cubic.md
[pick]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[tube]: ../angle/tube.md
[phase]: ../../20261211-scale-rigidity/zero/phase.md
[gap]: ../../20261211-ising-c4-09/coefficient/phase.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[drift]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
