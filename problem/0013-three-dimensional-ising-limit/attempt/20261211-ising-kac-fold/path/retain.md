# 删去固定倍窄带仍能恢复的推进向量

采用[局部穿孔上盖 (1)](packing.md)、[纵条聚点 (1)–(8)](strip.md)、[条件能量谱 (1)–(4)](conditional.md)及所引候选输入。固定一条实际磁切线，$\tau=\sqrt2\epsilon$，$B_\epsilon$ 为光向推进，$E_\epsilon=\tau B_\epsilon A B_\epsilon^*=b+\epsilon^2 a$，$J_\epsilon=(D A^{-1/2})B_\epsilon^*$，真空上取零。$b\lambda(dy)$ 是光向能量的横位置测度。

## 结论

取 $I$ 为有界开区间或全横轴，$L>0$ 固定，$r$ 任意。记
$$
          T_{r,\epsilon}=(r-L\tau,r+L\tau)\times I,\qquad
                \Pi_T u=E[u\mid \xi_{T^c}] .
$$
记 $\lambda_{\rm ac}$ 为下面定义的标记位置测度，它满足
$$
       0\le\lambda_{\rm ac}(dy)\le
              \lambda_{\rm at}(dy)
                 =\mathbf1_{\{\lambda(\{y\})>0\}}\,\lambda(dy) .
$$
这里下标 $\rm ac$ 指所标原子的**能量**具有条件密度，位置本身为原子。只用较弱版本时可全篇将 $\lambda_{\rm ac}$ 换为 $\lambda_{\rm at}$。

有与切线及条带无关的常数 $C,C_1$，对 $\psi$ 支在 $0\le b\le B$，有
$$
 \boxed{\quad
 \begin{split}
   \limsup_{\epsilon\downarrow0}\sup_r
       \|(1-\Pi_{T_{r,\epsilon}}) B_\epsilon^*\psi\|_2^2
      \le C \min(1,LB)\,
          \left\langle\psi,(e^{2C_1 L b}-1)\lambda_{\rm ac}(I)\psi\right\rangle .
 \end{split}\quad}                                                 \tag{1}
$$
对任意 $\psi\in L^2(\pi)$ 有
$$
 \boxed{\qquad
       \lambda_{\rm ac}(I)\psi=0\quad\Longrightarrow\quad
        \lim_{\epsilon\downarrow0}\sup_r
            \|(1-\Pi_{T_{r,\epsilon}}) B_\epsilon^*\psi\|_2=0 .
 \qquad}                                                           \tag{2}
$$
真空的 $\lambda_{\rm ac}$ 取零。特别若在所测谱上 $I$ 中的光向位置只有弥散质量，仍可恢复。这将 05 [无质量区 (1)][null] 中的 $b_I=0$ 条件放宽。这里始终先固定 $L$。与该端[平方根宽度 (3)][critical]合用，若 $b_I$ 在一枚非零输入上严格正而 $\lambda_{\rm ac}(I)=0$，宽度为任意固定倍 $\tau$ 的带外资料恢复整份输入，改用任意固定倍 $\sqrt\tau$ 的带外资料时只能恢复一个范数趋零的向量。

## 统一的标记事件

在[纵条稿 (6)](strip.md)的带标记空间 $\mathcal K$ 上，取一份有限谱控制测度，例如取可数稠密单位向量组的谱测度正权和，权和为一。记
$$
              \gamma=(y,b\mathbf1_{\{z\ne y\}}\lambda(dz)),
                    \qquad e=b\lambda(\{y\}).
$$
按 $\gamma$ 分解这份控制测度，在每条条件 $e$ 轴上去掉奇异部分的一份零测承载集，并去掉 $e=0$，保留事件记为 $V$。可按[条件能量谱稿](conditional.md)用无穷上密度选取联合可测的零测集。定义
$$
                \lambda_{\rm ac}(dy)=\mathbf1_V(\gamma,e)\lambda(dy).
$$
所有标记向量的 $(\gamma,e)$ 谱测度都对控制测度绝对连续，故条件绝对连续部分和奇异部分分别取同一事件及其补集即可，换等价控制测度无影响。这里条件绝对连续并不意味着该事件中的每一份原子都能被窄带读到。

对 $\phi$ 也在 $b\le B$ 上，由[条件能量谱 (1)](conditional.md)及 $0\le e\le B$，
$$
 \begin{split}
     \limsup_{\epsilon\downarrow0}\sup_r
          \int_{\{|x-r|\le K\tau,\ y\in I\}}
                    |J_\epsilon\phi|^2d\mu
         \le C\min(1,KB)\langle\phi,\lambda_{\rm ac}(I)\phi\rangle .
 \end{split}                                                       \tag{3}
$$
确实绝对连续密度平方根在 $[0,B]$ 上的一次范数平方至多是 $B$ 乘该条件质量。对 $I$ 的限制可先用连续上盖，因为固定横点在算子值 $\lambda$ 中没有质量，见 05 [无质量区 (3) 后][null]。允许 $I$ 稍扩大且最后收回。

## 带外预测

[局部穿孔上盖 (1)](packing.md)可用于 $I=\mathbb R$。说明这一步。让 $I$ 先按有限段穷尽。右侧权单调增到只依赖 $x$ 的带权。左侧在给定无限带外记录后，增加的两端远记录对每个固定紧支面柱的条件预测改动趋零。确实先把柱的支撑在带内外分开，给定带外后只需考虑内部的有界读数。由 t16v [片迹稿的第一个条件比较][trace]，带内紧片和两端远记录在共同外条件下有趋一的相对表。该比较可对带外两半面作穷尽。边界线由带内外的内核逼近处理，因截去面积趋零的细邻域对磁窗给出二次小量。一般二次向量由有界紧支面柱逼近。故左侧也传至整带。

先取 $\psi$ 在固定 $A$ 能带内且 $b\le B$。$u=B_\epsilon^*\psi$，设 $d=L\tau$，$s=2C_1 d$。在穿孔上盖中用 $F=e^{sA}u$，则 $P_{s-w}F=e^{wA}u=B_\epsilon^*e^{(w/\tau)E_\epsilon}\psi$。置 $l=w/\tau$，得
$$
      \|(1-\Pi_T)u\|^2
         \le C\int_0^{C_1 L}\int W(z)
               |J_\epsilon E_\epsilon^{1/2}e^{lE_\epsilon}\psi|^2 d\mu\,dl .
                                                                    \tag{4}
$$
这里 $W(z)=(1+\operatorname{dist}(z,T)/(L\tau))^{1-2p}$。内侧输入在固定 $l$ 区间上一致趋于 $b^{1/2}e^{lb}\psi$，且有一致范数界。

逐个 $l$ 使用
$$
   W(z)\le C\sum_{j\ge0}2^{j(1-2p)}
                \mathbf1_{\{\operatorname{dist}(z,T)\le 2^j L\tau\}} .
$$
对固定 $j$，可先在横端把 $I$ 扩大固定小量，再令 $\epsilon\to0$，用 (3) 取 $K=(1+2^j)L$。最后收回横端，求和。由于 $p>1$，
$$
           \sum_{j\ge0}2^{j(1-2p)}\min(1,(1+2^j)LB)
                              \le C_p\min(1,LB).
$$
对各项可先以范数界支配再取上极限。对 $l$ 积分，$\int_0^{C_1L} b e^{2lb}dl=(e^{2C_1Lb}-1)/2$，故得 (1)。全程可任取中心序列。

最后对固定 $b\le B$ 的输入撤去 $A$ 截断，因左侧是收缩的范数，右侧在这一 $b$ 带连续。若 $\lambda_{\rm ac}(I)\psi=0$，先按 $b$ 截断仍满足同一条件。用 (1) 再取 $B\to\infty$ 得 (2)。这里不要求 $\lambda_{\rm ac}$ 与 $A$ 对易。

[null]: ../../20261211-ising-c4-05/evolution/null.md
[critical]: ../../20261211-ising-c4-05/evolution/critical.md
[trace]: ../../20261211-tangent-uniqueness/fk/subplane.md
