# 沿实际收缩拉回的属界

取实际 crepant 双有理态射 $\pi:X\to Z$，其中 $X$ 为[题定三维簇](../../../problem.md)，$Z$ 为正规射影 Gorenstein canonical 三维簇，$K_Z\sim0$。取 $Z$ 上的 ample 整 Cartier 类 $D$，写
$$
 H=\pi^*D,\qquad d=H^3,\qquad l=\min_{P\subset Z\ \text{素 Weil 除子}}D^2P .
$$
允许收缩除子，所以不能在 $X$ 上对全部素除子取最小值。由 Riemann–Roch，$1\le l\le d$。

## 结论

存在绝对常数 $K_*>0$，对 $X$ 上纯一维闭子概形 $C$，只要它的每一条不可约分支都不包含在 $\pi$ 的例外集中，且 $q=H[C]\le l$，就有
$$
 -\chi(\mathcal O_C)\le K_* q^{3/2}/\sqrt l .                \tag{1}
$$
证明只需 [Frobenius 支撑](support.md)的秩一系数层情形。下面单独展开，特别说明沿例外除子的极点为什么不需要估阶。取 $\pi$ 为恒等时，这也是[光滑属界](support.md#定理-1)在小次数部分的简证。

## 展布与一阶算子

有一个绝对整数 $m_0$ 使 $m_0D$ 很 ample。由 [Fujino 有效无基点定理](https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf#page=1) 对 $K_Z\sim0$ 的 klt 三维簇取一个自由倍数，所得映射有限，再由[正则性及有限代数生成](movable-wall.md#一阶算子的独立扭转)取其四倍。令 $h=3m_0$，$K_*=2\sqrt{h+1}$。拉回射影空间上 $\Omega^2(3)$ 的截面，使用 $\Omega_X^2\simeq T_X$，得到 $T_X(hH)$ 的全局截面，在 $\pi$ 同构的开集上生成。又 $H^1(X,hH)=0$。如[一阶算子的提升](movable-wall.md#一阶算子的独立扭转)，这些截面可作从任意线丛到其 $hH$ 扭转的一阶微分算子的主符号。只在非例外素除子一般点要求符号横截。

对固定数据作展布，缩小底使 $X$ 光滑，$Z$ 几何正规，$K_X$ 的给定平凡化、上述嵌入、同构开集及 $H^1(X,hH)=0$ 保留，$C$ 仍纯且每条分支都遇到该同构开集。后者由例外集与 $C$ 的交维数至多为零及半连续性可得。可取同构开集使其在 $Z$ 中的余集余维至少二，并在展布中保持此条件。按 [Chow 参数空间的证明](chern.md#大特征上的准备)在 $Z$ 用 $m_0D$ 作嵌入，得每个充分大素特征纤维上任一非例外素除子都有 $H^2$ 次数至少 $l$。若 $E$ 是例外除子则 $H^2 E=0$。

又 $R^i\pi_*\mathcal O_X=0$ 对 $i>0$ 成立，因为 $Z$ 有有理奇点。展布后可保持这一点，取平坦模型、缩小底以使各直像与基变换相容即可。也可对 $\mathcal O_X$ 的真推前作导出基变换，因源和目标均对参数底平坦且推前在缩底后等于 $\mathcal O_Z$。故在大特征闭纤维上有
$$
 H^2(X,-jH)=0\qquad(j\gg0)                                  \tag{2}
$$
而且关于特征一致。这是 Serre 对偶与 $Z$ 上相对 Serre 消没的推论。

## 小极点

在充分大的素特征 $p$ 上，记 $F$ 为绝对 Frobenius，$J=I_C^{[p]}$ 为 Frobenius 原像理想。置
$$
 x=q/l,\qquad t>2\sqrt{h+1}\sqrt x,\quad
 \theta=\sqrt{x/(h+1)},\quad n=\lfloor p\theta\rfloor,\quad
 k_j=\lfloor pt\rfloor-hj,\quad G_j=\mathcal O_X(-k_j H)
$$
其中 $0\le j\le n$。记 $U=X\setminus C$。对 $H^1(U,G_j)$ 中局部上同调像被 $J$ 消去的类，沿用[自反延拓](birational.md#the-small-pole-bound)，得
$$
 0\longrightarrow G_j\longrightarrow \mathcal V
   \longrightarrow I_Y\longrightarrow0,\qquad I_Y\supset J.
$$
因此 $c_1(\mathcal V)=-k_j H$，$c_2(\mathcal V)=[Y]_1\le p^2[C]$。末式是有效循环的比较，由光滑环境上的平坦 Frobenius 在曲线泛点把长度乘 $p^2$。

先说明数值的严格余量。令 $a=k_j/p$。由 $a\ge t-h\theta-1/p$，对大 $p$ 一致有
$$
 a>3\theta,\qquad
 \theta(a-(l/d)\theta)>x,\qquad
 da^2/4>q .                                                  \tag{3}
$$
最后一式也可由第二式及 $l\theta(a-l\theta/d)\le da^2/4$ 得到。

取固定 ample 整类 $P_0$，用 $A=H+\epsilon P_0$ 的斜率，$\epsilon>0$ 为充分小的有理常数，先固定再展布。由 (3) 的严格余量，
$$
 k_j^2 A H^2/4>p^2 A[C].
$$
因此 $\mathcal V$ 不半稳定。这里用[大特征 Bogomolov 不等式](chern.md#大特征上的准备)，$\Omega_X^1$ 对 $A$ 在特征零半稳定，展布后仍半稳定，故适用 Langer 的结论。只涉及秩二且 $A$ 固定。也可用[固定极化下的判别式误差](birational.md#the-small-pole-bound)，因为此处有 $p^2$ 阶的严格余量。

饱和破坏稳定性的秩一子层映到 $I_Y$ 非零，故为 $\mathcal O_X(-E)$，$E$ 有效。余商为秩一无挠层。斜率和第二 Chern 类给
$$
 A^2 E< k_j A^2H/2,\qquad
 A(E-k_jH/2)^2\ge k_j^2 AH^2/4-p^2 A[C] .
$$
用 Hodge 指标及第一个不等式所定的符号，
$$
 H^2E\le A^2E
 \le p\left(
 a A^2H/2-\sqrt{A^3(a^2 AH^2/4-A[C])}
 \right)<p l\theta.                                        \tag{4}
$$
最后一步先取 $A=H$，括号为 $w(a)=da/2-\sqrt{d(da^2/4-q)}$。它是 $aw-w^2/d=q$ 的小根，(3) 给 $w(a)<l\theta<da/2$。然后利用紧区间上关于 $a$ 的一致余量取充分小的 $\epsilon$。此处 $A^2E\ge H^2E$ 用到两类均 nef，$E$ 有效。

## 只追踪非例外极点

把上述子层除以它在 $\mathcal O_X$ 中的像给出有理分裂。与局部正则分裂作差，得有理局部截面的差表示，极点被 $E$ 控制。若初始局部类在 $C$ 的某个分支泛点非零，则一定有一个实际的非例外极点。否则去掉全部例外除子后这些表示无余维一极点，正则性使它们在余维二处也延拓，从而类在这个分支泛点附近已经为零。

固定这样的极点，按[极点逐次求导](birational.md#pole-growth)用以上全局一阶算子从 $G_j$ 到 $G_{j+1}$。每次作用与乘以局部 $p$ 次幂交换，故局部类仍被 $J$ 消去。由 (4) 和非例外最小次数，所有小表示在该极点阶数均小于 $p\theta$。比较相邻两步的表示时，两组上链在调节正则上链后只差一个全局有理截面，极点受 $2E_j+E_{j+1}$ 控制。由 (3)–(4)，
$$
 H^2(2E_j+E_{j+1})<3p l\theta< k_{j+1}d .
$$
故该全局截面必为零，否则其零除子与 nef 类 $H$ 的平方交负。这个检验容许沿例外除子有任意阶极点。在固定的非例外极点上，因为 $2\theta\le1$，初始阶加 $n$ 仍小于 $p$，横截求导每次必恰升一阶。第 $n$ 步就违反 (4)。因此任何如上可提升的局部类都在 $C$ 的每个分支泛点为零。

最后，
$$
 \mathcal E xt^2_X(\mathcal O_X/J,G_0)
       =F^*\omega_C\otimes G_0
$$
纯一维，由 Cohen–Macaulay 性及平坦 Frobenius 得知。其截面在支撑上同调中由 $J$ 消去，且由 (2) 都可从 $H^1(U,G_0)$ 提升，故全为零。由[一维层的欧拉数公式](support.md#欧拉数下界)，
$$
 0\ge p^3(-\chi(\mathcal O_C))-p^2\lfloor pt\rfloor q.
$$
令 $p\to\infty$，再令 $t$ 下降至阈值即得 (1)。本节没有断言 $H^1(U,G_0)$ 整体消失。

## 相邻极化共用一个点

考虑[切片的序列](slice.md) $D_i$，在 $Z$ 上记 $d_i=D_i^3\asymp t_i$、$l_i=l_Z(D_i)\gtrsim t_i$。取常数 $\delta>0$ 足够小。则有无限多个 $i$，使 $Z$ 上 $D_i$ 次数小于 $\delta t_i^{1/3}$ 的整曲线不覆盖 $Z$。覆盖指存在一个这样的整曲线族，其关联簇到 $Z$ 占优，等价于全部这些曲线的并不包含在可数个真闭集的并中。

确实，由[切片的式 (1)](slice.md#设定与结论) 的相邻尺寸条件，存在固定 $C_0$ 使 $C_0 D_{i+1}-D_i$ nef。将它写成 $B,A$ 的非负组合即可。取 $\delta$ 小，使
$$
 (1+C_0\sup_i(t_{i+1}/t_i)^{1/3})\,\delta t_i^{1/3}
 < (l_i/K_*^2)^{1/3}
$$
对全部充分大的 $i$ 成立。若所有充分大的 $i$ 都有覆盖，取同一个很一般点 $x$，位于 $\pi$ 同构开集，并避开 $X$ 上全部有理曲线的像。每个 $i$ 均可取一条通过 $x$ 的低次整曲线。这是因为可数个 Hilbert 族中有一个占优，像包含开集。记其在 $X$ 上的严格变换为 $E_i$。在 $X$ 上用 (1)，$E_i$ 算术属至多一，且不可能有理，故为光滑椭圆曲线。

若 $E_i\ne E_{i+1}$，二者在 $x$ 相交，其并的欧拉数为负，又没有支撑于例外集内的分支。用 $H=\pi^*D_i$ 测试，次数小于上式右端，与 (1) 矛盾。故最终全部 $E_i$ 是同一条曲线。但 $B$ 对其在 $Z$ 上的像严格正，因此其 $D_i$ 次数至少线性于 $t_i$ 增长，矛盾。

对所得无限子列应用 [Ein–Küchle–Lazarsfeld, Theorem 3.1](https://arxiv.org/pdf/alg-geom/9408003#page=14)，得到
$$
 \varepsilon(D_i;x)\gtrsim t_i^{1/3}
$$
在很一般光滑点成立。曲线条件由刚证明的不覆盖给出，曲面和全空间条件分别用 $l_i\gtrsim t_i$ 和 $d_i\asymp t_i$。这一步在 $Z$ 上进行，未对任意奇异环境调用光滑曲线属界。也不需要控制特殊纤维中可能出现的例外曲线。
