# 有理二维切片上的任意 Weil 次数

本节把[二次域方法](weil.md)扩展到任意有理二维切片。主要问题是三次端点，直接取域范数只给 $2/3$ 次幂。这里先用截面数排除混合交型的某些零方向，再用曲面伴随和有理平面的整格间距。结果将用于[奇异终点](terminal.md)。此处的终点指继续收缩没有非零有理 nef 边界类，不指 terminal 奇点。

## 设定与结论

取[可达终点](core.md) $\pi:X\to Z$，假设 $c\ne0$ 且 $\rho(Z)\ge2$。在 $N^1(Z)$ 选一个有理二维平面，内有 ample 整类 $A$，另取一个整类 $J$ 完成平面基。记
$$
 F(D)=D^3,\qquad c(D)=c_2(X)\pi^*D .
$$
拉回后常省略 $\pi^*$。每个 Weil 素除子 $P\subset Z$ 用 $X$ 上的严格变换计算交数，特别记 $m_P=A^2P$，是正整数。

平面内 nef 锥的任一边界射线可取代表 $B=\pm J+\alpha A$。则 $\alpha$ 为二次或三次无理数，且是坏逼近数。在此射线内侧存在一列 ample Cartier 整类
$$
 D_i=t_iB+s_i A,\quad t_i\to\infty,\quad
 t_i s_i\asymp 1,\quad 1<t_{i+1}/t_i\le C                    \tag{1}
$$
满足
$$
 D_i^3\asymp c(D_i)\asymp t_i,\qquad
 \boxed{\quad l_Z(D_i)=\min_P D_i^2P\gtrsim t_i.\quad}                                \tag{2}
$$
所有常数可依赖给定终点和平面。整个论证不需要 $Z$ 为 $\mathbf Q$-factorial。

## 逼近与双侧间隙

因终点的非零 nef 边界没有有理点且边界立方全为零，$F$ 在平面上的二元三次式非零，端点是无理单根，故 $B^2 A>0$。$c(B)>0$，因为限制到平面的有理非负泛函在 $A$ 上正。对每条整曲线 $\gamma\subset Z$，$A\gamma>0$ 也给 $B\gamma>0$。这些事实都只需平面内的无理性。

于是[外侧消没和双侧间隙](core.md#外侧消没)适用。具体说，在固定一张 $X$ 上的很 ample 光滑曲面后，$B$ 的限制 nef-big，零曲线全是 $\pi$ 收缩曲线。故邻近平面类在该面上的限制仍 nef-big。对于近边界的整类 $D=q(\pm J)+aA$，内侧有 $c(D)\le 10F(D)+36$，外侧由 $B^2D<0$ 和 $H^2(X,D)=0$ 得 $c(D)\le-2F(D)$。因此 $|\alpha-a/q|\gtrsim q^{-2}$，不需假定某类三次无理数的部分商行为。

取内侧逐个连分数收敛分数，坏逼近性给部分商有界、相邻同侧分母比有界，且 $s_i\asymp t_i^{-1}$。取这些格点作 $D_i$，由 $B^2 A>0$ 直接展开得 (1) 和 (2) 的第一部分。

用固定一般光滑 $S\in|k\pi^* A|$，$k$ 充分大。由 $B|_S$ nef-big 及零曲线条件，$(B-\eta A)|_S$ 仍 nef，某 $\eta>0$ 固定。故如 [Weil 次数论证](weil.md#五二次域格点与统一下界) 得
$$
 ABP\ge\eta m_P,\qquad
 D_i^2P\ \gtrsim\ t_i^2 B^2P + m_P .                        \tag{3}
$$
另由 $A$ ample，$A^2P,AJP,J^2P$ 的绝对值均为 $O(m_P)$。可将 $J$ 写成固定的两个 nef 类之差，且二者均在 nef 次序下被固定倍数的 $A$ 控制。

[Weil 零交数定理](weil.md#结论)及 $B\gamma>0$ 表明 $B^2P=0$ 时 $P$ 为 $\mathbf Q$-Cartier。任何非零有效 $\mathbf Q$-Cartier 类都 ample，因为从 $A$ 向它的方向走一直 big，不能在有限处遇到 nef 边界。故 $B^2P>0$。若 $\alpha$ 为二次无理数，取域范数立即有 $B^2P\gtrsim 1/m_P$，由 (3) 得 $l_Z(D_i)\gtrsim t_i$。下文只需处理三次情形。这时 $B^2P$ 是非零整二次式在三次无理数的值，非零性根本无需上述 Weil 零交数定理。两个其它共轭值的大小为 $O(m_P)$，清去固定分母得到
$$
 B^2P\gtrsim m_P^{-2}.                                      \tag{4}
$$

## 三次情形的混合交型

在整个 $V_X=N^1(X)_{\mathbf R}$ 上置
$$
 \beta(U,V)=BUV,\qquad K=\ker\beta,\qquad k_0=\dim K .
$$
型 $\beta$ 有至多一个正方向，因为 $B$ nef。$\langle B,A\rangle$ 为双曲平面，取正交补中 $K$ 的补空间 $V_-$，其上 $\beta$ 负定。将任一类唯一写成
$$
 D=\tau B+aA+u+v,\qquad u\in K,\quad v\in V_- .
$$
声称
$$
 \boxed{A^2 K=0.}                                           \tag{5}
$$

先说明一个消没的有界误差。固定 $M>1$。对整类 $D$，若
$$
 \tau\to+\infty,\quad |a|\le1,\quad \|u\|\le M,\quad
 \|v\|\le\delta
$$
且 $\delta>0$ 充分小，则
$$
 h^2(X,D)=O_M(1).                                           \tag{6}
$$
这里及下文取固定的任意欧氏范数。可将 $S$ 取得一般，使其上的 $\pi$ 收缩曲线只有支配奇异曲线的例外除子在一般点上的纤维分支。确实，底上须避开的坏点为有限集，几何泛纤维的分支可先经有限扩域分开，再用平坦性将交数带到一般闭点。对 $u\in K$ 及这样的例外除子 $E$，$BuE=0$ 且 $B$ 在像曲线上正，故 $u$ 在每一上述纤维分支上次数为零。这里同一整除子的几何泛分支共轭，次数相等。$S$ 上这类曲线仅有有限条。取 $\delta$ 小，使 $v$ 在每条上的交数绝对值小于一，故由 $D$ 整知 $D$ 在每条上的交数都是零。

当 $\tau$ 充分大，$D|_S$ 于是 nef-big，仍用实 Kodaira 分解只检查有限条曲线。沿 $S$ 作下降，因 $S$ 自身 nef，得
$$
 h^1(X,-D)\le h^1(X,-D-jS)\quad(j\ge0).
$$
右侧在 $j\to\infty$ 时的上界可取为只依赖 $M$ 的常数。事实上 $D$ 模从 $Z$ 拉回的线丛只有有限种可能，因为平面是有理的，$\operatorname{Pic}(X)$ 有限生成，且横向坐标有界。写 $\mathcal O_X(-D)=L\otimes\pi^*L_Z$，$L$ 属于一个固定有限集合。用 Leray，右侧至多是
$$
 h^1(Z,\pi_*L\otimes L_Z(-jkA))+
 h^0(Z,R^1\pi_*L\otimes L_Z(-jkA)).
$$
对固定的 $D$ 让 $j$ 充分大。第二项至多是 $R^1\pi_*L$ 的最大零维子层的长度，因为除去它后一般负大扭转无截面。第一项由自反壳的对应一阶上同调和商层的零阶上同调控制。后者同样由商层最大零维子层的长度控制。自反壳本身的负大扭转 $H^1$ 消失，因为在 Gorenstein 三维簇上自反层局部深度至少为 $\min(2,\dim\mathcal O_z)$，二次及更高局部 Ext 到典范层消失，再用 Serre 对偶、局部到整体 Ext 及正大扭转消没。这里 $j$ 可以依赖 $D$，上述长度不依赖 $L_Z$。用 $K_X$ 平凡得 (6)。

## 格点盒与截面矛盾

若 (5) 不成立，则 $k_0\ge1$。先取小的固定 $\delta>0$，再固定充分大的 $M$。对 $T\to\infty$ 考察整格点盒
$$
 |\tau|\le T,\qquad |a|\le\delta/T,\qquad
 \|u\|\le M,\qquad\|v\|\le\delta .                            \tag{7}
$$
其中至少有 $\gtrsim_\delta M^{k_0}$ 个格点。事实上把半个盒的平移与基本域比较，平均点数为半盒体积除格余体积，取一个不低于平均数的平移，与其中一个格点作差即得结论。

其中满足 $B^2D=0$ 的格点至多 $O(M^{k_0-1})$，常数与 $T$ 无关。因为 $B^2D=0$ 作为三次无理数的次数至多二的有理多项式关系迫使
$$
 A^2D=AJD=J^2D=0 .
$$
故 $a=\tau=0$，而 $A^2u=-A^2v=O(\delta)$。因 $A^2|_K\ne0$，仅有 $k_0-1$ 个线性方向的尺度可达 $M$，其余有界。用格的最小点距作体积装填即得上界。于是可使 $M$ 大到总能选取 $B^2D\ne0$ 的格点，变号使 $\tau\ge0$。沿 $T\to\infty$ 必有 $\tau\to\infty$，否则有界集内有限个非零 $a$ 无法趋于零。

在 (7) 中，因 $u\in K$、$v$ 与平面 $\beta$ 正交，
$$
 |D^3|=|3\tau^2 a B^2A+
           3\tau(a^2 BA^2+Bv^2)+(aA+u+v)^3|
       \le C\delta\tau+O_M(1).
$$
$C$ 不依赖 $M,\delta$。Riemann–Roch、$c(B)>0$ 与 (6) 给
$$
 h^0(X,D)\ge\chi(X,D)-h^2(X,D)
      \ge c(B)\tau/12-C'\delta\tau-O_M(1).                   \tag{8}
$$

现在取 nef-big 的实测试类 $N=\tau B+(\delta/\tau)A$。有
$$
 N^3\asymp \delta\tau,\qquad
 N^2D\le C''\delta\tau+o_M(\tau).
$$
误差还可直接由展开得 $O_M(\delta)$。在消解后记 $|D|$ 的自由移动部为 $R$，所有测试类仍记同名。由 $N^2R\le N^2D$ 及 Khovanskii–Teissier，
$$
 N^2R,\ NR^2,\ R^3\le C_1\delta\tau
$$
对固定 $M,\delta$ 及充分大的 $\tau$ 成立，$C_1$ 与 $M,\delta$ 无关。

若像维数为三，非退化像的次数至多 $R^3$。若为二，一般纤维至少有一支映到 $Z$ 上的曲线 $\gamma$。坏逼近性给
$$
 B\gamma\gtrsim1/(A\gamma),\quad N\gamma\gtrsim\sqrt{\delta},
$$
因为 $A\gamma\in\mathbf Z_{>0}$ 且 $J\gamma$ 整。因此像次数至多 $C_2\sqrt{\delta}\,\tau$。若像维数为一，一般纤维至少有一支映到 $Z$ 上的素除子 $P$。由 (3)–(4)
$$
 N^2P\gtrsim \tau^2/m_P^2+\delta m_P\gtrsim \delta^{2/3}\tau^{2/3},
$$
故像次数至多 $C_3\delta^{1/3}\tau^{1/3}$。这些一般纤维支的存在都可在消解到 $Z$ 的双有理同构开集检查。非退化像次数至少是 $h^0(X,D)$ 减去像维数。合并三种上界，先使 $\delta$ 充分小，再固定 $M$，最后令 $\tau$ 充分大即与 (8) 矛盾。这证明 (5)。

## 很小的混合次数

记 $m=m_P,\ z=B^2P$。下证
$$
 z\gtrsim m^{-1}.                                            \tag{9}
$$
反设有一列 $P$ 使 $mz\to0$。由 (4) 必有 $m\to\infty$。由 (1) 相邻尺寸比有界，可取 $D_i$ 使 $t_i\asymp\sqrt{m/z}$。则 $D_i^2P=O(m)$。

有固定整数 $k$ 使每个 $kD_i$ 都在 $Z$ 上很 ample。可用[有效无基点及正则性论证](movable-wall.md#一阶算子的独立扭转)，对 $Z$ 本身用 $K_Z\sim0$、klt 和大且 ample 即可。取一般 $S_i\in|k\pi^*D_i|$。$S_i\cap P_X$ 是整曲线，其中 $P_X$ 为 $P$ 的严格变换。事实上 $P_X\to P$ 双有理，它的正维纤维只在有限个点之上，一般截面避开这些点。底上一般截面整，拉回泛约化、无额外分支，在光滑三维簇中又是纯一维完全交。由伴随和算术属非负，
$$
 kD_iP_X^2+k^2D_i^2P\ge-2 .
$$
另由 $A(-)(-)$ 的 Hodge 指标，$AP_X^2\le m^2/A^3$。于是
$$
 BP_X^2\ge -C(m/t_i+m^2/t_i^2)
 \ge -C'(\sqrt{mz}+mz)= -o(1).                             \tag{10}
$$

按上述 $\beta$ 分解写 $P_X=\tau B+aA+u+v$。则
$$
 a=z/B^2A,\qquad \tau=(ABP-aBA^2)/B^2A=O(m).
$$
由 (10) 及负定性，
$$
 -Bv^2\le 2\tau a B^2A+a^2 BA^2+o(1)=o(1).
$$
故 $v=o(1)$。定义三个交数的向量
$$
 w_U=(A^2U,AJU,J^2U).
$$
对 $u\in K$，由 (5) 及 $BAu=B^2u=0$ 有 $w_u=0$。从而
$$
 w_{P_X}=\tau w_B+a w_A+o(1).                               \tag{11}
$$
注意 $\langle w_B,w_A\rangle=\langle w_J,w_A\rangle$ 是固定有理平面。两向量独立，因为前两个坐标给出的行列式是 $A(-)(-)$ 在 $\langle J,A\rangle$ 上的非退化 Hodge 行列式。$w_{P_X}$ 为整向量，代入平面的一条非零整法方程得一个趋于零的整数，所以最终在平面内。于是
$$
 w_{P_X}=x w_A+y w_J,\qquad |x|+|y|=O(m),
$$
且 $x,y$ 的分母被上述行列式统一消去。由 $B=\pm J+\alpha A$、$B^3=0$ 及坏逼近性，
$$
 z=B^2(xA+yJ)=(B^2A)(x\mp\alpha y)\gtrsim m^{-1},
$$
与 $mz\to0$ 矛盾。这就证明 (9)。

由 (3) 与 (9)，$D_i^2P\gtrsim t_i^2/m+m\gtrsim t_i$，得到 (2)。这个论证最终只用到二元端点的坏逼近性和整格的离散性，没有把非 Cartier 的 Weil 类当作 Cartier 格点。
