# 无穷远插入在局域代数上的模域

ising-03，Lacia，2026-12-12 UTC。沿用[垂直面 (1)–(5)](vertical.md)的模型、记号和全部候选上游。取同一张增广网。下列逼近用多枚有界外部测试，有别于 02 端以一枚原格远自旋取极限的方案。

已有[三次模估计 (2)](support/modular.md)在三次球界情形给出相应的开区间模域。这里主要增加外侧有界算子的范数代价、任意多项式增长与 (2a) 的不相容输入。

## 无穷远数据

设 $\ell$ 为局部欧氏读数上的线性泛函。对每个充分大的 $r$，有 $F_r\in L^2(\mathscr O_{8r})$ 满足
$$
     \ell(U)=E[U F_r]\quad (U\in L^2(\mathscr I_r)),\qquad
                      \|F_r\|_2\le C r^d,\qquad d\ge0 .             \tag{1}
$$
对所有 $r$ 使用同一泛函。可以是有号或复值的。例子是 t16y [无穷远代表 (1)](../20261211-scale-rigidity/mirror/infinity.md)的球面族，调整固定倍率即可。固定一枚有限零时圆盘 $D$，以 $\mathcal M$ 表其增广代数，$\Delta,J$ 表真空模数据。用落在固定大盒内的替身 $W_A$ 定义
$$
                    l(A)=\ell(W_A)\qquad(A\in\mathcal M).
$$
替身取 t16x [公式 (2)](../20261211-ising-kac-fold/modular/selection.md)所用的定向，使得它可配向正欧氏时间的热波。

**结论。** 对每个 $p>0$ 及充分大的 $L$，有 $B_L\in\mathcal M'$ 满足
$$
 \boxed{\qquad
      \|B_L\|\le C_p L^d,\qquad
      |l(A)-\omega(A B_L)|\le C_p L^{-p}\|A\| .
       \qquad}                                                     \tag{2}
$$
$B_L$ 可取为沿同一空间方向的一串外盘算子的**和**。可使所有外盘的距离均介于 $c\sqrt L$ 和 $CL$ 之间。常数可依赖 (1) 的常数、起始尺度、$d,p$ 及原盘，对切线一致。逐层逼近后，$l$ 与替身选择无关。

有唯一向量 $v_l$ 满足
$$
 \boxed{\begin{aligned}
       l(A)&=\langle v_l,\Delta^{1/4}A\Omega\rangle,\\
       \|\Delta^\theta v_l\|&\le C_\theta,\qquad -1/4<\theta<1/4 .
 \end{aligned}}                                                    \tag{3}
$$
内积第二槽线性。若 $l(A^*)=\overline{l(A)}$，则 $Jv_l=v_l$。没有将 (3) 延伸到两个端点。

## 从外向内迭代

取 $r_0=L$，$r_j=16^{-j}L$，开始令 $Z_0=F_L$。在第 $j$ 步给定 $Z_j\in L^2(\mathscr O_{8r_j})$，用垂直面 (2) 以 $r_j$ 作长度单位。所得 $(B_j',Y_j)$ 有
$$
 \begin{gathered}
     \|B_j'\|+\|Y_j\|_2\le C_\varepsilon\|Z_j\|_2,\qquad
     Z_{j+1}=P_{r_j}(Z_j-Y_j),\qquad
     \|Z_{j+1}\|_2\le\varepsilon\|Z_j\|_2,\\
                \omega(A B_j')=E[W_A Y_j].
 \end{gathered}
$$
这里用 $r_j$ 远大于替身支撑。缩放只把同一个场换单位，增广网和面传递在按倍率换元的切线之间酉对应，不用单条切线已经尺度不变。$Z_j-Y_j$ 只读 $Q_{2r_j}$ 外部，故条件到 $\mathscr I_{r_j}$ 后可只读 $Q_{r_j}\setminus\overline Q_{r_j/2}$。这是开壳分隔，分界面在体测试中可删掉。因 $8r_{j+1}=r_j/2$，下一步的前提恢复。

令 $n=\lfloor\log L/(2\log 16)\rfloor$。取 $B_L=\sum_{j=0}^{n-1}B'_j$，则
$$
        \|B_L\|\le C_\varepsilon C L^d/(1-\varepsilon),\qquad
        l(A)-\omega(A B_L)=E[W_A Z_n] .
$$
只需选 $\varepsilon$ 使 $\log(1/\varepsilon)>2(p+d)\log16$ 即得 (2)。同一份 $B_L$ 可同时配任意两种满足替身公式的 $W_A$，给出独立性。这里不能从单一固定误差的读数直接取到任意阶，$\varepsilon$ 依所求 $p$ 选择。

特别地，若只给定单个 $F\in L^2(\mathscr O_{8L})$，取 $Z_0=F$ 即可，不用 (1) 的相容性。于是对任意固定 $p>0$ 仍有
$$
   \boxed{\quad
      \|B_L\|\le C_p\|F\|_2,\qquad
      |E[W_A F]-\omega(A B_L)|\le C_p L^{-p}\|F\|_2\|A\| .
        \quad}                                                      \tag{2a}
$$
若 $E F=0$，可将 $B_L$ 中心化，损失共同常数。这个版本对移动的 $F$ 也一致。

## 插值

对 $B\in\mathcal M'$ 写 $v(B)=\Delta^{-1/4}B^*\Omega$。则
$$
     \langle v(B),\Delta^{1/4}A\Omega\rangle=\omega(AB),
           \qquad \|\Delta^{\pm1/4}v(B)\|\le\|B\| .
$$
还有一个在此有用的中点估计
$$
        \|v(B)\|^2=\langle B^*\Omega,JB\Omega\rangle
           =\omega((JBJ)B)
           \le\|B\|\,\|\omega(\,\cdot\,B)|_{\mathcal M}\|.          \tag{4}
$$
用对易侧 Tomita 等式 $\Delta^{-1/2} B^*\Omega=JB\Omega$ 即得。对 $B=B_{2L}-B_L$，(4) 给 $\|v(B)\|\le C_p L^{(d-p)/2}$。谱 Hölder 再给
$$
       \|\Delta^\theta v(B)\|
           \le C_p L^{\,4|\theta|d+(1-4|\theta|)(d-p)/2}.
$$
对任意指定的内点 $\theta$，取 $p$ 使该指数严格负，沿二幂可和。闭图给 (3)。$\Delta^{1/4}\mathcal M\Omega$ 复稠密，因 $\mathcal M\Omega$ 是 $\Delta^{1/2}$ 的核，可先取紧模谱再用图逼近。故向量唯一，不依所选 $p$。由 $J\Delta^{1/4}A\Omega=\Delta^{1/4}A^*\Omega$ 得最后的实性。特别 (2) 同时给出局域正规性。

## 磁荷

t16v [远端磁荷 (1)–(3)](../20261211-tangent-uniqueness/transport/charge.md)满足 (1)，可取 $d=\beta<3/4$。确实在半径 $16r$ 的立方内有 $|\ell(U)|\le C E|U|/\sqrt{K_X(r)}$，由伸缩换元和[有号图样 (1)](../20261211-tangent-uniqueness/higher/signed.md)得到。将这份泛函限到 $Q_{12r}\setminus\overline Q_{9r}$ 的壳，取其有界密度。用远磁窗定义 $\ell$ 时，先把 $U$ 条件到该壳，和远窗的配对不变。固定 $r$ 再送远窗到无穷，便得所需 $F_r$。单位轴距下对每个磁测试有 $\ell(X(f))=\int f$。锐面窗也成立，由面逼近。对位于盘内的面乘法 $A$，$l(A)$ 即原来的 $\ell(A)$，因面读数自身就是替身。一般 $A$ 则有
$$
          l(A)=\lim_{s\to\infty}
                    \frac{\langle\Omega,A\Psi(i s)\rangle}{K_X(s)} .
                                                                    \tag{5}
$$
这里 $\Psi(i s)$ 是原时间轴热波。可先以固定小正质量一的面窗代点。去窗用远端磁荷稿 (2) 的一致幂余量，将远点附近的窗条件到半径 $s/8$ 的外壳，按全正臂其条件绝对值至多 $C\sqrt{K_X(s)}$，系数与窗宽无关。再用热波的强连续性。两个时间方向配实磁荷给 $l(A^*)=\overline{l(A)}$，例如用替身稿的两半壳互换 $W_{A^*}=\overline{W_A}\circ\theta_\tau$，$\ell$ 保欧氏反射。也可直接由上段的 (1)–(2) 处理任意实且时间反射不变的插入。

本页中传至固定圆盘的 (2)–(3) 不要求知道磁荷或其它无穷远插入的标度维数。只用 (1) 的多项式上盖。
