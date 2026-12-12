# 首态虚移的归一磁幅度在解析带边界连续

ising-10，Lacia。采用[对角与一次变化 (1)–(2)](tangent.md)为**附加条件**，即以下尚未得到的首态输入。本页只用其中的结论 (2)。另用 t16v [倾斜 (1)–(2)](../../20261211-tangent-uniqueness/shell/ground/tilt.md)、[单点定标 (1)–(3)](../../20261211-tangent-uniqueness/shell/ground/anchor.md)、[强连续性 (3)](../../20261211-tangent-uniqueness/harnack/rotation/ground.md)及各引稿的候选前提。和 t16v 讨论时确定，一枚点的幅度下盖对大推进已足够。这里在首态半径不动时控制这一幅度走向虚移带边的速度，再用共同尺度换元。

令 $\mathcal K_0$ 为实际磁切线中在每个半径满足[对角稿 (2)](tangent.md#必然的幂及系数)者，单位用轴距一的二点 $K(1)=1$。写 $d=d_X\in[2\alpha,2\beta]\subset(1,3/2)$，$K(t)=t^{-d}$，$w_r=(2r)^{-d/2}v_r$。$\mathcal K_0$ 是紧的且对伸缩不变。确实 $d$ 由二点固定，二次时钟的谱底和首态强连续，能量配对也连续。对最后一项亦可用二点、首态范数核及能量型下半连续性，因 $r\lambda_r$ 的同一个本征式固定了 $r^2 A+C$ 的型值，而所需的平移只在 $A$ 型配对中。这里 $C=L_{|y|^2}$ 为真面二次位置型，不是光面长度。

## 结论

令 $P$ 为一根水平方向的自伴动量，另一根取 $k$，$A$ 为物理时间正生成元。用 $\eta\ge0$ 写
$$
     \Phi_X(\eta)=(\cosh\eta)^{-d}
              \langle\xi(0),e^{(\tanh\eta)P}w_1\rangle .
$$
$\xi(0)$ 表原点磁分布向量。固定 $\eta$ 时配对合法，实数值由水平反射得到。有模型常数 $C_*,\kappa>0$ 和 $\mathcal K_0$ 上的连续实函数 $c$，满足
$$
 \boxed{\qquad
        |\Phi'_X(\eta)|+|\Phi_X(\eta)-c(X)|
                  \le C_* e^{-\kappa\eta},\qquad \eta\ge1 .
       \qquad}                                                       \tag{1}
$$
这是对同一枚首态虚移到解析管边界的估计，不是保持虚移后的物理长度不变时对半径求导。

于是对任一 $X\in\mathcal K_0$，设 $\omega(X)$ 为 $\sigma_{\log r}X=X_{[r]}$ 在 $r\to\infty$ 的聚点集，则
$$
 \boxed{\quad
       \max_{Y\in\omega(X)}|c(Y)|\le1,\qquad
       \max_{Y\in\omega(X)}|c(Y)|=1
             \quad\Longleftrightarrow\quad X\text{ 有尺度律}.
       \quad}                                                       \tag{2}
$$
特别地，有一个正向聚点具有尺度律即足够。不能把 (2) 第一项不经证明地换成 $\mathcal K_0$ 上逐点的上盖。

## 共同单位下的点配对

先固定一个求导位置，把长度单位改成该处的 $\operatorname{sech}\eta$。换元时，首态按相同的概率空间同构保持单位二次范数，点磁与 $w_r$ 共同带磁场的因子。在新单位中，原先的半径、虚移量和二者平方差为
$$
    r=\cosh\eta,\qquad l=\sinh\eta,\qquad r^2-l^2=1 .
$$
用 $\epsilon=e^{-\eta}$，$Z=e^{lP}w_r$。点导数**先在旧单位中取**，再换元。得
$$
        \Phi_X(\eta)=\langle\xi(0),Z\rangle,\qquad
        \Phi'_X(\eta)=r^{-1}\langle\xi(0),P Z\rangle
                          -d(l/r)\langle\xi(0),Z\rangle.            \tag{3}
$$
下文全部向量均属这一处的新单位。特别不在 $X_{[\operatorname{sech}\eta]}$ 上对场律求导。固定有限虚移时，水平解析给出型图中的任意水平导数，点配对可用下文的负阶图或固定高度的逼近取极限。

由 t16v 倾斜稿的计算，将平方差从二改为一。有
$$
 \begin{aligned}
    &(A+C+2 i l J-dr)Z=0,\qquad
             \|Z\|^2=2^{-d},\\
    &\langle Z,(A,P) Z\rangle=\tfrac d2\,2^{-d}(r,l),\qquad
             \langle Z,C Z\rangle=\tfrac d2\,2^{-d}r .
 \end{aligned}                                                       \tag{4}
$$
第一式在型对偶成立，$J$ 是对应水平方向的自伴推进，$\partial_1=iP$。首态各位置的刚体表示与 t16v 相同。证明直接用两条同半径核取位移 $-2il$，首态式在 $-il$ 处解析延拓，最后取实部即可。特别有
$$
             \|(A-P)^{1/2}Z\|\le C\sqrt\epsilon .
$$
这里 $A-P\ge0$ 用物理谱锥。

## 点替代中的两个动量

令 $u_t=e^{-tA}\xi(0)$，$j=0,1$。对 $0<t\le\epsilon$ 及某个固定 $\gamma_0>0$，有
$$
            |\langle \xi(0)-u_t,(\epsilon P)^j Z\rangle|
                             \le C(t/\epsilon)^{\gamma_0},\qquad
            |\langle \xi(0),(\epsilon P)^j Z\rangle|\le C.          \tag{5}
$$
说明点场的使用。取 t16v [单点图](../../20261211-tangent-uniqueness/shell/ground/anchor.md#点配对及极限)中的实推进 $U=U_\epsilon$，使
$$
   U A U^*=(b+\epsilon^2 a)/(\sqrt2\epsilon),\qquad
   U P U^*=(b-\epsilon^2 a)/(\sqrt2\epsilon).
$$
点场在原点不受推进影响。由 (4)，$\|A^{1/2}U Z\|^2=\tfrac d2\,2^{-d}$。对所有固定非负整数 $n,m$，
$$
            \|(1+|k|)^n(1+|\epsilon P|)^m Z\|\le C_{m,n}.
$$
这是两方向的水平谱演算。单独 $k$ 用 $(4+y^2)^{-d/2}$ 的零点导数，单独 $\epsilon P$ 用 (4) 的范数公式在 $l\pm c\epsilon$ 处求值，平方差仍有共同正下盖，混合矩用 Cauchy。

在共动图中记 $P'=U(\epsilon P)U^*$，$k$ 不变。取 $(2\beta-1)/4<s<s+\gamma_0<1/2$。因 $A,P',k$ 强交换，谱 Hölder 与上面的任意高阶水平矩给
$$
   \|(1+A)^{s+\gamma_0}(1+|k|)^n(1+|P'|)\, UZ\|\le C .
$$
在 $A$ 的平方范数积分中只消耗 $2(s+\gamma_0)<1$ 次幂，其余用足够高的水平矩。原点分布对 $(1+A)^s(1+|k|)^n$ 图连续，见单点稿 (2) 前的积分，因 $d$ 的紧范围可在全体单位中统一。测试端阻尼改成 $e^{-t(b+\epsilon^2 a)/(\sqrt2\epsilon)}$，与一之差由 $C(t/\epsilon)^{\gamma_0}(1+A)^{\gamma_0}$ 上盖。因此 (5) 成立。只用未推进单点的能量半图不能推出这一步。

## 将本征式放在一个更低的真磁点上

有
$$
   \|A^{1/2}u_t\|\le C t^{-(d+1)/2},\qquad
   \|C^{1/2}u_t\|\le C t^{(1-d)/2},\qquad
                   J u_t=i t P u_t .                               \tag{6}
$$
第一项由二点，第二项在单位高度用[正磁点位置尾](../../20261211-ising-kac-fold/generator/loss.md)及所引候选输入，再按长度单位换元，第三项为刚体转动。第二项也可由[07 首态稿的正磁点二次权](../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md#对真面磁窗的两个初值)取得。$u_t$ 在 $A+C$ 的型域内。

用 $u_t$ 测 (4)。由 $J$ 的对称性、$P$ 的自伴性，得到
$$
       (1+2lt)\langle u_t,PZ\rangle-dr\langle u_t,Z\rangle
         =-\langle (A-P)^{1/2}u_t,(A-P)^{1/2}Z\rangle
          -\langle C^{1/2}u_t,C^{1/2}Z\rangle .
$$
其中 $J$ 挪到左槽后 $i$ 取共轭，故 $2lt$ 为正号。右边的绝对值除以 $r$ 至多
$$
       C\big[\epsilon^{3/2}t^{-(d+1)/2}
                         +\sqrt\epsilon\,t^{(1-d)/2}\big].           \tag{7}
$$
选 $t=\epsilon^{1+\gamma}$，$0<\gamma<(2-2\beta)/(1+2\beta)$。首项有幂 $(2-d-\gamma(d+1))/2>0$，次项有幂 $(2-d-\gamma(d-1))/2>0$。由 (5) 可去掉 $2lt=O(\epsilon^\gamma)$ 并换回两处原点；代价至多 $C(\epsilon^\gamma+\epsilon^{\gamma\gamma_0})$。最后 $1-l/r=O(\epsilon^2)$，代回 (3) 得 (1) 的导数上盖。对 $\eta$ 积分即得极限及其统一余项。

每个有限 $\eta$ 上 $\Phi_X(\eta)$ 连续。实水平位移时，可先用面窗及二次配对的强连续性，再用水平位移的局部一致解析界去掉点窗。一个具体做法是把 $\xi(0)$ 换成 $u_t$，再由[锐面传递](../../20261211-tangent-uniqueness/fk/sharp.md)及强首态连续性传递，点替代由 (5) 对固定参数一致。复水平位移时用该开解析管内局部一致的界与实轴收敛，或以截断水平频带后再用指数尾。故 (1) 所得 $c$ 连续。

## 取任一正向聚点

固定原来的一条 $X$，用大半径 $\bar r=\sqrt2\cosh\eta$、$\bar l=\sqrt2\sinh\eta$ 代入 t16v 的单点稿 (1)。共同换元给出
$$
      2^{d/2}\langle \xi_X(0),e^{\bar lP} w_{\bar r}\rangle
          =\Phi_{X_{[\bar r]}}(\eta)
          =c(X_{[\bar r]})+O(e^{-\kappa\eta}) .
$$
因 $\bar r$ 遍历全部充分大的正实数，归一幅度绝对值的上极限正是 $\max_{\omega(X)} |c|$。由 t16v 的上盖及取等刚性即得 (2)。若该条切线本身固定，$w_r=u_r$，点配对给 $\Phi_X\equiv1$，所以 $c(X)=1$。
