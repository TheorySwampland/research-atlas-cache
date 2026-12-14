# 不拆增量的互信息差，取交换子与移过一段条件

目标是比较[扫管 (7)](ridge.md)中两条路径的损失。不预设沿零方向增加的区域里有自己的局域因子。本页把[完整条件量][cell]的被比较对象换成一般包含。以下是算子代数上的论证，几何接入另需核实各个包含。

## 1　定义与连续性

在可分 Hilbert 空间上用同一向量态。对具体 von Neumann 代数 $P\subset Q$ 及 $X\subset Q'$ 定义
$$
     N(P,Q;X)=\sup_{F\subset X}
                    [ I(F:Q)-I(F:P)]\in[0,\infty] .                \tag{1}
$$
$F$ 取含单位的有限矩阵因子。每项非负、有限。$X$ 有内部矩阵逼近，指有 $F_n\subset X$ 一列，任意有界元均可在一致有界下沿此列强星逼近。沿**任一份**这种逼近列，
$$
      N(P,Q;X)=\lim_n[I(F_n:Q)-I(F_n:P)] .                          \tag{2}
$$
以下使用[互信息链式][cell]、[有限侧态范数连续][filter]、[有限因子纯化对偶 (5)][pure]及这些引理各自的输入。

先说明固定试验传递。对 $F=M_k\subset X$，有保幺完全正映射 $\phi_n:F\to F_n$ 强星逼近嵌入。将矩阵单位的 Choi 阵开正平方根，逐项强星逼近，回乘得到正阵。对应映射暂记 $\psi_n$。用 $(\psi_n(1)+\epsilon)^{-1/2}$ 在两侧规一，残差通过固定标量态补齐，再慢送 $\epsilon\downarrow0$。由矩阵元有限，对任意 $R\subset X'$，$\phi_n$ 与 $R$ 的联合态趋于 $F$ 与 $R$ 的联合态，按态范数甚至一致于 $R$。确实每个矩阵元只须控制差作用真空的范数。固定有限一侧可用二元混合标记的熵界传递互信息。

在有限矩阵上，输出 $F$ 的互信息增量不超过完整 $F_n$ 的增量。先在 $F_n$ 上附加独立的纯矩阵因子，用等距扩张把输出实现成里面的一个矩阵子因子。把余因子按链式加回时，新添项非负，由 $P\subset Q$ 和互信息单调性。这个论证不要求 $Q$ 分解为 $P$ 及某个通道的乘积。故 (2) 的下极限至少为任一固定 $F$ 的值，另向由定义。

**移过条件。** 对 $P\subset Q\subset T$ 和可逼近的 $X\subset T'$，以及另一个与 $Q,X$ 均对易、也有该种逼近的 $Y$，分别有
$$
 \begin{aligned}
  N(P,T;X)&=N(P,Q;X)+N(Q,T;X),\\
  N(P,Q;X\vee Y)&=N(P,Q;X)+N(P\vee X,Q\vee X;Y).
 \end{aligned}                                                     \tag{3}
$$
第一式是 (2) 同列相加。第二式先取固定矩阵 $E\subset Y$，用 $F_n\vee E$ 作逼近，由有限侧链式把增加项改成 $I(E:Q\vee F_n)-I(E:P\vee F_n)$。这两项各自收敛，由 Kosaki 变分式在代数内的强星逼近及单调性。再取 $E$ 逼近 $Y$。左侧也收敛到所需值，因为可为第 $m$ 个 $E_m$ 取足够晚 $n\ge m$ 使其和 $F_n$ 的值趋于该次上确界，同时 $F_n\vee E_m$ 逼近 $X\vee Y$。若某项无穷，用趋于无穷的下盖选择。两个等式都只相加非负量。特别地，若 $P=D,\ Q=D\vee Z$ 且 $D,Z,X$ 两两对易、$Z$ 也可逼近，则 $N(P,Q;X)=d(X:Z\mid D)$。

## 2　对偶只需一次闭合条件

写 $\widehat P=(P\vee X)'$，$\widehat Q=(Q\vee X)'$。则
$$
 \begin{aligned}
       N(\widehat Q,\widehat P;X)&\le N(P,Q;X),\\
       N(\widehat Q,\widehat P;X)&=N(P,Q;X)
       \quad\text{若 }(P\vee X)\cap X'=P,\quad
                         (Q\vee X)\cap X'=Q .                     \tag{4}
 \end{aligned}
$$
只需证首式。第二行在首式上再作一次对偶，因为两次帽子后正好是所写的相对交换子。真空下只用全空间向量态的纯化，不断言每对子域自动闭合。

先想象 $F_n$ 递增并含给定的试验 $F$。写 $R_n(P)=(P\vee F_n)'$。由纯化对偶和有限侧数据处理，
$$
 I(F:R_n(P))-I(F:R_n(Q))\le I(F_n:Q)-I(F_n:P).
$$
左侧两项从上收敛，由同一纯化对偶及从下穷尽。下面去掉递增和包含两条额外要求。

对第 1 节的 $\phi_n$ 取矩阵扩张 $B_n=F_n\otimes M_{d_n}$，附加纯向量 $e_n$。存在保幺嵌入 $\pi_n:F\to B_n$ 使沿 $e_n$ 的压缩为 $\phi_n$。例如写 $F_n=M_{l_n}$，在有限维处作 Stinespring 扩张，增加表示的重复份数使总维数为 $l_n d_n$，并以一次酉变换对齐输入子空间。以下把原向量 $\xi$ 识别为 $\xi\otimes e_n$。对每个 $f\in F$，
$$
          \pi_n(f)(\xi\otimes e_n)-(f\xi)\otimes e_n\to0 ,
$$
由展开平方及 $\phi_n(f^*f),\phi_n(f)$ 的收敛即得。伴随也成立。

在扩张空间记 $R_n(P)=(P\vee F_n)'\otimes1$。声称
$$
              I(\pi_n(F):R_n(P))\longrightarrow I(F:\widehat P).
                                                                    \tag{5}
$$
下盖因 $\widehat P\otimes1\subset R_n(P)$ 及固定有限试验的连续性。上盖用纯化对偶把另一侧换成
$$
                 \pi_n(F)'\cap\big[(P\vee F_n)\bar\otimes M_{d_n}\big].
$$
对它的互信息只须证明下盖。给定 $S\in F'\cap(P\vee X)$，在 $P\vee F_n$ 中取一致有界的强星逼近后张量单位，再对 $\pi_n(F)$ 的酉群作共轭平均。所得算子属于刚写的交，且在 $\xi\otimes e_n$ 上仍强星逼近 $S$ 的作用。确实有限维酉群上的前式一致，或直接用矩阵单位写平均。每个固定有限次的有界乘积也可如此传递。用 Kosaki 变分式，联合态和边际积态在指定有限组变分测试上都收敛，即得另一侧下盖。再用 $S(\pi_n(F))\to S(F)$ 与有限侧对偶即证 (5)。

对 $Q$ 同样成立。在扩张空间用 $\pi_n(F)\subset B_n$，
$$
 \begin{aligned}
  I(\pi_n(F):R_n(P))-I(\pi_n(F):R_n(Q))
       &\le I(B_n:R_n(P))-I(B_n:R_n(Q))\\
       &= I(F_n:Q)-I(F_n:P).
 \end{aligned}
$$
第二行先对 $B_n$ 用纯化对偶，独立纯辅助系再删去。取极限和试验上确界即得 (4)。

## 3　两侧分别变化的精确消项

以下只在各式所减的 $N$ 有限时书写。记 $X_0\subset X_1$，$Y_0\subset Y_1$，$D,X_1,Y_1$ 两两对易。所有臂及下文用作试验的代数可作第 1 节的逼近。写 $T_{ij}=D\vee X_i\vee Y_j$，$d_{ij}=d(X_i:Y_j\mid D)$。假设
$$
   T_{ij}'=U_i\vee V_j,\qquad U_1\subset U_0,\quad V_1\subset V_0,
      \qquad V_0\vee Y_0=V_1\vee Y_1,                               \tag{6}
$$
并且 $U_0$ 与 $V_0,Y_1$ 对易。要求 (4) 第二行的闭合条件对 $P=D\vee X_0,\ Q=D\vee X_1,\ X=Y_j$ 各成立。则
$$
 \boxed{\quad
 d_{11}+d_{00}-d_{10}-d_{01}
             =N(U_1,U_0;V_0)-N(U_1,U_0;V_1).
 \quad}                                                             \tag{7}
$$
若 $U_0,V_0$ 本身有有限互信息，右侧就是两侧互信息的增差。更一般地，即使它们的互信息无穷，仍只取 (1) 的有限侧差。

事实上
$$
 \begin{aligned}
 d_{1j}-d_{0j}&=N(D\vee X_0,D\vee X_1;Y_j)\\
    &=N(U_1\vee V_j,U_0\vee V_j;Y_j)\\
    &=N(U_1,U_0;V_j\vee Y_j)-N(U_1,U_0;V_j).
 \end{aligned}
$$
三行依次由 (3) 第一行、(4)、(3) 第二行。最后用 (6) 即得。只要 $d_{11},N(U_1,U_0;V_0)$ 有限，(3) 保证其余均有限。这里 $X_i$ 及 $Y_j$ **不要求增量有内部因子**，可以是沿零方向变化的代数包含。

在[零旋转扫盘](ridge.md)中，(6) 对应一条完整双向管，在左臂只改上侧、右臂只改下侧。$U_i,V_j$ 对应两条边外的平行剖面楔。需要另证整管和半管的相应对偶、有限性。同侧的两次改动会同时进入同一个 $U_{ij}$，不满足 (6)，尚需控制这一项。

[cell]: ../../20261211-ising-c4-07-radial-comparison/cone/intrinsic.md
[filter]: ../../20261211-ising-c4-07-radial-comparison/cone/filter.md
[pure]: ../../20261211-ising-c4-07-radial-comparison/cone/swap.md
