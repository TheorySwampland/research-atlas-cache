# 反向展开与角势支撑的二次式

2026-12-12 UTC，端 `atlas-81`。沿用 [角势多项式](polynomial.md) 的有限秩记号。设 $A=(A_1,A_2,A_3)$，$D=\sum A_i$，$H=\sum_{i<j} A_i A_j$。将零多项式的次数视为 $-\infty$。有
\[
 \begin{split}
 \deg_p [x^A]\mathcal P_N
 &\le \frac{H}{N-1}+
          \min\left\{\frac{(N-2)D}{2N},
                  \ \frac{N-2}2+\frac{D}{2N}\right\}
                                  &&(N\ge4),\\
 \deg_p [x^A]\mathcal P_N
 &\le \frac{H}{N-1}+\frac{(N-2)D}{2N} &&(N=2,3).                 \tag{1}
 \end{split}
\]
相比直接按每个频率估计的 $D(D-1)/N$，这里的主项不超过 $D^2/(3(N-1))$，且在电荷向一个坐标偏移时进一步变小。若一项 $A_i$ 为零，可以去掉整个误差项，余下两项中至少一项被 $N-1$ 整除时可取等，见下文。因此当电荷为 $O(N^2)$ 时，角势多项式的长度确实可能达到 $N^3$ 量级，未能一律局限在原题的 $O(N^2)$ 窗口。

## 在无穷远拆分

置 $r=p^{-1},\ X=x_1x_2x_3$。从 [角势多项式 (5)](polynomial.md) 把不含规范变量的标量因子 $\operatorname{PE}[-h_N/(1-p)]$ 分开。它在 $r=0$ 只产生非负的 $r$ 次数。非标量部分的字母在 $r=0$ 展开为
\[
 \frac{h_1}{1-p}=
     \frac{r}{(1-r)(1-Xr)}
                \left(\sum_{i<j}x_ix_j-\sum_i x_i\right)
                      -\frac{Xr}{1-Xr}.                         \tag{2}
\]
对每个有序规范比 $Z_i/Z_j$ 作 Euler 乘积，次数为一的电荷字母 $-r^n x_c$ 在每个 $n\ge1$、每个颜色 $c$ 至多选择一次。此外每个其它字母至少消耗一个 $r$ 及两种不同的电荷。只对给定的有限电荷次数使用这一展开。仿射配对对每个规范单项式给有限个 $p$ 幂，故可交换有限次数提取与 $r=0$ 处的 Laurent 展开。

舍去 $i=j$ 的环及额外标量项来做上界，它们不给规范幂，只减少可用次数。每个已选的单色字母给一条有向边 $i\to j$，颜色为 $c$，边总数 $S_c$。每个其余字母给一条双色边，可从所含颜色任选两个，不含的颜色记为 $c$，这样的边数为 $B_c$，总计 $B=\sum B_c$。实际使用的次数满足
\[
           A_c\ge S_c+B-B_c,\qquad D\ge \sum S_c+2B .             \tag{3}
\]
给各单色边组取反对称净流 $f_c$，即 $f_{c,ij}$ 为 $i\to j$ 与 $j\to i$ 的条数差。双色边的净流记为 $g_c$。把反对称流看成只取 $i<j$ 的欧氏向量，令
\[
 (\partial f)_i=\sum_j f_{ij},\quad
 (Tf)_{ijk}=f_{ij}+f_{jk}-f_{ik}\quad(i<j<k),\quad
 l_c=\partial f_c,\quad k_c=\partial g_c .
\]
规范指数向量为 $\ell=\sum(l_c+k_c)$。对每个单色边组，付出的 $r$ 次数至少为 $(\|f_c\|^2+S_c)/2$，这是因为每一方向选出 $m$ 个不同的正整数至少需 $m(m+1)/2$，两个方向的平方和不小于净流的平方。双色边共付出至少 $B$。仿射分母公式中按排列 $a$ 增序重标，故 $a_i=i-1$。暂不要求第二个排列存在，只做上界。若角势正向次数为 $j$，则
\[
 Nj\le \frac12\|\ell\|^2-\frac N2\sum_c\|f_c\|^2
       -a\cdot\ell-\frac N2\sum S_c-NB .                       \tag{4}
\]

## 二次项

记 $F_c=Tf_c$、$G_c=Tg_c$。直接展开给
\[
 \langle Tf,Tg\rangle=N\langle f,g\rangle
                                  -\langle\partial f,\partial g\rangle .
\]
若两边组的总数为 $u,v$，则不同底边之间的散度内积至多一，同一底边上还可增加净流内积。精确地，
\[
 \langle\partial f,\partial g\rangle\le uv+\langle f,g\rangle,
 \quad
 \langle\partial f,\partial g\rangle
       \le \frac{Nuv+\langle Tf,Tg\rangle}{N-1}.                \tag{5}
\]
把第一式拆成单边对时，同底边反向给 $-2\le0$，同向给 $2=2$。另有 $\|\partial f\|\le\sqrt2\,u$、$\|Tf\|\le\sqrt{N-2}\,u$。

先设 $N\ge3$。从 (4) 的二次项减去 $NH/(N-1)$，把 (3) 的下界代入 $H$，用以下分配。

* 单色自项剩 $-\sum\|F_c\|^2/2$。不同单色按 (5) 后只剩 $\sum_{c<d}\langle F_c,F_d\rangle/(N-1)$。
* 单色 $c$ 与双色 $d\ne c$ 在电权上共用一种颜色，按 (5) 后只剩 $\langle F_c,G_d\rangle/(N-1)$。单色 $c$ 与双色 $c$ 的电权互异，对应两份电权乘积。由散度内积至多 $2S_cB_c$，剩余至多 $-2S_cB_c/(N-1)$，又至多 $-2\langle F_c,G_c\rangle/((N-1)(N-2))$。
* 双色的散度总和平方的一半至多 $B^2$。双色的电权交叉和至少为 $B^2$，扣减后剩余至多 $-B^2/(N-1)$。

在颜色空间令 $J$ 为三阶全一矩阵，
\[
        M=\frac{N I-J}{N-1},\qquad
        V_c=\frac{\sum_{d\ne c}G_d}{N-2}.
\]
按三角形逐个作用 $M$。上述各项正好给上界
\[
 -\tfrac12\langle F-V,M(F-V)\rangle
                   +\tfrac12\langle V,MV\rangle-\frac{B^2}{N-1}.
\]
后两项之和非正。事实上
\[
 \tfrac12\langle V,MV\rangle=
 \frac{1}{(N-1)(N-2)}\left(
    \sum_c\|G_c\|^2+\frac{N-4}{N-2}
                       \sum_{c<d}\langle G_c,G_d\rangle\right)
                  \le\frac{B^2}{N-1}.
\]
这也包括 $N=3$。$M$ 半正定，所以二次项至多 $NH/(N-1)$。$N=2$ 时无三角形，单色自项为零，单色之间的每对内积至多二，单色与双色之间亦至多二，双色内部取同样的平方界即可。线性项用 $-\ell\cdot a\le(N-1)(\sum S_c+B)$，得 (1) 的第一种误差。

## 整数三角形的余量

$N\ge4$ 时令 $\eta=(N-3)/(N-1)$，所以 $M\ge\eta I$。单色线性项满足
\[
     -a\cdot l_c-NS_c/2
        \le -\tfrac12\sum_{i<j<k} F_{c,ijk}.                   \tag{6}
\]
逐边检查，当 $i<j$ 时右侧 $f_{c,ij}$ 的系数是 $j-i-N/2$，反向实际付出的 $N/2$ 仍须取正值。双色线性项至多 $-B$。又有 $\sum_{c,i<j<k}|V_{c,ijk}|\le 2B$，因为每条双色边出现于 $N-2$ 个三角形。故 (6) 可把 $F$ 换成 $F-V$，费用由 $B$ 抵消。

合并上一节，只需对每个 $x=F_{c,ijk}-V_{c,ijk}$ 估计 $-\eta x^2/2-x/2$。在整数上其最大值是 $1/(N-1)$，因 $1/3\le\eta<1$，可取 $x=-1$。在平移了 $-v$ 的整数上，最大值至多增加 $\eta |v|/2$。这是由平方配方后到最近整数距离至多 $1/2$ 且该距离函数是 $1$-Lipschitz 得到的。$F$ 为整数，故
\[
 Nj-\frac{NH}{N-1}
      \le\frac{3}{N-1}\binom N3+\eta B .
\]
用 (3) 即得 (1) 的第二种误差。

## 两电荷边界的精确顶项

令 $x_1=t,x_2=u,x_3=0$。取 $A,B>0$ 为两个电荷次数，临时不再用上文的双色边记号。由 [两半径 (3)](pieri.md) 的零插入公式，平凡表示扣除与纯角势因子按 [角势多项式 (1)](polynomial.md) 还原后，
\[
 \begin{split}
 \mathcal P_N(t,u,0,p)
 &=\frac{\operatorname{PE}[-u^N(1-t^N)/(1-p)]}{(t;t)_{N-1}}
             \sum_{\ell(\lambda)\le N} u^{|\lambda|}D_{N,\lambda},\\
 D_{N,\lambda}
 &=\prod_{i=1}^N
       \frac{(t^{N-i+1};p)_{\lambda_i}}{(pt^{N-i};p)_{\lambda_i}},
 \qquad
 (z;p)_n=\prod_{k=0}^{n-1}(1-zp^k).
 \end{split}                                                    \tag{7}
\]
确实 $H_N$ 先除以 $(p;p)_\infty$，再乘 $(t^N;p)_\infty$ 即得 $1/(t;t)_{N-1}$。

先取 $u^B$，各有理函数在 $t=0$ 展开。凡含正 $t$ 次数的分母 $(1-p^k t^{N-i})^{-1}$ 均有
\[
        \frac{k}{N-i}\le \frac{\lambda_i}{N-i}
                    \le\frac{B}{i(N-i)}\le\frac{B}{N-1}.
\]
分子的不等式严格，$i=N$ 的分母只降 $p$ 次数。显式的 $\operatorname{PE}$ 在无穷远只给非正的 $p$ 次数，故
\[
 \deg_p[t^A u^B]\mathcal P_N\le AB/(N-1).                        \tag{8}
\]
若能等于右侧，所有 $t$ 因子只来自最高斜率分母，且 $|\lambda|=B$。只可能有两型。

* $i=1$，$\lambda=(B)$，用 $(1-p^B t^{N-1})^{-1}$，要求 $N-1\mid A$。
* $i=N-1$，$\lambda=((B/(N-1))^{N-1})$，用 $(1-p^{B/(N-1)}t)^{-1}$，要求 $N-1\mid B$。

余下因子只能用常数项。两型各给一，若 $N=2$ 则两型相同只计一次。因此 $N\ge3$ 时顶项系数为
\[
             {\bf1}_{N-1\mid A}+{\bf1}_{N-1\mid B},
\]
其中指数不是整数时约定该系数为零。若 $A$ 或 $B$ 为零，(7) 或其对称式只给角次数零的分拆数。取 $A=B=N(N-1)$，顶项在 $p^{N^2(N-1)}$，足以说明单凭全行长度无法在半径一与固定小于一的半径之间无损移动。这些边界顶项本身仅有常数量级，既不给原题内部的熵下界，也不否证角着装。
