# 逆向熵和两个条件互信息

沿用[留隙平面稿](../dust.md)的记号。将两份信号都先乘同一个固定正数 $\epsilon$，使全域上
$$
         0\le \epsilon^2\operatorname{Cov}(X\mid U)\le I/2,
       \qquad 0\le \epsilon^2\operatorname{Cov}(Y\mid V)\le I/2,
 \qquad U=\epsilon X+W,\quad V=\epsilon Y+W'.
$$
后一对条件协方差均指各自真实的加噪通道。这样的 $\epsilon$ 存在，由该稿 (3) 对整个 $C$ 的二点行和及任意实场上盖。加噪的二次项逐坐标恒定，故观测只施加实场。固定非零的信号单位不改变最后的辨识。

给 $P,Q$ 作该稿 (1) 的缩放，令
$$
 \begin{aligned}
 m(u)&=E_\pi[V\mid U=u],& n(v)&=E_\pi[U\mid V=v],\\
 J(u)&=\nabla m(u)=\lambda\operatorname{Cov}_\pi(V\mid U=u),
 & J'(v)&=\nabla n(v)=\lambda\operatorname{Cov}_\pi(U\mid V=v).
 \end{aligned}
$$
取 $\lambda\ge1$。对任意二分 $A,B$，记
$$
 \begin{aligned}
 \mathcal D_A
   &= I_\pi(V_A;V_B\mid U)+I_\pi(U_A;U_B\mid V)\\
   &= I_P(A;B)+I_Q(A;B)-I_\pi(U_A;V_B)-I_\pi(V_A;U_B),\\
 D_A&=D(\pi_A\otimes\pi_B\Vert\pi).
 \end{aligned}                                                       \tag{1}
$$
第二行来自[剖面恒等式 (5)](section.md)。注意两个不同的量 $\mathcal D_A,D_A$。

**结论。** 有维数、$\lambda$ 及分区无关的 $C$ 使
$$
 \begin{aligned}
 & E_P\|J_{AB}\|_{\rm HS}^2+E_Q\|J'_{AB}\|_{\rm HS}^2\le C\mathcal D_A,\\
 & E_\pi\operatorname{Var}(V_f\mid U_A)
       \le C\|f\|^2(\lambda^{-1}+\mathcal D_A)
                         \qquad (\operatorname{supp} f\subset A).
 \end{aligned}                                                       \tag{2}
$$
反向亦然。当 $A$ 是一枚固定层级的 Cantor 片，$B$ 是其余坐标时，还有
$$
 \boxed{\qquad
 D_A\le C_A + C_A\lambda
        \min\{E_P\|J_{AB}\|_{\rm HS}^2,E_Q\|J'_{AB}\|_{\rm HS}^2\}
            \le C_A(1+\lambda\mathcal D_A).
 \qquad}                                                            \tag{3}
$$
常数 $C_A$ 不依赖两网格和 $\lambda$。因而在不同切线的反设下，由[留隙平面稿 (12)](../dust.md)，某个固定层级的至少一枚片上，**两向**跨区导数平方和都至少为正常数，且 (1) 的四项互信息之差至少为正常数。后面的片可以逐表选取。尚未证明这一差趋零。

## 两侧条件曲率

密度 $p,q$ 的负对数 Hessian 全在 $[c I,I]$ 内，$c=1/2$。给出 $U$ 后 $V$ 的负对数 Hessian 为
$$
           -\nabla^2\log q(V)+\lambda J'(V).
$$
反向同样成立。令 $M$ 为 $J,J'$ 全部特征值的共同上确界，$m_0$ 为共同下确界。先用 $J,J'\ge0$ 和 Brascamp–Lieb 得 $M\le\lambda/c$。于是可对同一条件密度再用 Cramér–Rao 下盖和 Brascamp–Lieb 上盖，得到
$$
          m_0\ge\frac{\lambda}{1+\lambda M},\qquad
          M\le\frac{\lambda}{c+\lambda m_0}.
$$
下盖只须对任意单位方向 $f$ 将本坐标与条件分数配对得 $-1$，而分数平方均值为负对数密度的二阶导数均值。两式合并得 $c M(1+\lambda M)\le\lambda$，故
$$
    \kappa I\le J,J'\le c^{-1/2}I,\qquad
                  \kappa=(1+c^{-1/2})^{-1}.                         \tag{4}
$$
特别是 $\pi(V\mid U)$ 及 $\pi(U\mid V)$ 的负对数 Hessian 下盖均为 $\kappa\lambda I$。上述条件密度光滑且有高斯尾，由有限混合边际及[正核势](../../20261211-tangent-uniqueness/higher/sinkhorn.md)的凸性。上下 Hessian 界给出各分数至多线性增长。

## 互信息看到全部跨区协方差

对任一曲率下盖 $a I$ 的强对数凹实向量 $Z=(Z_A,Z_B)$，有
$$
         I(Z_A;Z_B)\ge
           \tfrac12 a^2\|\operatorname{Cov}(Z_A,Z_B)\|_{\rm HS}^2 . \tag{5}
$$
确实，$\operatorname{Cov}(Z)\le a^{-1}I$ 对任意线性倾斜后也成立，故 $Z_A$ 的中心化对数矩母函数至多为 $\|v\|^2/(2a)$。对每个 $Z_B$ 用线性测试的熵不等式，再最优化，给出
$$
 I(Z_A;Z_B)\ge (a/2)E\|E[Z_A\mid Z_B]-E Z_A\|^2.
$$
用 $Z_B$ 的最佳线性回归下盖右端，再用 $\operatorname{Cov}(Z_B)\le a^{-1}I$ 即得 (5)。对每份条件律使用 $a=\kappa\lambda$，再取平均，得到 (2) 第一行。

对 $V_f$ 先在给定 $U$ 下算剩余方差，(4) 给出 $C\|f\|^2/\lambda$。$m_f(U)$ 在给定 $U_A$ 后的方差，由 $P(U_B\mid U_A)$ 的 Poincaré 不等式至多是 $c^{-1}$ 乘对应的 $\|\nabla_B m_f\|^2$ 条件均值。用 (2) 第一行即得第二行。此处无需两块之间有正距离。

## 条件分数比较

写 $\widetilde\pi=\pi_A\otimes\pi_B$，$\widetilde P=P_A\otimes P_B$。将相对熵先按 $U$ 拆开，
$$
 D_A=D(\widetilde P\Vert P)+
       E_{\widetilde P}D(\widetilde\pi(V\mid U)\Vert\pi(V\mid U)).
$$
第一项由[留隙平面稿 (7)](../dust.md)上盖于 $C_A$。第二项对每个 $U$ 用 $\pi(V\mid U)$ 的对数 Sobolev 不等式，至多为
$$
 \frac1{2\kappa\lambda}
    E_{\widetilde\pi}\|\nabla_V\log(\widetilde\pi/\pi)\|^2 .
 \tag{6}
$$
这里用强对数凹密度的标准 Bakry–Émery 界。以下也直接验证右端有限。

设 $F_A(V)=\nabla_A\log q(V)-\lambda n_A(V)$，其中下标表示坐标子向量。联合律在 $V_A$ 上的分数为 $F_A(V)+\lambda U_A$。积分掉另一组后，$\pi_A$ 的相应分数为其给定 $U_A,V_A$ 的条件期望。因此
$$
  \nabla_{V_A}\log(\widetilde\pi/\pi)
    =E_\pi[F_A(V)\mid U_A,V_A]-F_A(V).                               \tag{7}
$$
扣加 $f_A(V_A)=E_Q[F_A(V)\mid V_A]$。第一项与 $f_A$ 之差只读 $\pi_A$，由 Jensen，它在 $\widetilde\pi$ 的平方均值至多为 $E_Q\|F_A-f_A\|^2$。第二项与 $f_A$ 之差只读 $V$，用 $\widetilde Q\le C_A Q$ 得同样上盖乘 $C_A$。由 $Q(V_B\mid V_A)$ 的 Poincaré 不等式，
$$
 E_{\widetilde\pi}\|\nabla_{V_A}\log(\widetilde\pi/\pi)\|^2
 \le C_A E_Q\big[
       \|(\nabla^2\log q)_{AB}\|_{\rm HS}^2
                   +\lambda^2\|J'_{AB}\|_{\rm HS}^2\big].
$$
第一个跨区 Hessian 是单层 $\epsilon Y$ 的条件协方差。由各项的零场上盖和两片正距，它的平方和至多为 $C_A$，因为每项有两个格胞质量的平方根，平方求和时还原 $\omega\otimes\omega$ 积分。另一块同理。将这两项代入 (6)，再交换两层重复一次，证明 (3)。
