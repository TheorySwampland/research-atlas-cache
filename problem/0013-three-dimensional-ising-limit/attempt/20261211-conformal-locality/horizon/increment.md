# 单段二次余量消失

承接[纵向导数的对角压缩 (1)–(4)](diagonal.md)的同一条实际切线和候选前提。还用到[真空积 (1)](product.md)和[有序横窗同侧对易 (1)](../midpoint/tilt.md)。记 $\omega(T)=\langle\Omega,T\Omega\rangle$，$\mathcal A$ 取对角压缩稿最后一节的实算子类。在固定有界闭段 $I$ 的第 $n$ 级二分上，写
$$
   X_J(A)=E_J A,\qquad
   S_n(A)=\sum_{J\in\mathcal P_n} X_J(A)
             \qquad (A\in\mathcal A).
$$
各 $X_J(A)$ 期望为零，相邻两段共用端点没有额外项。不同段的算子相互对易，真空在这些段上给乘积态。

## 结论

对 $A,B\in\mathcal A$，
$$
 \boxed{\begin{aligned}
   S_n(A)\Omega &\longrightarrow D_I A\Omega,\\
   \sum_{J\in\mathcal P_n}\|X_J(A)X_J(B)\Omega\|^2
                 &\longrightarrow0 .
 \end{aligned}}                                                       \tag{1}
$$
第二行也适用于 $A=B$，此时它消去各段四阶矩的和。只用二阶矩上盖和独立性不能直接得到第二行。

## 矩的一致上盖

首行就是 $S_n(A)\Omega=Q_n A\Omega$ 及对角压缩稿 (1)。令 $C$ 为任一有界中心化的楔算子，允许非自伴。对其用同样的 $X_J,S_n$ 记号，有
$$
  \|X_J(C)\|\le\|C\|,\qquad
  \sum_J\|X_J(C)\Omega\|^2\le\|C\Omega\|^2 .                          \tag{2}
$$
每个固定有限表 $C_1,\ldots,C_k$ 上，
$$
                  |\omega(S_n(C_1)\cdots S_n(C_k))|\le C
                                                                        \tag{3}
$$
一致于 $n$。展开后把同一横段的指标结成一组，各组的真空期望相乘。有单指标组的项为零。其余每组的首末指标用 (2) 的真空范数，首项需取伴随，中间因子付算子范数。对横段求和用 Cauchy，组的划分只有有限种，即得 (3)。

## 模共轭及二次乘积的强收敛

取 $\sigma_t(C)=\Delta^{it} C\Delta^{-it}$，以 $J_W$ 表模共轭。每个 $E_J$ 与 $\sigma_t$ 对易，可直接对真空波用 $P_J$ 与推进对易，再用真空分离性。高斯卷积使同一公式延至 $\sigma_z$。故
$$
 R_n(B)=J_W S_n(\sigma_{-i/2}(B^*))J_W\in\mathcal M',
              \qquad R_n(B)\Omega=S_n(B)\Omega .
$$
后式由 $\Delta^{1/2}S_n(B)^*\Omega=J_W S_n(B)\Omega$。$R_n(B)$ 及其伴随的任一固定阶真空矩均一致有界，因为 $\sigma_{-i/2}(B^*)$ 有界且中心化，可用 (3)。

对固定 $A,B\in\mathcal A$，
$$
                     S_n(A)S_n(B)\Omega\quad\text{强收敛}.           \tag{4}
$$
详证如下。以 $T_n=S_n(A)$，$U_m=R_m(B)$。$T_n\Omega,U_m\Omega$ 已分别强收敛。若 $T$ 是 $T_n$ 的固定次幂，$U$ 是 $U_m,U_m^*$ 的固定单项式，则
$$
    \|T U\Omega\|^2
          =\langle T^*T\Omega,U^*U\Omega\rangle\le C
$$
对 $n,m$ 一致。这里只用 $T$ 与 $U,U^*$ 对易，右侧用各自的 (3)。因此
$$
 \begin{aligned}
   \|T_n(U_n-U_m)\Omega\|^2
     &\le\|(U_n-U_m)\Omega\|\,\|T_n^2(U_n-U_m)\Omega\|=o(1),\\
   \|U_m(T_n-T_m)\Omega\|^2
     &\le\|(T_n-T_m)\Omega\|\,\|U_m^* U_m(T_n-T_m)\Omega\|=o(1).
 \end{aligned}
$$
两项相加给 $T_n U_n\Omega$ 的 Cauchy 性，故得 (4)。这一步没有用不同层的条件期望像相互对易。

## 只留同段

由[真空积的交织](product.md)，不同段 $J\ne L$ 时，$X_J(A) X_L(B)\Omega$ 在两段上各有严格正的纵向动量。确实各因子已中心化，故在各自的 $b>0$ 空间。以阶跃剖面读每段的动量，按[有序横窗稿](../midpoint/tilt.md#转角趋零)的逼近即可允许共用端点。于是 $Q_n$ 消去这些波。相同段的乘积属于 $N_J^+$。因此
$$
 \begin{aligned}
 Q_n S_n(A) S_n(B)\Omega
    &=\sum_{J\in\mathcal P_n}
         \big(X_J(A)X_J(B)-\omega(X_J(A)X_J(B))1\big)\Omega\\
    &=\sum_{J\in\mathcal P_n} P_J^\circ A P_J^\circ B\Omega .
 \end{aligned}                                                        \tag{5}
$$
末式用 $P_J A P_J=X_J(A)P_J$，这是[条件期望 (2)](algebra.md)对 $N_J^+$ 的双模性及 $N_J^+\Omega$ 在 $P_J\mathcal H$ 中稠密的结果。

由 (4) 和 $Q_n$ 的强收敛，(5) 有强极限。由[对角压缩 (2)](diagonal.md)其弱极限为零。所以 (5) 首行各个互相正交的中心化波的范数平方和趋零。又
$$
 \sum_J |\omega(X_J(A)X_J(B))|^2
       \le \sup_J\|P_J^\circ A\Omega\|^2\,\|B\Omega\|^2=o(1).
$$
事实上 $\sup_J\|D_J A\Omega\|\to0$ 由 $Y$ 的绝对连续外变量，差项的平方和由 $Q_n-D_I\to0$ 给出。于是得到 (1)。

## 任一平移连续算子的对角压缩

还有一条不依赖 (4) 的推论。任一按时空平移范数连续的有界 $B$，对角压缩的每个弱聚点均与 $b$ 强对易。确实对任一 $t$，$B_t-B$ 可用平移卷积后纵向导数的积分逼近，由[对角压缩 (2)](diagonal.md)得零，而 $P_J^\circ$ 与 $b$ 强对易。这里没有声称聚点必为标量。
