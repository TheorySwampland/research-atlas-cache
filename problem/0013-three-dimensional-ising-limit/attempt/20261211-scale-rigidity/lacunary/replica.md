# 用单位根把磁荷的奇阶系数放进一枚实齐次多项式

设 $X$ 是固定探针方差一的实际磁切线，$K_X(r)$ 是其互异点二点密度。下文在平面迹上操作，平面坐标为 $z\in\mathbb R^2$，法向高度为 $T$，$X_T(f)$ 是迹与实紧支光滑面窗的配对。取一枚预置非负光滑紧支面概率窗 $\phi$，记
$$
    V_X=E X_0(\phi)^2,\qquad
    k_X(T)=E X_0(\phi)X_T(\phi)\sim K_X(T)\quad(T\to\infty).
$$
$X$ 也允许乘固定正常数。用[主端多盒式 (1)–(3)](../response/addition.md)、[单面磁荷 (2)、(4)][plane]和[单面重建][single]的候选输入。平面版的短对碰撞在[单面磁荷 (4)][plane]以一枚与其它源分离的点办理，不在平面上使用体积积分的平方自平均。这里及下文沿用原模型的最近邻性，副本之间相互独立。

## 读数

取奇整数 $m\ge3$ 和 $\omega=e^{2\pi i/m}$。取 $m$ 份独立同律的场 $X^{(j)}$，从零编号。对实窗 $f$ 定义平面上的实值读数
$$
    U_T(f)=\sum_{j=0}^{m-1}\omega^j X^{(j)}_T(f),\qquad
    F_T(f)=\Re\, U_T(f)^m .
$$
选两个非零非负光滑紧支面窗 $f,g$，两个实数 $a,b$。令
$$
 \begin{aligned}
       F_T &=aF_T(f)+bF_T(g),\\
       A_X(T)&=E[F_0 F_T],\qquad
       D_X(T)=\frac{A_X(T)}{k_X(T)V_X^{m-1}}\quad (T>0).            \tag{1}
 \end{aligned}
$$
$A_X(T)=\|\exp(-T H/2)F_0\|_2^2$，$H$ 为 $m$ 份面转移的正生成元之和。故 $A_X(T)\ge0$ 且关于 $T$ 完全单调。此处只沿法向分开，$F_0$ 沿整条曲线不改。$D_X$ 不随场的正单位改变。

记 $L_X(f)=\mathcal L_X(e^{X_0(f)})/E e^{X_0(f)}$，$\mathcal L_X X_0(f)=\int f$，并置 $B_{m,X}(f)=\left.\partial_t^m L_X(tf)\right|_{t=0}$。定义 $\ell_X=aB_{m,X}(f)+bB_{m,X}(g)$。在上述输入下，有统一的 $\eta>0$ 使每一固定读数满足
$$
 \begin{aligned}
       D_X(T)&=m\,\ell_X^2/V_X^{m-1}+O(T^{-\eta}),\\
       \ell_X=0\quad &\Longrightarrow\quad D_X(T)=O(T^{-2\eta}).
                                                                  \tag{2}
 \end{aligned}
$$
第二行用两端的首项均为零。由此，若固定单位下的不同实际切线 $X,Y$ 存在，则可选同一个 $(m,f,g,a,b)$ 使
$$
              \lim_{T\to\infty}D_X(T)>0,\qquad
                           D_Y(T)=O(T^{-2\eta}).                    \tag{3}
$$
亦可改选读数将两条切线交换。这里没有对两场二点核之比的附加假设，且不需要先取得任何尺度协变切线。

## 精确删去低阶

置 $M_f(t)=E e^{tX_0(f)}$ 和
$$
          W_{m,T}(f)=m![t^m]\frac{\exp(t X_T(f))}{M_f(t)} .
$$
这是由单面边际定标的 Appell 多项式。因翻号对称使 $\log M_f$ 只含偶次幂，而 $\sum_{j=0}^{m-1}\omega^{jl}$ 只在 $m\mid l$ 非零，
$$
         \prod_{j=0}^{m-1} M_f(\omega^j t)=1+O(t^{2m}).
$$
所以给定任何**单独一份副本** $j$ 的全部记录，其余副本积分后恰有
$$
       E[F_T(f)\mid X^{(j)}]= W^{(j)}_{m,T}(f).                    \tag{4}
$$
确实只余 $\exp(\omega^j t X^{(j)}_T(f))/M_f(\omega^j t)$ 的 $m$ 阶系数，且 $\omega^{jm}=1$。这个等式在任意偶对称的单层律上成立，亦适用于每个固定格距。与直接取 $W_m$ 不同，$F$ 的系数不含边际矩。

记 $W_T=aW_{m,T}(f)+bW_{m,T}(g)$。将 $F_T$ 按副本的子集作正交展开。即每份副本的每个幂都写成其均值加中心化量，合并使用相同副本集的项。不同子集之间的跨面配对为零，因至少一份副本只在一面出现且中心化。单副本部分由 (4) 给出。其余每个子集各自有非负反射配对，且
$$
              0\le A_X(T)-m E[W_0 W_T]\le C K_X(T)^3 .             \tag{5}
$$
以下用 $T$ 充分大，常数可依赖固定的多项式。在每份副本内，中心化奇读数间的配对为 $O(K_X(T))$，中心化偶读数间为 $O(K_X(T)^2 T^{-2\eta})$，异奇偶为零。事实上先在格距 $1/s$ 对两端各取物理半宽 $T/5$ 的分隔面，将两端换为各自给定该面的条件均值。两项上确界分别至多 $C d$ 与 $C P$ 乘绝对一次范数，$d\asymp g_{\lfloor sT\rfloor}/g_{\lfloor s\rfloor}$，$P\lesssim d^2T^{-\eta}$，见[多盒式 (1) 与面展开](../response/addition.md)。格上面窗的任一定阶矩由面内二点幂上端 $2\beta<2$ 和 Wick 一致控制，沿切线列可取极限，$d^2\asymp K_X(T)$。每个非零项含奇数份奇读数。至少两份副本时，或有三份以上奇读数，或奇读数旁有至少一份偶读数。这就给出 (5)。

$W$ 的远端磁荷是 $\ell_X$，直接对其生成式施加 $\mathcal L_X$ 即得。在上段两张分隔面上，$W$ 的条件投影等于 $\ell_X$ 乘中心单位磁点的投影加 $O(\sqrt{K_X(T)}\,T^{-\eta})$，按[多盒式 (3)](../response/addition.md)和[平面磁荷 (2)][plane]先在原格写，沿对应列先取格极限。若 $\ell_X=0$，两端首项的格系数都在这一步趋零。因此
$$
 E[W_0 W_T]=K_X(T)\left(\ell_X^2+O(|\ell_X|T^{-\eta}+T^{-2\eta})\right).
$$
$k_X(T)/K_X(T)=1+O(T^{-1})$，由分离核的一阶尺度界。结合 (5)，缩小 $\eta$ 即得 (2)。

## 在一张面上逐阶换单位

这里核对 (3) 所需的[逐阶磁荷识别][point]在面窗上的用法。若对每个奇 $m\ge3$，两侧 $B_{m}$ 均成比例，则两条体场律只能相差正乘数。

对面紧支实窗 $h$ 及远移的面概率窗 $\phi_y$，逐个 $t$ 阶有
$$
    D L_X(th)[\phi_y]
          =1-K_X(|y|)\big(L_X(th)^2+o(1)\big).                   \tag{6}
$$
沿[逐阶磁荷 (2)][point]的商微分证明，余项用[偶块融合 (1)][fuse]，每枚局部标记只按一次二点腿作面积积分，这一步只需 $2\beta<2$。也可在固定物理支撑将所有局部标记直接合成读数。对远窗 $Y=X_0(\phi_y)$，有 $E[Y e^{tX_0(h)}]/M_h(t)=K_X(|y|)(L_X(th)+o(1))$ 逐阶由双缓冲得到。$\mathcal L_X(Y e^{tX_0(h)})/M_h(t)=1+o(K_X(|y|))$ 的非恒定部分只涉及中心化偶读数与 $Y$ 相乘。将这两项分别投到半宽 $|y|/5$ 的分隔面，绝对费用 $O(K_X(|y|)|y|^{-\eta})$ 和 $O(\sqrt{K_X(|y|)})$。外围磁泛函至多再乘 $C/\sqrt{K_X(|y|)}$，故为所需的小量。

从 $B_1(h)=\int h$ 起归纳，所有奇次 $B_m$ 非零。若 $B_{m-2}$ 非零，则 $[t^{m-1}]L_X(th)^2$ 非零，因为对此多项式沿 $\phi_y$ 求导再送远，由 (6) 得 $2[t^{m-2}]L_X(th)$。再用 (6) 给 $B_m$ 非零。若 $B_{3,X}=c B_{3,Y}$，由[平面短对 (4)][plane]在互异的 $x,y$ 取 $B_3(x,x,y)=-2K(|x-y|)$ 的短对极限，得到 $K_X=cK_Y$。因此 $c>0$，且两体场经同一体探针方差归一必有 $c=1$。逐个 $m\ge5$ 用 (6) 和刚证的非零多项式，迫使每个比例常数为一。现在 $L$ 的全部零点 Taylor 系数相同，按[平面短对恢复][plane]得面迹同律，[单面重建][single]得整场同律。

故若两律不同，必有一个 $m$ 的两项多项式线性无关。只在非负窗上测试也线性无关，因对非负窗的任一有限正线性组合成立的多项式恒等式可极化到它们的实张成。取两枚非负非零窗使两行读数可逆，再取 $(a,b)$ 令 $X$ 的读数为一，$Y$ 的为零，得到 (3)。

## 只用原格两层上的非负数

取实格距分母 $s$，第一面在高度零，第二面在 $\lfloor sT\rfloor$。每枚窗用 $s^{-2}$ 乘面格站和，位置除以 $s$，记 (1) 的格上版本为 $D_s(T)$。格胞积分亦可。共同磁单位在分子分母完全抵消。任一固定 $T>0$ 下，沿取得 $X$ 的格列有 $D_s(T)\to D_X(T)$，由[平面迹传递][trace]及 Wick。分母严格正，分子非负由格反射正性。于是 C 等价于下式，对每枚上述固定 $(m,f,g,a,b)$ 都存在 $c_T\ge1$，$\log c_T=o(\log T)$，使沿二幂 $T\to\infty$ 最终有
$$
 \boxed{\qquad
       \limsup_{s\to\infty}D_s(T)
                    \le c_T \liminf_{s\to\infty}D_s(T).
       \qquad}                                                     \tag{7}
$$
C 成立时可取 $c_T=1$。反向由[固定单位与全极限的换算][units]及 (3) 直接得到。分母另用了 $k_X(T)$，因此 (7) 不要求任意两条切线的二点核在无穷远处可比。(7) 的非线性估计仍待证。

若只在一条切线上比较伸缩，令面窗 $f_\lambda(z)=\lambda^{-2} f(z/\lambda)$，将 $g$ 同样伸缩，$A_X^\lambda(T)$ 表用这两枚窗在距离 $\lambda T$ 计算的分子。对于任意固定 $\lambda>1$，若 $X(\lambda\,\cdot)$ 不是 $X$ 的正乘数同律，则 (3) 强制某枚固定读数有 $A_X^\lambda(T)\gtrsim K_X(T)$，$A_X(T)=O(K_X(T)T^{-2\eta})$。这是因为同一场的固定倍率二点比上下有界。只排除这类比较失败，还须另处置不同尺度律切线之间的漂移。

[plane]: ../../20261211-ising-c4-10-replica-coupling/plane/charge.md
[single]: ../../20261211-tangent-uniqueness/fk/single.md
[trace]: ../../20261211-tangent-uniqueness/fk/trace.md
[point]: ../../20261211-ising-kac-fold/extremal/point.md
[fuse]: ../../20261211-tangent-uniqueness/higher/odd-projection.md
[units]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md
