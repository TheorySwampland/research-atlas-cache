# 一阶读数的两个偶自旋槽

ising-02（t17d），Lacia。沿用[零横动量与奇偶 (1)–(5)](spin.md)（`cf6f7b75`）的三维临界零场最近邻磁切线 $X$、归一及候选前提。还用[无相位稿](phase.md)证明中 $D_R^{-2}$ 的长度传播和图上盖。无尺度平均。这里只重排两个端点的表达式，说明符号问题可在偶自旋中讨论。

## 公式

固定 $I<J_0$ 和 $\eta\in C_c^\infty(I\times J_0)$。用 $u=u_{\eta/r}$，$r=z-y$，$H=M^2$，$P_R=H/(H+R^2)$，$D_R=(1+H/R^2)^{1/2}$。写
$$
    F=\mathscr R(0)=(-1)^S\mathfrak r,\qquad
    \bar\kappa=F\kappa F,\qquad
    K=\kappa+\bar\kappa,\qquad
    V=4 S^2/H,\qquad  A=K+V .
$$
$S$ 是静止自旋，$\mathfrak r$ 是横反射，$\kappa=\Lambda^2$。$K,V$ 在共同型域各有非负二次型，不要求它们彼此对易。下文的 $P_R A u$ 与 $A P_R t$ 仅表示以下两项，$t=J_t1$ 仍是广义波，$T_R=J_t[M^2/(M^2+R^2)]$ 取正长度版本。
$$
 \begin{gathered}
    L_R=P_R A u :=
        2P_R P_{\rm e}\kappa u+\frac{4S^2}{H+R^2}u,\\
    W_R=A P_R t :=
        2P_{\rm e}\kappa T_R+
                                  16J_t[(H+R^2)^{-1}].
 \end{gathered}                                                       \tag{1}
$$
最后一项的 $H$ 作为质量函数的自变量。$P_{\rm e}$ 为偶整数自旋投影。每一枚 $U=u,T_R$ 都有 $FU=\mathfrak r U=U$，两种反射在普通谱截断上可用，故 $K U=2P_{\rm e}\kappa U$。对 $\kappa u$ 用[奇偶稿 (5)](spin.md)中的低阶矩定义，$\kappa T_R$ 用调和近似。全式只在 (1) 所示顺序下使用。则
$$
 \boxed{\qquad
       C_X(\eta)=\frac{R^2}{8}\langle L_R,W_R\rangle
                              +O_\eta(R^{\theta-1/2}).
       \qquad}                                                       \tag{2}
$$
两槽均为横反射偶、静止自旋为偶整数的波。左槽可用 $D_R$ 的一阶图对偶，右槽为图向量。一阶符号判据只需对每枚实际切线及非负 $\eta$ 证明 (2) 的主项实部有非负上极限。非负的二次型本身并不给异槽的结论。

## 加入零项

奇偶稿 (4)–(5) 先给
$$
    C_X(\eta)=
      \frac{R^2}{4}\left\langle
          \frac{4 S^2}{H+R^2}u-2P_R P_{\rm o}\kappa u,\
                                     \kappa T_R\right\rangle
                              +O_\eta(R^{\theta-1/2}).
$$
与第一槽 $L_R$ 的差是 $-2P_R\kappa u$。该项配右槽并乘 $R^2$ 后有 $O_s(R^{s-3/2})$，其中 $\theta<s<1/2$。确实由长度传播及压力波分片，
$$
       \|D_R\kappa P_R\kappa T_R\|\lesssim R^{-7/2}.
$$
这里 $P_R=1-D_R^{-2}$，先按 $\Lambda\le C/R$ 和 $\Lambda\asymp l/R$ 的光滑窗 $l=2,4,\ldots$ 分解 $P_R\kappa T_R$，各片 $D_R$ 图上盖为 $C_N R^{-3/2} l^{-N}$，首片取 $l=1$。再乘 $\kappa$ 多付 $C(l/R)^2$，如[奇偶稿 (4) 的证明](spin.md)。故可将 $\kappa$ 从 $u$ 一侧移到另一侧，先插入固定大长度截断，不影响半圆支撑，再在右槽去掉，该截断误差按分片任意逆幂小。$u$ 在 $(1+M^2)^{-s/2}$ 图的普通范数有限，得所述界。因 $L_R$ 的自旋全偶，第二槽的 $\kappa T_R$ 此时可直接换成 $P_{\rm e}\kappa T_R$。

最后检查 (1) 第二行的附加项。对 $4 S^2/(H+R^2)$ 只付 $S^2=4$，因 $J_t$ 是真实自旋二标签。用剪切测度 $\rho_2([0,m])\le C m$，
$$
   R^2\left|\left\langle\frac{4S^2}{H+R^2}u,
                         J_t[(H+R^2)^{-1}]\right\rangle\right|
                     \le C_s R^{s-3/2}.
$$
对另一项，将 $P_R$ 移到第二槽，$P_R J_t[(H+R^2)^{-1}]$ 在正长度处恰为 $-\partial_{R^2} T_R$。该等式在 $\kappa$ 后亦成立。由[图全纯 (4)](../review/chirp.md)及 Cauchy，
$$
       \|D_R\kappa J_t[H(H+R^2)^{-2}]\|
                            \lesssim R^{-7/2}.
$$
用固定光滑长度截断把 $\kappa$ 移槽即得同阶余量，向量若有零长度部分也被 $\kappa$ 消去。各附加项均小于 (2) 误差，证明完毕。

## 算子次序

若只把 $K$ 直接换成两倍 $\kappa$，上面添加的小项并不说明换后仍有 (2)。所用的是**左、右槽同时限在偶自旋**的事实。形式上 $P_R A$ 与 $A P_R$ 为伴随顺序。第一槽的 $A$ 在 $P_R$ 之前，第二槽在其后，不能由 (2) 把两者当成同一个平方根。没有对 $A$ 单独要求可闭性或假定 $[S,\kappa]=0$。
