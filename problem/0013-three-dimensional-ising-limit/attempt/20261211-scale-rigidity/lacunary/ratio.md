# 有源转移两端权的比值及对角增量

取[有号平行线 (1)–(5)](parallel.md)中任一固定强度的对称转移 $S(s)=e^{-sA}$，允许统一加常数使 $A\ge0$。以 $K_s$ 表其对称二端测度。以下另用 [05 真面链式法则 (1)–(2)][chain]及其候选前提。全篇变量为实。$l,r\in\operatorname{Dom} A$，两者及其倒数均有正上下界。记
$$
         Z=\langle l,r\rangle,\qquad
         u=l/r,\qquad v=\tfrac12\log u .
$$
这里分子和分母本身不要求在无源物理型域。

## 考察的半内积

取 $F=g/r$，其中 $g\in\operatorname{Dom} A\cap L^4(\pi)$。允许 $G=h/r$ 取同类，也允许把 $F,G$ 中任一或两者换成 $v$。令 $\delta F=F(\eta)-F(\xi)$。则以下极限存在，给出半正定型，
$$
   \mathcal B(F,G)=
      \lim_{s\downarrow0}\frac1{4s Z}
           \iint\big(l(\xi)r(\eta)+r(\xi)l(\eta)\big)
                                     \delta F\,\delta G\,dK_s .
$$
具体有
$$
 \boxed{\begin{aligned}
  2Z\mathcal B(g/r,h/r)
       ={}&\langle A g,lG\rangle+\langle A h,lF\rangle\\
         &-\langle A r,lFG\rangle-\langle A l,rFG\rangle,\\
  2Z\mathcal B(v,G)
       ={}&\langle A l,rG\rangle-\langle A r,lG\rangle .
 \end{aligned}}                                                     \tag{1}
$$
第一行在 $F=g/r,G=h/r$ 时用。第三行包括 $G=v$。注意 $\mathcal B$ 的单位已除以 $Z$。

第一式直接用 $A_s=(I-S(s))/s$ 代 $A$ 展开，对称交换两端后恰是所示的增量式。$A_s$ 在各自指定向量上二次趋向 $A$，其余乘积均二次可积。要证第二式，需要对 $u$ 没有跳跃项。

## 比值的无跳性

对任意 $G\in L^2(\pi)$ 有
$$
     \frac1{2s}\iint r(\xi)r(\eta)\,\delta u\,\delta G\,dK_s
                =\langle A_s l,rG\rangle-\langle A_s r,lG\rangle .
                                                                    \tag{2}
$$
取 $G=u$，由 $r$ 的正下盖和[正核比较 (2)](parallel.md)，
$$
        \sup_{s\le1}\ \frac1s \langle u,(I-P_s)u\rangle<\infty ,
$$
故 $u$ 在无源的 $\operatorname{Dom}H^{1/2}$ 中，$P_s=e^{-sH}$。还有
$$
                      \frac1s\iint|\delta u|^4\,dK_s\longrightarrow0 .
                                                                    \tag{3}
$$
确实先改用无源二端测度。对有界正高度预测 $U$，$s^{-1}$ 乘四次增量积分等于
$$
     \frac1s\big(2 E U^4-8\langle U^3,P_s U\rangle
                              +6\langle U^2,P_s U^2\rangle\big).
$$
其极限为 $8\langle U^3,H U\rangle-6\langle U^2,H U^2\rangle=0$，由[05 真面链式法则][chain]。对有界型域 $u$，用上界相同的正高度预测作型逼近，先用 $P_\epsilon u$、再以有界面柱逼近进入 $P_\epsilon$ 的输入。差的四次增量由常数乘二次增量控制，再用谱定理，故推广到 $u$。由 (2) 的正核比较换回 $K_s$ 即得 (3)。

在定义 $\mathcal B(v,G)$ 的积分中，$(u(\xi)+u(\eta))\delta v$ 与 $\delta u$ 相差至多 $C|\delta u|^2$。$s^{-1}\int |\delta G|^2dK_s$ 有界，当 $G=h/r$ 时用 (1) 首式及两端正下盖，$G=v$ 时由 (2) 及有界区间内的 Lipschitz 性。故可用 (3) 和 Cauchy 把上述因子换成 $\delta u$，再用 (2) 得 (1) 的第二式。

## 比值的型连续性

对 $F$ 属于上述向量的线性张成，$g=rF$ 未必在算子域，仍有
$$
             g\in\operatorname{Dom} A^{1/2},\qquad
 \boxed{\quad
 \mathcal B(F,F)\le
      C\left(\|A^{1/2}g\|_2^2+\|A r\|_2 \|g\|_4^2\right) .
       \quad}                                                      \tag{4}
$$
常数只用 $l,r$ 的上下盖。另若 $l,r$ 在 $A$ 图范数连续并有相同上下盖，则
$$
                        r v\ \text{在 }\
                 \operatorname{Dom} A^{1/2}\cap L^4
                           \ \text{连续}.                           \tag{5}
$$

证明时用
$$
 \langle g,A_s g\rangle
      =\langle A_s r,r F^2\rangle+
                     \frac1{2s}\iint r(\xi)r(\eta)|\delta F|^2\,dK_s .
                                                                    \tag{6}
$$
先取 $F=v$，由 (2)–(3)，末项有极限
$$
         \langle A l,r B\rangle-\langle A r,l B\rangle ,
                           \qquad B=-1/(4u).
$$
这是因为 $(\delta v)^2$ 和 $\delta u\,\delta B$ 相差至多 $C|\delta u|^3$，用二次和四次增量作 Cauchy。谱定理给 $rv$ 在型域，并给其型半范数平方为 (6) 的极限。两端权按图范数连续时，该极限连续，$rv$ 在各有限阶均值下也连续。闭型中的弱紧性与范数连续性便给 (5)。对一般 $F$，型域归属由线性得出，在 (6) 中取极限，再用 $l,r$ 的正上下盖比较增量积分，得到 (4)。

这些公式只涉及同一段的 $A$，$\Gamma$ 的连续链式输入则用无源 $H$。两套域的交集从未用来放置比值的分子或分母。下一步在[分段长度](metric.md)中拼接。

[chain]: ../../20261211-ising-c4-05/energy/chain.md
