# 一枚切线上的固定磁窗余项判据

采用[单条切线选择](selection.md)、[热首项](../thermal/rank.md)、[开壳条件独立](../box/markov.md)及[一般切线上的分离应力](../../20261211-conformal-locality/stress/kernel.md)的工作输入。这一判据不先要求任何尺度律，连[环带判据](annulus.md)里的算子范数也可去掉。

用单位轴距二点归一，取任何一条实际切线 $X$。记 $g_X(r)^2=E[X(0)X(re_1)]$ 为分离二点值，写
$$
                         X_{[r]}(x)=X(rx)/g_X(r).
$$
它仍是实际切线。以下 $B_a$ 是开欧氏球。固定两枚非零非负光滑窗 $\phi,\psi$，支撑分别在 $B_{1/8}$ 与 $2<|x|<3$，在立方群下平均，取
$$
             A_r=X_{[r]}(\phi)^2,\qquad B=X(\psi)^2 .
$$
$P$ 表 $B_2$ 内的任意固定磁窗多项式，$G$ 表 $|x|>1$ 内的任意固定磁窗多项式。两者都作全体自旋翻号偶化及立方群平均。记 $P_r=P(X_{[r]})$，$G=G(X)$。对 $r=2^{-n}$ 充分小，定义
$$
  D_{P,G}(r)=\operatorname{Cov}(P_r,G)
       -\frac{\operatorname{Cov}(P_r,B)\operatorname{Cov}(A_r,G)}
                   {\operatorname{Cov}(A_r,B)} .                   \tag{1}
$$

**判据。** 以下两项等价，且任一项推出 Comparator C。

* 有一条实际切线 $X$，对全部上述固定 $P,G$ 都有
  $$
                          D_{P,G}(2^{-n})=o(2^{-3n}).               \tag{2}
  $$
* 有一条尺度协变切线，在[径向空间](spectrum.md)中除真空外，翻号偶、立方不变且能量不超过三的子空间至多一维。

双方使用同一条切线即可。$P,G$ 只取一枚非负光滑磁窗的任意正偶次幂再作群平均也够，因为极化及线性分解给全部多项式。窗可限制在各自开集上固定的可数稠密族及其有理和，证明中先在固定尺度使用矩连续性。条件 (2) 对每个测试分别要求，无需余项的一致性或收敛速度。本页没有证明它在最近邻格的某条切线上成立。

## 热尺度

记 $p_X(r)=\operatorname{Cov}(A_r,B)$。下面几条上盖中的 $F$ 可读 $B_{2r}$ 的任意翻号偶场记录，$H$ 可读 $|x|>1$ 的任意记录，
$$
 \begin{split}
 &p_X(r)>0,\qquad p_X(2r)\asymp p_X(r),\\
 &|\operatorname{Cov}(F,H)|\le C p_X(r)\, E|F| E|H|,\\
 &\operatorname{Cov}(A_r,B_L)\ge c L^{-\beta}p_X(r),\qquad
       B_L=X_{[L]}(\psi)^2,\quad L\ge1,\quad \beta<3 .
 \end{split}                                                        \tag{3}
$$
常数与切线、$r,L$ 一致，$r$ 充分小。确实，沿取得 $X$ 的原格列 $s$，基准配对的格上量与 $P(\lfloor rs\rfloor,\lfloor Ls\rfloor)$ 同阶，这里的 $P(\cdot,\cdot)$ 是[双臂概率的相对尺度](../thermal/product.md)。上盖用[偶图样](../thermal/even.md)，下盖用 GKS 在每枚平方中各保留一对分开小窗，再用[分离比较 (1)](../thermal/separation.md)。余下由准乘性和[热下幂界](../thermal/wedge.md)立即得到。任意读数的界由有界柱函数、截断及逼近得到。

写
$$
       c_r=\operatorname{Cov}(A_r,G)/p_X(r),\qquad
       Y_r=G-EG-c_r(B-EB).
$$
由 (3)，$c_r$ 一致有界。$D_{P,G}(r)=E[P_rY_r]$，$E[A_rY_r]=0$，这是在当前半径精确消去一份响应。以下不需要把 $c_r$ 换成它的极限。

## 若迹非零

假设 $X$ 不尺度协变，按[迹判据](../../20261211-conformal-locality/stress/trace.md)有非零的点插入 $\Theta(0)$。由[点条件代表](../../20261211-conformal-locality/local/point.md)，在与 $B_u^c$ 的检验中可用半径 $u$ 外任意薄壳上的函数代替，绝对值至多 $C u^{-3}$。这是中心化、翻号偶、立方不变的代表。取 $u=r/2$ 即可用 $B_r$ 中的读数。

先选一个**固定**外多项式 $G$，使
$$
                  |\langle\Theta(0)Y_r\rangle|\ge c_X>0             \tag{4}
$$
对所有小 $r$ 成立。若 $\langle\Theta(0)B\rangle=0$，由迹判据及分离核解析性有固定外磁窗乘积与迹配对非零，按群平均即得。否则取 $G=B_L$，$L$ 为一枚固定大数。此时 $|\langle\Theta(0)G\rangle|\le C L^{-3}$，而 $c_r\ge c L^{-\beta}$ 由 (3)。因为 $\beta<3$，选大 $L$ 即得 (4)。可数测试的版本可再用 (3) 和点条件代表在 $L^1$ 逼近，保留 (4) 的一半。

令
$$
       a_r=\|E[Y_r\mid\mathcal F_X(B_r)]\|_2 .
$$
在 (4) 中用上面的薄壳代表，得到 $a_r\ge c'_X r^3$。于是有无穷多个二幂 $r\downarrow0$ 满足 $a_{2r}\le 16 a_r$，否则最终的迭代与下界冲突。沿这些半径，
$$
         \|E[Y_r\mid\mathcal F_X(B_{2r})]\|_2\le C a_r .             \tag{5}
$$
确实，
$$
    |c_r-c_{2r}|
       \le \|A_r-E A_r\|_2\,a_{2r}/p_X(r),
       \qquad
    \|E[B-EB\mid\mathcal F_X(B_{2r})]\|_2\le C p_X(r)
$$
分别由 $E[A_r Y_{2r}]=(c_r-c_{2r})p_X(r)$ 和 (3) 得到。两式相乘即可。这一步允许 $c_r$ 随半径改变，不需证明其变化比 $r^3$ 小。

## 以固定内窗读出

在 $X_{[r]}$ 的单位下定义
$$
       F_r=E[Y_r\mid\mathcal F_X(B_r)]/a_r,\qquad
       H_r=E[Y_r\mid\mathcal F_X(B_{2r})]/a_r .
$$
$F_r$ 只读单位球，$\|F_r\|_2=1$。由 (5)，$\|H_r\|_2\le C$，且 $E[F_rH_r]=1$。$H_r$ 可只读 $7/4<|x|<2$ 的开壳，因给出这枚开壳后更内部和 $Y_r$ 条件独立。单个边界球面在测试窗逼近时可略，由二点半范数即可。

若 (2) 成立，则对每个固定的内多项式 $P$，
$$
           E[P_r H_r]=D_{P,G}(r)/a_r\longrightarrow0.               \tag{6}
$$
因 $H_r$ 的两种对称性，这也适用于未作平均的多项式。可数测试的版本先用统一二点包络及 Wick 上盖将 (6) 传到所有固定多项式。下面用[有限报告压缩 (4)](../box/markov.md)排除 (6) 与 $E[F_r H_r]=1$ 共存的可能。

具体地，在 $5/4<|x|<3/2$ 选择有限枚固定光滑窗，读其磁场值乘固定常数再加独立标准高斯向量，记录为 $Z_r$。给定 $Z_r$ 后两端记录的平均条件总变差距乘积可以取得任意小，选择对所有切线一致。这里用[球壳版](../../20261211-conformal-locality/radial/space.md)的几何修改，有限报告逼近只依赖原格统一界，传到每条切线时先对端点柱函数有限分类，再在相同的固定观测维数和强度下穷尽端点。

对每一固定选择，(6) 蕴涵 $E|E[H_r\mid Z_r]|\to0$。事实上去噪前令有限维向量为 $V_r$，有号测度 $E[H_r{\bf1}_{V_r\in\cdot}]$ 有统一的绝对指数矩，由二次范数与磁窗次高斯界可得。其所有矩趋零，于是弱趋零。卷积标准高斯后密度逐点趋零，绝对值的积分尾一致可控，故总变差趋零，正是所求。这里没有要求 $H_r$ 本身作固定柱函数。

最后将 $F_r$ 在 $M$ 截断，配对误差 $O(1/M)$，用分离端点的相对密度上盖。再将 $H_r$ 在 $K$ 截断，误差 $O(M/K)$。若有限报告的总变差误差为 $\epsilon$，条件化这两个截断函数后，费用为 $O(MK\epsilon)$。把第二个条件均值中的截断去掉再付 $O(M/K)$，余项至多 $M E|E[H_r\mid Z_r]|$。依次选大 $M$、大 $K$、小 $\epsilon$，最后送所选二幂 $r$ 到零，便与 $E[F_rH_r]=1$ 矛盾。这证明 (2) 必使 $X$ 尺度协变。

## 已有尺度律时的精确阈值

这时用[径向传递](../../20261211-conformal-locality/radial/space.md)。记 $\lambda_1\le\lambda_2\le\cdots$ 为 $\mathcal H_c$ 中按重数计的能量。由[径向稿 (5)](spectrum.md)，$\lambda_1<3$，且第一特征空间为一维。后一事实也可直接由[格上热秩一](../thermal/rank.md)得到。相隔倍率 $a$ 的格球面上第二奇异值至多 $C P(s,as) a^{-\eta}$，对每个固定 $a$ 送格距到零，由[环带稿的奇异值传递](annulus.md)及[径向稿 (5)](spectrum.md)，得到 $a^{-\lambda_2}\le C a^{-\lambda_1-\eta}$。故有严格间隙。

对任意两枚固定内外测试，协方差等于 $r^D$ 在两枚固定球面向量间的配对。内测试支撑半径可到二，故可先把它投到半径二的球面，再用 $(2r)^D$，基准 $A_r$ 同样处理。外测试投到半径一。基准两向量在第一特征空间上的系数均非零。确实，(3) 的格上比较给 $p_X(r)\ge c r^{\lambda_1}$，因为格上第一奇异值至多 $C P(\lfloor rs\rfloor,s)$，而它趋于 $r^{\lambda_1}$。因此 (1) 必然消去 $\lambda_1$ 项，余项 $O_{P,G}(r^{\lambda_2})$，若无第二方向则恒为零。

反过来，若 $\lambda_2\le3$，以 $a,b$ 表 $A_r,B$ 的两枚固定球面向量，$f,g$ 表 $P_r,G$ 的球面向量。用 $e$ 表单位第一特征向量，$\Pi_2$ 表能量 $\lambda_2$ 的投影。直接展开 (1)，
$$
   \lim_{r\downarrow0}(2r)^{-\lambda_2}D_{P,G}(r)
      =\left\langle
          \Pi_2\left(f-\frac{\langle e,f\rangle}{\langle e,a\rangle}a\right),
          \Pi_2\left(g-\frac{\langle e,g\rangle}{\langle e,b\rangle}b\right)
                                                        \right\rangle .
$$
内外多项式的球面投影各自稠密，分别逼近同一枚单位第二能级向量，得到某一对固定测试使上式非零。这违反 (2)。由此判据两方向均证，最后用[一侧收缩与选择](selection.md)得到 C。
