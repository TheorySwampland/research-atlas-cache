# 切口两侧都可改变的相对分离

本端 Lacia。沿用[原格外壁 (1)–(8)](wall.md)及[两点归一 (1)–(5)](normalized.md)。仍为上游条件下的候选推导。只改动最内和最外的源，中间带内可以有同一个非零背景。这里的幂小随两次改动的尺度比分离，允许给定各层的无量纲磁荷不随层号趋零。

## 结论

固定题定实际切线、共同有界源域和观测紧集 $D$，$h,h'$ 都满足[归一稿 (1)](normalized.md)的弱球和 $T_l$ 缓增条件，弱球门槛可预先减小固定倍。对 $0<r<R\le S$ 和 $o\in D$，以 $B_s=B_s(o)$。若 $h=h'$ 在 $B_R\setminus B_r$，则对 $x,x'\in B_r$，
$$
  \boxed{\qquad
     \left|\log\frac{b_h(x)}{b_{h\mathbf1_{B_R}}(x)}
           -\log\frac{b_{h'}(x')}{b_{h'\mathbf1_{B_R}}(x')}\right|
            \le C(r/R)^\xi
       \quad\text{当 }h=h'\text{ 在 }B_r^c .
                 \qquad}                                          \tag{1}
$$
只在中间带相同时有下列四表版本。给出非负背景 $W$，$U,U'$ 支在 $B_r$，$V,V'$ 支在 $B_R^c$。记 $H_{ab}=W+a+b$，各表都满足上述前提。则
$$
 \boxed{\qquad
    \left|\log\frac{b_{H_{UV}}(x)b_{H_{U'V'}}(x')}
                      {b_{H_{UV'}}(x)b_{H_{U'V}}(x')}\right|
                                  \le C(r/R)^\xi .\qquad}          \tag{2}
$$
事实上先对 $V$ 列的两表用 (1)，再对 $V'$ 列用 (1)，截断后的梯度相消。以上 $r\le R/16$，内标可含于共同场或新增场。$\xi>0$ 可比外壁稿略小。常数可依固定域、实场单位、$S$ 和总荷上盖，不依峰值和梯度的正下确界。

对任意固定正距分离的有界紧支体测试 $f$，$8S<\operatorname{dist}(D,\operatorname{supp} f)$。若 $h=h'$ 在 $B_r^c$，还有
$$
  \boxed{\quad
    |P_h(x)-P_{h'}(x')|\le C_f r^\xi,\qquad
    P_h=\Gamma_h(\cdot,f)/b_h\quad\text{或}\quad
                      P_h=-D_f\log b_h.
        \quad}                                                      \tag{3}
$$
式 (1) 和 (3) 针对同时改变标记位置及其最内层场。没有假设内层的两张表彼此有序。

## 跨越一层

先在原格只截至半径 $S$，符号 $r,R,S$ 暂作格半径。$h,h'$ 在 $B_r^c$ 相同，记 $A_s,T,L_{s,x},a_s$ 如[外壁稿](wall.md)，带撇号的量用 $h'$ 及 $x'$；$T$ 将半径 $s$ 壁上的函数传到半径 $t=Bs$。$B$ 固定为该稿的充分大倍率。记
$$
    d_s=\frac{\operatorname{osc}(L_{s,x}-L'_{s,x'})}{g_s},
        \qquad c_s=\frac{a_t(x)}{a_s(x)},\qquad
                 c'_s=\frac{a'_t(x')}{a'_s(x')}.
$$
以下取 $C_0r\le s<t\le S$，$C_0$ 为充分大常数。若两表相同而标记不同，$d_s\le C(r/s)^\xi$ 由[外壁式 (1)](wall.md)。现在允许两表内场完全不同。

由[实背景赔率 (3)][odds]，对壁函数 $F,J$，
$$
 \begin{aligned}
   \|(T-T')F\|_\infty &\le C(g_s/g_r)\operatorname{osc} F,\\
   |(A_t-A'_t)(J)| &\le C(g_t/g_r)\operatorname{osc}J/g_t .
 \end{aligned}                                                     \tag{4}
$$
第一式可在给定最外壁后，以 $B_r$ 和 $\partial B_s$ 为两组。两种内场只改变 $B_r$ 的边际，给定 $B_r$ 图样后的外部条件核相同。条件化的共同壁值作为有号实场，删去固定站后接线二点仍可用全格上盖。第二式同样比较 $\partial B_t$ 在两份截断场下的边际。$A_t$ 是壁函数与同一份给定壁图样的零场远端系数的协方差，后者上确界 $C/g_t$。还可在 (4) 第一式用任意比值 $1<t/s\le B$，第二式亦然。

由[外壁稿 (5)–(7)](wall.md)，$1/2\le c_s,c'_s\le1$。写 $D_s=L_{s,x}-L'_{s,x'}$。有
$$
 \begin{aligned}
    c_s-c'_s &= A_t(TD_s)+E_s,\\
  c'_s D_t &=TD_s-A_t(TD_s)L_{t,x}
          +(T-T')L'_{s,x'}-E_s L_{t,x},\\
    E_s&=A_t((T-T')L'_{s,x'})+(A_t-A'_t)(T'L'_{s,x'}).
 \end{aligned}
$$
因为两份 $L$ 都有振荡上盖 $C_B g_s$，由 (4) 得 $|E_s|\le C_B g_s/g_r$。第一行中 $|A_t(TD_s)|\le C d_s$。第二行前两项用外壁稿的 (5)、(7) 及 (8) 的同一证明，仍然共用 $h$ 下的 $T,A_t$ 和 $L_{t,x}$，故得到
$$
   |\log c_s-\log c'_s|\le C_B(d_s+g_s/g_r),\qquad
         d_t\le\tfrac12 d_s+C_B g_s/g_r .                          \tag{5}
$$
后一式从[外壁稿](wall.md)的 $n_B$ 步以后使用。之前的有限步有 $C_B$ 上盖。对不满一层的末步，(4) 与条件期望不增加振荡给同样的首式，次式中 $1/2$ 换成 $C_B$ 即可。于是从 $C_0 r$ 的整数上取整起步，由 $g_s/g_r\le C(r/s)^\alpha$ 以及几何级数卷积，存在固定 $\xi>0$，有
$$
       d_s\le C(r/s)^\xi,\qquad
       \left|\log\frac{a_S(x)}{a_R(x)}-
             \log\frac{a'_S(x')}{a'_R(x')}\right|
                           \le C(r/R)^\xi .                       \tag{6}
$$
第二式从 $R$ 起沿 $B$ 进迭代至 $S$，先用第一式给 $d_R$ 上盖，并逐步相加 (5) 的第一式。$16r\le R<C_0 r$ 时可先多过固定个完整或部分层，只花固定常数。各场只需在 $B_S$ 的限制满足[原格外壁](wall.md)的小量前提。

## 传至全表

将 $r,R,S$ 换回物理半径，先在格上应用 (6)。相应的物理 $S$ 固定，改动阳性区域的格胞取外接盒，因格胞积分可使改动只在半径 $\lceil nr\rceil+O(1)$ 内。各截断、换单位及最后的取整极限按[归一稿 (5)](normalized.md)的证明。

给出半径 $S$ 壁及其外侧全部记录，条件内标预测仍是 $F_{S,x}$。对全表的 $b_h(x)/a_S(x)$ 用[归一式 (5)](normalized.md)第一行。两份预测分别除以各自截断梯度，由 (6) 首式其差的振荡至多 $C g_{nS}(r/S)^\xi$。另一方面，包括半径 $S$ 壁在内的全部外部记录在两种场下的边际密度比偏一至多 $C g_{nS}/g_{nr}$，证明与 (4) 相同。只需记录至包含源域和测试域的一个固定物理大盒，再用该盒壁上的零场远端系数，故无需使用无限个站的密度。由此
$$
     \left|\frac{b_h(x)}{a_S(x)}-
            \frac{b_{h'}(x')}{a'_S(x')}\right|
                         \le C(r/S)^\xi .                          \tag{7}
$$
详细说，分子除后为外部记录上归一预测与该大盒远端系数的协方差。前者振荡 $C g_{nS}$，后者上确界 $C u_n$，$u_n$ 为格胞单位，$u_n g_{nS}$ 一致有界。先固定边际比较预测，再固定预测比较边际，得到 (7)。同一理由可对[归一式 (5)](normalized.md)的后二行，固定远处标记的盒及其局部梯度，两表在该盒完全一致。该标记的壁预测减去当前均值后，在两边际下至多相差其振荡乘 $C g_{nS}/g_{nr}$。于是另得到
$$
       \left|\frac{P_h(x)b_h(x)}{a_S(x)}-
              \frac{P_{h'}(x')b_{h'}(x')}{a'_S(x')}\right|
                              \le C_f (r/S)^\xi .
$$
所用远处标记的局部梯度至多一，按 $|f|$ 积分足够。由[弱内区下盖 (2)][lower]，(7) 里的两个比值都有常数下盖。相除便得 (3)，(7) 改写成对数差并加上 (6) 第二式即得 (1)。在 (7) 以前不使用 $T_l$ 缓增，最后这一步需要它。

## 真边际

令 $W+U+V$ 满足上述前提，$W,U,V\ge0$，$U$ 支在 $B_r$，$V$ 在 $B_R^c$，$o\in D$。定义 $\Delta_U F(W)=F(W+U)-F(W)$。则
$$
 \boxed{\quad
 \begin{aligned}
    \Delta_U Q(W+V)
      &=\frac{b_{W+V}(o)}{b_W(o)}\Delta_U Q(W)
                                     (1+O((r/R)^\xi)),\\
    \Delta_U Q(W)
      &=\frac{b_W(o)}{b_{W\mathbf1_{B_R}}(o)}
            \Delta_U Q(W\mathbf1_{B_R})(1+O((r/R)^\xi)),\\
    \Delta_U b(W)[f]
      &=\Delta_U Q(W)\big(D_f\log b_W(o)+O_f(r^\xi)\big),\\
    \Delta_U m(W)[f]
      &=\Delta_U Q(W)\big(\Gamma_W(o,f)/b_W(o)+O_f(r^\xi)\big).
 \end{aligned}
 \quad}                                                            \tag{8}
$$
在 (2) 取一边为 $W+tU+V,W+tU$，另一边为 $W+V,W$；$0\le t\le1$，标记分别为新增位置和 $o$。把梯度按 $U$ 积分得首式。也可直接积分 (1) 得第二式。沿 $W+tU$ 用 (3) 得后两式。四个误差都按**给定背景的真边际磁荷**计算，即使该增量极小。同一理由还可固定小胞的已有内表，改用任意两份有序内场。第二式并没有把截断表内的其余背景擦去；若连相邻带也直接清空而要求同样精度，[跨胞反测][audit]中的抑制会被漏掉。

[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[lower]: ../../20261211-ising-c4-09/entropy/marked.md
[audit]: ../../20261211-ising-c4-09/entropy/audit.md
