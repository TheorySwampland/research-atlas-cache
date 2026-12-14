# 单边扩张时由局部费用有限传递对偶

考虑两个对易的外区 $U,X$，其间是开管代数 $Q$。以下给出一条只需**较窄**管对偶的传递定理。不能反向使用。引用[包含增量 (1)–(5)](gain.md)及 12 [楔上严格性 (4) 的证明][strict]。

## 1　代数命题

设 $P\subset Q\subset X'$，$X$ 有[内部矩阵逼近](gain.md)，同一向量 $\Omega$ 对 $P,X$ 都循环。写
$$
           \widehat P=(P\vee X)',\qquad
           P^\natural=(P\vee X)\cap X'
$$
及 $Q$ 的相应记号。则
$$
 \boxed{\quad
    P=P^\natural,\qquad N(\widehat Q,\widehat P;X)<\infty
                  \quad\Longrightarrow\quad Q=Q^\natural .
       \quad}                                                       \tag{1}
$$
代价只需在两份**外区**间有限。无须 $I(X:\widehat P)$ 有限。

事实上 $P^{\natural}\vee X=P\vee X$，故反复用[包含增量 (4)](gain.md)，
$$
 N(P^\natural,Q^\natural;X)
        =N(\widehat Q,\widehat P;X)\le N(P,Q;X).
$$
从左到右的第一个不等方向由对带帽的包含取交换子，另一方向由对带 $\natural$ 的包含取交换子。若 $P=P^\natural$ 且中项有限，则用包含链
$$
                    N(Q,Q^\natural;X)=0.                            \tag{2}
$$

补上 (2) 的严格性。记 $L=Q^\natural$。对任一矩阵因子 $F\subset X$，
$I(F:L)=I(F:Q)$。在 $L^2(F)\otimes\mathcal H$ 上用两边际的积向量
$\xi_0=\omega_F^{1/2}\otimes\Omega$，它对 $F\bar\otimes Q,F\bar\otimes L$ 都循环分离。实际联合态在两者上正规。和[严格性 (4)][strict] 一样，以实际态对乘积态的相对模算子 $D_Q,D_L$ 写相对熵。前者的闭型是后者的限制，因为在 $a\xi_0$ 上均为 $\omega_{\rm joint}(aa^*)$，先用小代数的核心。两熵之差为
$$
 \int_0^\infty s\left\langle\xi_0,
       [(s+D_L)^{-1}-(s+D_Q)^{-1}]\xi_0\right\rangle\,ds .
$$
两熵有限，被积式中的算子非负。故两预解作用在 $\xi_0$ 上相同，得到同一份 $D^{1/2}\xi_0$，它是两态在各自自然锥中的代表。于是 $1\otimes J_Q J_L$ 固定此向量，$J_Q,J_L$ 是相应单份真空模共轭。$J_Q J_L$ 把 $L$ 共轭进 $Q$，故
$$
       \omega(f y)=\omega(f J_Q J_L y J_L J_Q)
                      \qquad (f\in F,\ y\in L).
$$
右侧的共轭与 $F$ 无关。由内部逼近等式适用于全部 $X$。由 $X\Omega$ 稠密以及 $\Omega$ 对 $L\subset X'$ 分离，得 $y=J_Q J_L y J_L J_Q\in Q$。这证 (1)。

## 2　局部费用版本

若有两组代数 $T_0\subset T_1$，$U_1\subset U_0$，同一个 $V$，且
$$
         T_i\vee V=U_i',\qquad [T_i,V]=0 ,
$$
$T_0,V$ 均有循环真空，$V$ 可内部逼近，则
$$
 \boxed{\quad T_0=(U_0\vee V)',\quad N(U_1,U_0;V)<\infty
                  \quad\Longrightarrow\quad T_1=(U_1\vee V)'.\quad}   \tag{3}
$$
这是 (1) 取 $X=V$。例如 $U_i$ 是[一阶变分 (6)](pressure.md)同一零面上的剖面楔，改动紧支且有平直外罩，$V$ 是另侧外罩中的剖面楔。则后一个前提自动成立。剖面楔按[剖面位移][profile]与普通楔酉等价，故有内部逼近和循环真空。真实 $T_i$ 只要含一枚小菱形即有循环性。

另可连续使用 (3) 两次。若 $U_1\subset U_0$、$V_1\subset V_0$，
$T_{00}\subset T_{10}\subset T_{11}$，每份均有
$$
       T_{ij}\vee V_j=U_i',\qquad T_{ij}\vee U_i=V_j',
$$
并有上述循环性和内部逼近，且 $N(U_1,U_0;V_0),N(V_1,V_0;U_0)$ 有限，则只要 $T_{00}=(U_0\vee V_0)'$ 就得 $T_{11}=(U_1\vee V_1)'$。第二步用测试缩小的单调性。这里 $T_{ij}\vee V_j=U_i'$ 等只要求把一整个外区接回管内生成对面的单楔，不要求共同边界上另有一个可读代数。

**未决**　具体应用还要给出起始管的对偶。无界等宽带不能直接套用有限片加厚的分裂。两边大幅同向弯折时也未必能从一条较窄平带单向扩张到目标。

[strict]: ../../20261212-ising-12-scale-flow/cone/wedge.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
