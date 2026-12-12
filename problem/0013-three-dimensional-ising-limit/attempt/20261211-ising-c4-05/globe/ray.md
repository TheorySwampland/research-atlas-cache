# 同一个平方可和面源的两种小场损失

Lacia，ising-05。条件证明。采用[一格高度 (2)](alternate.md)和[镜根高度平均 (1)–(2)](height.md)的候选输入。本页不使用后者末节的非定常测度、两小窗或跨切线校准，仅在**一条**实际切线上取两枚面窗。另用 t13s [内外相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)和[单面重建](../../20261211-tangent-uniqueness/fk/single.md)。

## 只读同一个格点

在题定无限体积自由态上，记 $G,T_x,B(h),C(h)$ 如[交替稿](alternate.md)，上下镜腿各一格。取 $h\ge0$ 为固定的非零格面源，$h_0=0$，$\sum_x h_x^2<\infty$。因 $G(x)\lesssim(1+|x|)^{-2\alpha}$ 且 $2\alpha>1$，格面上 $G$ 平方可和，故 $C(h)<\infty$。而[二点格差](../../20261211-conformal-locality/fold/difference.md)给 $B(h)\le C C(h)$。定义
$$
 \begin{aligned}
    F_h(t)&=B(h)-\sum_x |x|^2 h_x E_{t h}T_0 T_x,\\
    J_h(t)&=C(h)-t^{-1} E_{t h}\sigma_0,\qquad t>0 .
 \end{aligned}                                                       \tag{1}
$$
无限源只用有限非负截断的极限。磁化按 GKS 单调，反号二点由[删图公式](../../20261211-conformal-locality/choice/magnetic/delete.md)逐坐标非增，外加和有上述可积上盖，故两个极限存在、与穷尽无关。这里没有给 $\exp(t\sum h_x\sigma_x)$ 假定无穷体积的有限期望。

二者非负、随 $t$ 非减，且在 $t\downarrow0$ 趋零。确实 $J_h\ge0$ 由 GHS，零点极限的另一方向只需固定有限截断的下盖再穷尽。对每个固定 $x$，$E_{t h}T_0 T_x\to E T_0T_x$，先在固定大盒内截断，外端任意强度只改变内部有界读数 $o(1)$，由内外相对混合用于带内端似然的表即可。于是支配收敛给 $F_h(0+)=0$。此外 $J_h(t)>0$，在单个正源站 $x$ 时为 $G(x)[h_x-\tanh(th_x)/t]>0$，增加其它源后损失只增，由 GHS 即得。两函数关于 $t^2$ 都是 Bernstein 函数，直接由[交替稿](alternate.md)的完全单调性及极限得到，也只需使用相应的有限差分不等式。

**必要条件。** 若任一枚实际切线没有尺度律，则可选同一个 $h$，使
$$
   \boxed{\qquad
        \liminf_{t\downarrow0}F_h(t)/J_h(t)
            <\limsup_{t\downarrow0}F_h(t)/J_h(t).
          \qquad}                                                   \tag{2}
$$
更具体地，给任意预定的 $H_j>1$，可使比值在 $t_{j+1}<t_j/H_j$ 的一列上严格趋于两个不同的有限正聚点，分别按奇偶取列。可要求 $\sum_x(1+|x|)^{2\zeta} h_x^2$ 任意小、支撑离零任意远，$\zeta>0$ 只取决于滑动幂上界 $\beta<3/4$。因此若能由原格推出每个这类固定源的损失比在零处有极限，采用 07[消慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)即得完整 C。此处不声称该极限存在是 C 的必要条件。

## 两条不同的损失比

在一条无尺度律的 $X$ 上，记 $b_{X,f},c_{X,f},\eta_X(f)$ 如[高度稿](height.md)。对非负非零光滑紧支面窗，支撑远离原点，令
$$
     p(f)=\eta_X(f)(1-b_{X,f}(1)),\qquad q(f)=1-c_{X,f}(1).
$$
存在 $f_1,f_2$ 使 $p,q$ 都严格正，$p(f_1)/q(f_1)\ne p(f_2)/q(f_2)$。事实上在每条强度射线上，$b,c$ 由一趋零且完全单调，故在正强度都严格小于一。若所有比值均等于 $\lambda$，沿 $s f$ 送 $s\to\infty$，由[高度稿 (2)](height.md)得 $\eta_X(f)=\lambda$ 对所有 $f$ 成立。[镜像点稿 (3)](pole.md)遂给 $K(r)=K(1)r^{-\lambda}$。又 $b_{X,f}(1)=c_{X,f}(1)$ 对所有 $f$ 成立，对 $s f$ 用指数级数各次系数都相同。于是[单窗归约 (5)–(6)](pole-law.md#法向二阶与平面伸缩)得整场尺度律，矛盾。也可直接用 t13v[逐槽判据](../../20261211-ising-kac-fold/generator/velocity.md#逐槽尺度判据)。

## 新环的大小

设 $a_R=g_{\lfloor R\rfloor}$，沿产生 $X$ 的原格列。固定一枚上述 $f$，取[交替稿 (2)](alternate.md#在一格高度读出每一份证人)中满足 $C(h^R)=1$ 的单环和 $s_R\asymp a_R$。选
$$
   0<\epsilon<\min(2\alpha/3,1-4\beta/3),\qquad
      0<\zeta<1-4\beta/3-\epsilon .
$$
令
$$
         \lambda_R=R^\epsilon a_R^{2/3},\qquad
         l_R=\lambda_R h^R,\qquad t_R=s_R/\lambda_R .
$$
则 $\lambda_R,t_R\to0$，$a_R=o(\lambda_R)$，且
$$
        t_R^2/\lambda_R\lesssim R^{-3\epsilon},\qquad
        \|(1+|x|)^\zeta l_R\|_2
             \lesssim R^{\zeta-1+\epsilon}a_R^{-4/3}=o(1).          \tag{3}
$$
第二式用单元面积 $R^{-2}$、总共 $O(R^2)$ 个站及 $a_R\gtrsim R^{-\beta}$。严格的 $\beta<3/4$ 恰保证可选正 $\epsilon,\zeta$。按 (2) 的一格传递，
$$
      \lambda_R^{-1}(F_{l_R}(t_R),J_{l_R}(t_R))
                               \longrightarrow (p(f),q(f)).         \tag{4}
$$

## 旧源在新强度处的误差

任给固定有限非负旧源 $k$，则
$$
 \boxed{\qquad
       \lambda_R^{-1}\big(F_{k+l_R}(t_R),J_{k+l_R}(t_R)\big)
                                 \longrightarrow(p(f),q(f)).
       \qquad}                                                      \tag{5}
$$
写 $Y=\sum_x k_x\sigma_x$。固定内区的任意有界读数与零场相比，在外环似然 $t_R l_R$ 下的变化为 $O_k(a_R)$，常数可依赖内区。这直接用内外相对混合，因为外环半径与 $R$ 可比。若两边同乘内端似然再归一，仍有同一误差。

对 $F$ 的旧环，故可将两枚反号腿的乘积换回只受旧源 $t_R k$ 倾斜的配对，误差 $O_k(a_R)$。后者在零点的线性项由翻号消失，合计损失 $O_k(a_R+t_R^2)$。对新环上的反号二点，加入旧源只影响相对 $O_k(t_R)$，因为旧似然夹在 $e^{\pm t_R\|k\|_1}$ 之间，删图和原图均如此。新环费用至多 $C_k t_R B(l_R)=o(\lambda_R)$。由 (3) 及 (4) 即得第一分量。

对 $J$ 需展开到二次。按 $t_R l_R$ 倾斜的期望记为 $E_*$，则
$$
  \frac{E_{t_R(k+l_R)}\sigma_0}{t_R}
   =\frac{E_*\sigma_0}{t_R}+\operatorname{Cov}_*(\sigma_0,Y)
               +\tfrac12t_R\kappa_{3,*}(\sigma_0,Y,Y)+O_k(t_R^2).
$$
余项只用 $Y$ 有界。协方差为 $C(k)+O_k(a_R)$，三阶累积量因零场翻号为 $O_k(a_R)$。故第二分量的旧源误差也是 $O_k(a_R+t_R^2)=o(\lambda_R)$。只在一次项截断时的 $O_k(t_R)$ 在这里不够。

## 取一个固定无限源

对固定 $t>0$ 另有
$$
       (F_{k+l_R}(t),J_{k+l_R}(t))\longrightarrow(F_k(t),J_k(t)).
                                                                    \tag{6}
$$
新环两份线性量 $B(l_R),C(l_R)$ 为 $O(\lambda_R)$，新环反号贡献也至多 $B(l_R)$。其余只读固定内区，仍用相对混合。

依次按奇偶用 $f_1,f_2$，每步取一个充分远的新环。记第 $j$ 次选择的参数为 $t_j,\lambda_j$，有限源和为 $k_j$。要求 $t_j<1/j$ 及所定的稀疏倍率，$\lambda_j$ 和 (3) 中的加权范数均至多 $2^{-j}$ 乘任一指定小常数。令 (5) 中的两项在除以 $\lambda_j$ 后误差至多 $1/j$。依 (6) 还可对每个 $i<j$ 要求加新环后在 $t_i$ 的两份损失变动各不超过 $2^{-j}\lambda_i$。只有有限多个约束，故可同时做到。设 $h=\sum_j l_{R_j}$，定义中取这批有限截断。对每个 $i$，其后所有误差之和在除以 $\lambda_i$ 后至多 $2^{-i}$。因此
$$
       \frac{(F_h(t_i),J_h(t_i))}{\lambda_i}
          =(p(f_{a_i}),q(f_{a_i}))+o(1),
             \qquad a_i=1\ \text{或}\ 2\ \text{依奇偶}.
$$
由两枚模板的严格分离即得 (2)。环可以层层留任意大的固定倍数空区。初始源可取为空。

**界限。** 此处不可能直接对无限源在零点作普通三阶展开。沿构造的两列 $J_h(t_i)/t_i^2$、$F_h(t_i)/t_i^2$ 均趋无穷。平方可和只控制一次响应，未保证该场的总磁窗方差有限。
