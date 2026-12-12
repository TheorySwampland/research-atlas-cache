# 两片可以分别平移

本端 ising-03，Lacia。2026-12-12 UTC。采用[第四片 (1)–(3)](fourth.md)的两条实际磁切线 $X,Y$、增广网和全部候选前提。另用 08 [应力实现 (1)–(4)](../../20261211-ising-c4-08-even-spectrum/operator.md)、[局域推进荷 (5)](../../20261211-ising-c4-08-even-spectrum/ward/charge.md)、07 [平移荷 (3)](../../20261211-ising-c4-07-radial-comparison/commutator/charge.md)、t16x [远距分解 (4)](../../20261211-ising-kac-fold/modular/decay.md)。沿用 07 处理单条切线时的平移荷规范。应力的平移系数为一。

## 前提和结论

设 $L=U P_X$。$P_i$ 为网 $i=X,Y$ 中全体应力多项式真空向量闭张成的正交投影，$U$ 将这两个空间保真空酉对应，交织 Poincaré 群及全部实时间应力测试的闭包在各自子空间上的限制。$X=Y$ 时可取 $U=1$。投影约化闭包，按 ising-trace [楔压缩](../../20261212-ising-trace-ward/projection.md#单条切线上的压缩)及[定向稿](../../20261212-ising-trace-ward/orientation.md)同样的论证，此处直接用全应力作子网。各楔中应力测试的极截断生成 $\mathcal T_i(W)$，该代数在 $P_i\mathcal H_i$ 上的限制忠实，模共轭是原楔模共轭的限制。各楔有正规保单位完全正提升 $E$ 及反向 $\widehat E$，满足
$$
  E(F)\in\mathcal T_Y(W),\qquad
    E(F)U v=U P_X F v\qquad(v\in P_X\mathcal H_X).
                                                                    \tag{1}
$$
实际上在投影子空间上，$P_X F P_X$ 与小楔的模共轭像对易，故属于其代数。经 $U$ 搬运再用忠实表示唯一提升即得。$E$ 对共同平移协变，可用局部真空向量唯一性检查。

记 $\alpha_p$ 为空间平移。对于任意两枚有界零时圆盘上的 $A,B$，可分别平移到正距，按前稿将 $E(\alpha_p A\,\alpha_q B)$ 视为相应的两个稍大圆盘代数的空间张量积元素。则
$$
 \boxed{\qquad
     \Phi(A\otimes B)=
        (\alpha_{-p}\otimes\alpha_{-q})E(\alpha_p A\,\alpha_q B)
          \quad\text{与允许的位置 }p,q\text{ 无关}.
       \qquad}                                                       \tag{2}
$$
该式中 $E$ 后省去乘法同构的逆映射。于是 $\Phi$ 在任意固定两个输入圆盘的空间张量积上为正规保单位完全正映射，输出可在各自任意略大圆盘的张量积中读取。不同选择相容。两份圆盘在搬回后可以重叠，仍取两个独立副本。$\Phi$ 与两份独立空间平移交织，且
$$
 \boxed{\quad
        \Phi(A\otimes1)=E(A)\otimes1,\qquad
        \Phi(1\otimes B)=1\otimes E(B),\qquad
        (\omega_Y\otimes\omega_Y)\Phi=\omega_X\otimes\omega_X .
       \quad}                                                       \tag{3}
$$
(3) 保留的是真实真空边际。下面不要求应力测试本质自伴。

## 一个盘内用局部荷实现空间导数

用 $D$ 表时间能量，$\mathcal D_\infty=\cap_m\operatorname{Dom}(1+D)^m$。在同心嵌套的两个盘内，内盘闭包紧含于外盘。给定一个空间方向，记 $P$ 为该方向动量，平移取 $e^{irP}$。存在一个光滑实应力窗的闭包 $Q$，从属于外盘代数，使对内盘任意有界算子 $F$，有
$$
     \langle Q\xi,F\zeta\rangle-\langle F^*\xi,Q\zeta\rangle
        =\langle P\xi,F\zeta\rangle-\langle F^*\xi,P\zeta\rangle,
                         \qquad \xi,\zeta\in\mathcal D_\infty .      \tag{4}
$$
同一窗适用于两条切线。先取内部定位有余量且经 Poincaré 小群卷积的 $F$。按 08 推进荷 (5)，将容纳两盘的右楔作一次小的时间平移，再将原式与移动式相减。两份推进生成元相减为该方向动量的非零常数倍，时间原点不同的两份流相减为同一倍数的平移流。空间截断取在内盘附近为一，连同薄时间窗放在外盘内。两式可用同一时间窗，因为时间窗之差有紧支原函数，由守恒转到空间截断的梯度处后与内盘严格类空。沿用 07 平移荷 (3) 的做法，那里沿零方向位移，此处沿时间位移。由此对共同对楔内小片的自伴 $C$，自伴 $F$ 满足
$$
       \langle C\Omega, P F\Omega\rangle
           =\langle Q\Omega,F C\Omega\rangle-
                                \langle F C\Omega,Q\Omega\rangle .
$$
$C$ 还可作保持定位的平移光滑化。这正是 $[Q,F]\Omega=[P,F]\Omega$ 的测试式。因为 $C$ 与 $F,Q$ 对易，对面小片真空循环即得向量等式，复线性延至普通光滑 $F$。再将等式右乘对面小片平滑算子，$[P,F]$ 是有界局域导数，与对面小片对易，故等式在其真空列上成立。这些向量对任意固定能量图范数稠密。具体先在稍小片作普通 Hilbert 逼近，再用固定紧时间卷积升级到所要图，最后让时间卷积趋于恒等。由应力 (1) 的能量图界传到 $\mathcal D_\infty$。

一般 $F$ 可在稍大内盘作趋于恒等的群卷积，平移荷预留更大余量。同一 (4) 左右按强星收敛取极限，因为无界算子只落在两枚固定测试上。若 $F$ 平移光滑，则它保持 $\mathcal D_\infty$，等式给出有界的普通交换子。$Q$ 按此域取闭包，故 $F$ 保持 $\operatorname{Dom}Q$ 并在该域上仍有此交换子。

## 通过压缩及张量积切片

先对两枚严格分离的盘，在两侧各选几层仍分离的稍大盘。取平移光滑的 $A,B$，$Q$ 仅围住第一片及其稍大输出片。写 $Z=E(AB)$。因共同平移协变，$Z$ 平移光滑，保持 $\mathcal D_\infty$。用 (1)，$Q_i$ 保持各投影子空间，故
$$
 \begin{aligned}
    [Q_Y,Z]\Omega_Y
      &= U P_X [Q_X,AB]\Omega_X\\
      &= U P_X [P_X^{\rm sp},A] B\Omega_X
       = E([P_X^{\rm sp},A]B)\Omega_Y .
 \end{aligned}
$$
$P_X^{\rm sp}$ 仅指空间动量。第一行的第二项用 $Q_Y\Omega_Y=UQ_X\Omega_X$。上式仍可右乘共同对面小片的平滑算子，再用图稠密性。因而
$$
           [Q_Y,Z]=E([P_X^{\rm sp},A]B)=:Z_1
                           \quad\text{在 }\operatorname{Dom}Q_Y .
                                                                    \tag{5}
$$
在这一步只用 $Z$ 的共同平移光滑性，尚未使用分别平移。

以下在 $Y$ 侧省略下标。取 $Q$ 的右左谱投影 $R_n=\mathbf1_{|Q|\le n}$、$L_m=\mathbf1_{|Q^*|\le m}$。由 (5) 得到有界算子恒等式
$$
           (L_m Q)Z R_n-L_m Z(Q R_n)=L_m Z_1 R_n .
$$
$L_m Q$ 用有界延拓。这四个截断均在第一份略大盘内。依前稿 (1) 和中间因子，乘法从两份略大盘代数的空间张量积到并代数是忠实正规同构。搬运该式，再对第二因子任取正规泛函切片，最后令 $m,n\to\infty$。以 $\xi,\zeta\in\mathcal D_\infty$ 测试时，首项用 $Q^* L_m\xi\to Q^*\xi=Q\xi$，次项用 $Q R_n\zeta\to Q\zeta$。切片后的 $Z$ 在第一枚内盘，故可用 (4)。这样得到第一因子空间动量对 $Z$ 的弱交换子就是 $Z_1$。此论证不需要张量积同构保持物理能量图。

小段空间平移下，初始盘、输出片和荷窗可固定。令第一枚输入变成 $A(r)=\alpha_{r}A$，另一枚不变。$Z(r)$ 的范数导数为 $i Z_1(r)$。逐正规切片再用光滑向量测试，得
$$
                    (\alpha_{-r}\otimes1)Z(r)=Z(0)
$$
在该段成立，因为配对的两项导数抵消。第二份同理。一般有界输入由小群光滑逼近、正规性与预留余量取得相同结论。涉及不同输出片时，乘法的逆同构在共同较小片上相容。两圆盘相互保持正距的位置空间路径连通，因为相对位移只需避开平面上一枚闭盘。沿路径以有限个小段衔接即得 (2)。换用包住原片的更大盘时，可先把两枚中心移到相距足够远，再用同一提升，故大小和位置的选择均相容。

## 乘积真空

(3) 前两式由单片定位得出。最后一式让两片中心间距趋于无穷。物理真空下 $\omega_Y(E(\alpha_p A\,\alpha_q B))=\omega_X(\alpha_p A\,\alpha_q B)$。两边的联合态在相应两盘的空间张量积上趋于乘积真空，收敛对单位球一致。这是 t16x 远距稿 (4) 后的态范数界，令一盘落在另一盘的远外部即可。由 (2)，左边搬回后测的是固定的 $\Phi(A\otimes B)$。取极限得 (3)，再用正规性延至整个张量积。
