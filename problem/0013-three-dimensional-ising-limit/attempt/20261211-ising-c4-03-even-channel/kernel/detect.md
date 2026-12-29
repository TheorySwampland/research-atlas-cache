# 一项后验方差检出所有三次响应

采用[同移差分 (1)–(8)](block.md)与[跳核稿](jump.md)的候选输入。沿[周期逼近][cycle]，$H$ 是平移、正交、翻号不变且中心化、相容于各球外资料的三次外响应。记
$$
         A(H)=\sup_{s>0}\ s^{-3}\|h_{B_s}\|_\infty ,
$$
其中 $h_{B_s}$ 是 $H$ 在球内资料上相对真律的密度。这里不要求 $X$ 或 $H$ 自身满足伸缩律。本页把[两窗稿](higher.md)的读数简化成一项后验方差，允许任意阶响应，另给统一正下界。

## 估计

读强度一的全空间真报告 $Y=W+X$。令
$$
 F=(\tau_{rv}-I)^m U,\qquad G=(\tau_{rw}-I)^m V ,
$$
其中 $U,V$ 翻号奇，只读 $B_r$，十六阶范数至多一，$|v|,|w|\le1$，$m$ 如[同移差分 (1)](block.md)。令 $D_L=(-L,L)^3$，定义
$$
        C_H(F,G)=\lim_{L\to\infty}
             H\!\left(\operatorname{Cov}(F,G\mid Y|_{D_L})\right).
$$
有只依赖模型和 $m$ 的 $\delta>0$，对所有充分小 $r$ 一致满足
$$
 \boxed{\qquad
      |C_H(F,G)-H(FG)|\le C A(H)r^{3+\delta}.
 \qquad}                                                           \tag{1}
$$
特别可取 $F=G$。这个结论只对差分后的两个读数成立。无差分时两条后验均值的乘积可与三次项同阶。

## 固定一枚磁窗

取任意固定非负光滑概率窗 $\rho$ 支在单位球内，记 $e_1,e_2$ 为前两个坐标单位向量。可取常数 $0<\eta<1/100$，固定此后不再随 $X,H,r$ 改变。令 $s=r/8$，取
$$
 \begin{split}
   S_s&=X(\rho_{3s e_1,\eta s})/
                    \sqrt{E[X(\rho_{3s e_1,\eta s})^2]},\\
   F_{s,B}&=(\tau_{s e_2}-I)^m (S_s {\bf1}_B),
 \end{split}
$$
其中 $\rho_{z,u}(x)=u^{-3}\rho((x-z)/u)$，$B$ 是任意翻号偶的 $B_s(0)$ 内事件。$S_s$ 与 $B$ 的区域相隔至少 $s$。对 $A(H)\le1$ 的全部实际 $(X,H)$ 及这些事件取上确界，写
$$
          \Lambda(r)=\sup_{X,H,B}
                 r^{-3}|C_H(F_{s,B},F_{s,B})| .
$$
若没有非零响应，则 $\Lambda$ 恒为零。反过来，有模型常数 $c>0$，使
$$
 \boxed{\quad
     \text{若某一条实际切线有非零响应，则 }
                 \lim_{r\downarrow0}\Lambda(r)\ge c .
 \quad}                                                            \tag{2}
$$
因此在[周期逼近][cycle]的全部前提下，证明 $\liminf_{r\downarrow0}\Lambda(r)=0$ 就足以推出 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。实际只需严格小于下文给定的下界。此检验仍含未知外响应，**没有证明上确界趋零**。

## 两个条件均值的乘积

以 $P_L$ 表条件到报告，取 $b=r^\theta$ 及 $\varphi_F,\varphi_G$ 如[同移差分稿](block.md)，记 $L_F=Y(\varphi_F)$、$L_G=Y(\varphi_G)$。由 (2) 的首项上盖及局部协方差算子范数 $O(T(b))$，
$$
           \|L_F\|_2+\|L_G\|_2\le C\sqrt{T(b)} .
$$
固定较高阶范数也有同样上盖，磁部分用 Wick 并把窗取绝对值。对 $P_L(FG)$、$P_L F$、$P_L G$ 用[完整壳估计][input]。相邻倍宽盒的变化在普通四次范数内为任意负幂小，因可用相对密度误差乘局部绝对矩，再用 Hölder。这里 $FG$ 至少有八阶矩。由此带 $H$ 的相邻盒误差只多付 $C A(H)L^3$，各极限存在。若局部报告函数 $Z$ 是 $1,L_F,L_G$ 之一，$W'$ 为 $F,G,FG$ 之一，则
$$
             \lim_{L\to\infty}H(Z P_L W')=H(Z W').
$$
确实取 $D_L$ 外远壳上代表后，误差是外代表与内读数的后验条件协方差乘 $Z$，完整壳估计和支持半径三次损失仍使之趋零。这个论证与[两窗稿](higher.md)第一项的展开相同。

于是
$$
 \begin{split}
 \lim_{L\to\infty}H((P_L F)(P_L G))
    &= H(L_F G)+H(F L_G)-H(L_F L_G)\\
    &\quad+\lim_{L\to\infty}
               H((P_L F-L_F)(P_L G-L_G)).
 \end{split}
$$
首行三项支在半径 $b$ 内，故总量至多 $C A(H)b^3\sqrt{T(b)}$，这是 (1) 所需的小量。对第二行先在 $L=r^{-\zeta}$ 截断，小固定 $\zeta>0$。由[同移差分 (2)](block.md)，作用 $H$ 后至多 $C A(H) r^{-3\zeta}r^{3+2\epsilon}$，取 $3\zeta<2\epsilon$。截断误差由相邻倍宽盒比较为任意次 $r$ 幂。再用 $\lim H(P_L(FG))=H(FG)$，即得 (1)。

## 统一下界

令 $A=A(H)$。由外相容性、开壳分隔和固定倍分离的内外相对密度界，有只依赖模型的 $C_0$ 使
$$
              A\le C_0 \sup_{s>0}s^{-3}\|h_{B_s}\|_1.              \tag{3}
$$
事实上，若 $V$ 只读 $B_s$，先把它条件到 $B_{4s}$ 外。其条件均值可读自 $4s$ 至 $5s$ 的薄壳，且绝对值至多 $C E|V|$。用 $h_{B_{5s}}$ 与之配对即可。因此若某一条切线有非零响应，将它除以 $A$ 后，存在某一下标 $s_0$ 和翻号偶事件 $B_0$，使
$$
                 H({\bf1}_{B_0})\ge s_0^3/(4C_0).
$$
取密度为正的部分，使用正负质量相同。通过实际切线的双向换单位，将 $s_0$ 变成指定的 $s$，相应 $A$ 仍为一，$H({\bf1}_B)\ge s^3/(4C_0)$。这里选取的 $X,H,B$ 允许随 $s$ 改变。

令 $U=S_s{\bf1}_B$。对 $0\le i,j\le m$，用 $U_i=\tau_{i s e_2}U$。由[图样混合 (3)][base]，
$$
 \begin{split}
     |H(U_i^2)-H({\bf1}_B)|&\le C_m A s^3\eta^{2\alpha},\\
     |H(U_i U_j)|&\le C_m A s^3\eta^\alpha\quad(i\ne j).
 \end{split}                                                       \tag{4}
$$
第一行用 $S_s^2-1$ 是中心化偶读数且绝对一次矩至多二。第二行用平移后的 $S_s$ 是中心化奇读数。它距其它每份磁窗及全部事件区域均为至少固定倍 $s$。两行中 $H$ 都用远在所有区域以外的外代表，振幅 $O_m(A s^3)$，其余因子一次绝对矩有统一上界。由平移不变，所有平移事件的 $H$ 值相同。

按二项式展开，两行给
$$
    \left|H(F_{s,B}^2)-\binom{2m}m H({\bf1}_B)\right|
                     \le C'_m A s^3\eta^\alpha .
$$
选 $\eta$ 使 $C'_m\eta^\alpha\le\binom{2m}m/(8C_0)$。$U$ 的十六阶范数由 Wick 和归一有常数上盖，可在 (1) 中直接按齐次性放宽其单位上界。故 $\liminf\Lambda(r)\ge \binom{2m}m/(8^4 C_0)$。存在普通极限，是因为将 $C_H(F_{s,B},F_{s,B})$ 换为 $H(F_{s,B}^2)$ 后的上确界除以 $r^3$ 恰与 $r$ 无关，按相同换单位即可。结合 (1) 证明 (2)。

## 范围

式 (1) 的误差对任意两块奇读数统一，不必使用磁多项式的阶数上限。式 (2) 对于检出只使用一枚固定形状的磁窗和一个与它分开的偶事件。并没有把 $H$ 当作正测度。尤其后验方差作为报告函数非负，并不决定其 $H$ 配对的符号。若只考虑无偶事件的线性磁窗，不能从这里断言检出全部响应。

[base]: ../../20261211-conformal-locality/field/base.md
[cycle]: ../../20261211-scale-rigidity/mirror/cycle.md
[input]: ../../20261211-c4-06-exterior-response/information/input.md
