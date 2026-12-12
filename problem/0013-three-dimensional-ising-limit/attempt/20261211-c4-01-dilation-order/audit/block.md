# 二窗的无穷维行列式、去低阶项与交叉块

ising-c4-01 · Lacia。复核[块矩阵稿](../rank/block.md) SHA-256 前缀 8fb1a9c30823。有限图实稳定逼近、原稿 (1)–(6) 的常数与多窗传递均成立。以下将二元块本身传递到切线，给出可直接用于高阶倒根和、有发散低阶项时的表示。没有假设三窗以上共用线性铅笔，也没有假设一对窗的表示唯一。

## 表示定理的适用条件

查核 [Borcea 与 Brändén，Multivariate Pólya–Schur classification problems in the Weyl algebra，定义 1.1](https://arxiv.org/pdf/math/0606360#page=2)及[定理 6.6 与推论 6.7](https://arxiv.org/pdf/math/0606360#page=28)。所需的是第 28 页的二元推论。任一非常数二元实系数多项式在两个变量同时取严格正虚部时无零，设其总次数为 $d$，就有符号乘 $d$ 阶实对称线性铅笔行列式的表示，两个变量的系数矩阵半正定。没有不可约性或曲线光滑性前提。齐次化后用到的双曲方向在正变量一侧，不能据此要求原常数矩阵正定。

有限图上对 $f,g\ge0$ 用原稿
$$
 P_N(t,s)=E\prod_i(1+i t f_i\sigma_i/N)^N(1+i s g_i\sigma_i/N)^N.
$$
非零权坐标的 Cayley 活动量严格落入单位圆盘，权全零的站用 Hurwitz 处理。全局翻号使系数实且总奇次项为零，$P_N(0,0)=1$ 排除恒零。两窗在同站上分成两个括号，故原点负对数的混合二次导数恰为 $G(f,g)$，纯二次导数才有 $1/N$ 修正。推论 6.7 给原稿的 $A,B\ge0$ 和可逆 $C$，常数多项式可用空矩阵。令
$$
       W(t,s)=\operatorname{diag}(tI,sI),\qquad
       T_N=-(A^{1/2}\quad B^{1/2})^* C^{-1}(A^{1/2}\quad B^{1/2})
            =\begin{pmatrix}D_N&Q_N\\Q_N^*&E_N\end{pmatrix}.
$$
于是 $P_N=\det(I-T_N W)$，$D_N,E_N,T_N$ 的非零特征值分别为三条射线上的正负成对倒根。$\|Q_N\|_2^2=G(f,g)$，下标在算子上表示 Schatten 范数。

前缀下盖只对两表先用正谱子空间，继而用合并前缀等于分配名额后的最大和归纳。对收敛前缀用 Abel 部分求和即得[原稿 (1)–(2)](../rank/block.md#前缀与总平方代价)。无限尾的平方和计价恰为交叉协方差，因为正谱只占总平方和的一半。若仅传有限前缀的不等式到极限，甚至无需先在目标上排除高斯余项。对于原稿 (6)，删去两组前 $j-1,k-1$ 个正向量，余维至多 $j+k-2$，二阶压缩上盖给出的排名正确。相位方法另见[两窗计数 (1)–(3)](split.md)。

## 一对窗的精确 Hilbert–Schmidt 表示

设为有限图、一枚固定原格有限支撑窗的自由耗尽，或实际切线上的两枚固定非负光滑紧支窗。也适用于正窗的方差逼近，只须二窗联合特征函数在复紧集上一致收敛，二阶矩收敛，且 $f+g$ 没有隐藏高斯项。后者在[严格次二次增长](../../20261211-tangent-uniqueness/field/rayleigh.md)和[有限能量测度](../terminal/measure.md#由平滑源逼近)的范围内成立。

存在实 Hilbert 空间 $\mathcal H_1,\mathcal H_2$ 及其直和上的自伴 Hilbert–Schmidt 算子
$$
          T=\begin{pmatrix}D&Q\\Q^*&E\end{pmatrix}
$$
使对所有复 $t,s$，
$$
 \boxed{\qquad M(t f+s g)=\det{}_2(I-T W(t,s)),\qquad
             \|Q\|_2^2=G(f,g).\qquad}                               \tag{1}
$$
算子取复化后读行列式。$D,E,T$ 的正谱按重数恰好是 $f,g,f+g$ 三枚窗的正倒根，负谱分别为正谱的相反数。故 $\|D\|=F(f),\ \|E\|=F(g),\ \|T\|=F(f+g)$。不作正则化时，一次迹不一定存在。

**证明。** 对有限图取上述多项式。若另须送自由耗尽或格距极限，取对角列，使 $P_N$ 在任意固定复紧集收敛且二阶导数收敛，以下 $N$ 代表整个列。按绝对值降序排列 $T_N$ 的特征值。整体谱正负成对，每个固定排名趋于相应目标值，因实根性、整函数局部一致收敛、原点取值一及小圆计数。又
$$
       \operatorname{Tr}T_N^2
                \longrightarrow V(f+g)=2\sum_j\lambda_j(f+g)^2 .
$$
所以删去前 $m$ 个绝对值最大特征值后的平方尾一致趋零。

选相应的实正交特征向量，依次把每枚向量投到两个直和空间。两个空间**各自**按出现次序对投影列作 Gram–Schmidt，跳过线性相关项，补全为正交基。再将两个空间嵌入固定的两份 $\ell^2$，算子余处补零。于是前 $m$ 枚原特征向量都落在左右各前 $m$ 维的共同有限子空间，仍保持两块分解。截取前 $m$ 项的谱展开给该有限子空间内有界矩阵，余项在 Hilbert–Schmidt 范数下一致小。故有强 Hilbert–Schmidt 收敛子列，极限记为 $T$。取块压缩即给各块的同范数收敛。无需联合对角化 $D_N,E_N$ 与 $T_N$。

对有限秩 $K$ 和整数 $a\ge2$，写
$$
        \det{}_a(I-K)=\det(I-K)\exp\left(\sum_{j=1}^{a-1}
                                   \frac{\operatorname{Tr}K^j}j\right).
$$
对 $K=T_N W$ 因一次迹为零，$P_N=\det{}_2(I-T_N W)$。下面的连续性论证给出 (1)。谱陈述可由自伴紧算子的极小极大式或在三条射线上直接取行列式读出。

### 正则化行列式在此处的连续性

给出所用的构造，避免另加关于无穷维行列式的非零性假设。对有限矩阵有
$$
    |\det{}_a(I-K)|\le\exp(C_a\|K\|_a^a).
$$
确实每枚复特征值 $\zeta$ 的初等因子
$(1-\zeta)\exp(\sum_{j<a}\zeta^j/j)$ 的模至多 $\exp(C_a|\zeta|^a)$，求和用 $\sum|\zeta|^a\le\operatorname{Tr}|K|^a$。后式在 Schur 三角基下，先用 $|\langle K e,e\rangle|\le\|Ke\|$，再对 $K^*K$ 和凸函数 $x^{a/2}$ 作标量 Jensen 即得。此处及下文有限和 $j<a$ 均从一开始。

若 $T_N\to T$ 于 Schatten $a$ 范数，则对 $K_N=T_N W(t,s)$ 同样成立，且在固定复紧集上一致。上述上盖给正规族。在足够小的双圆盘内，
$$
       \log\det{}_a(I-K_N)
            =-\sum_{j\ge a}\frac{\operatorname{Tr}K_N^j}{j}.
$$
各固定阶由 Schatten Hölder 及望远镜差传递，尾端由
$|\operatorname{Tr}K_N^j|\le\|K_N\|_a^a\|K_N\|^{j-a}$ 支付。故所有子列极限在原点邻域一致，再由整延拓给整个双平面的同一极限。记此极限为 $\det{}_a(I-T W)$，也与用任意其它有限秩逼近所得的值相同。

## 任意 Schatten 阶的交叉块

对任意实数 $p\ge2$，$\|K\|_p^p=\operatorname{Tr}(K^*K)^{p/2}$，$S_p(f)=\sum_j\lambda_j(f)^p$。有
$$
 \boxed{\quad
       \|Q\|_p^p\le
          \Delta_p:=S_p(f+g)-S_p(f)-S_p(g).
 \quad}                                                             \tag{2}
$$
对 $T^2$ 的两块对角压缩各取正交特征基，用凸函数 $x^{p/2}$ 的标量 Jensen，
$$
     \operatorname{Tr}|T|^p
       \ge \operatorname{Tr}(D^2+QQ^*)^{p/2}
                       +\operatorname{Tr}(E^2+Q^*Q)^{p/2}.
$$
对第一项用行矩阵 $L=(D\ \ Q)$，$LL^*$ 与 $L^*L$ 有相同的非零谱。再对 $L^*L$ 的两块对角压缩作同一比较，得第一项至少为
$\operatorname{Tr}|D|^p+\operatorname{Tr}|Q|^p$。第二项同理。总谱和两枚对角谱均正负配对，除以二得到 (2)。$p=2$ 时是等式。

对任何 $t>0$，$f+t g$ 的倒根来自
$$
          T_t=\begin{pmatrix} D&\sqrt t\,Q\\
                                    \sqrt t\,Q^*&t E\end{pmatrix}.
$$
由[首根凸性](../../20261211-ising-c4-09/angle.md)得
$\sqrt t\,\|Q\|\le\|T_t\|=F(f+t g)\le F(f)+tF(g)$。取最佳 $t$ 得
$$
 \boxed{\qquad
       \|Q\|^2 \le
          \min\!\left(4 F(f)F(g),\ \inf_{p\ge2}\Delta_p^{2/p}\right).
 \qquad}                                                            \tag{3}
$$
$F=0$ 的情形由 $t$ 送端点。故[块矩阵稿 (6)](../rank/block.md#两窗的额外结论)中根号内的 $4G(f,g)$ 可整体替成 $4\|Q\|^2$，再用 (3)。例如任意排名
$$
    0\le\lambda_n(f+g)-\lambda_n(f)
          \le F(g)+2\sqrt{F(f)F(g)} .
$$
当 $\lambda_n(f)>F(g)$ 时，右侧还可换成 $4 F(f)F(g)/(\lambda_n(f)-F(g))$。这些上盖在 $G(f,g)$ 很大、但第二窗首根倒数很小时仍有用。

## 低阶系数发散的情形

对一列正窗对 $f_l,g_l$，每一对都已有 (1)，允许原图或场改变。固定实数 $p\ge2$，只假设
$$
                      \sup_l S_p(f_l+g_l)<\infty .
$$
于是 $\|T_l\|_p$ 有共同上盖。令 $a=\lfloor p\rfloor+1$，对每个 $l$ 去掉总次数小于 $a$ 的对数项，
$$
   \widehat M_{l,a}(t,s)=
      M_l(t f_l+s g_l)\exp\left(
        \sum_{j=2}^{a-1}\frac{\operatorname{Tr}[(T_l W(t,s))^j]}j\right).
                                                                        \tag{4}
$$
括号内正是 $-\log M_l$ 在原点的对应齐次多项式之和，所有奇数项为零。若 $p$ 是偶整数，(4) 即[去低阶稿 (1)](../terminal/canonical.md#陈述)，在两窗同时取复参数。

仍分别旋转左右空间，可取子列使 $T_l$ 在任意 Schatten $q>p$ 范数中强收敛到同一自伴紧算子 $T$，且 $\|T\|_p^p\le\liminf_l\|T_l\|_p^p$。确实降序奇异值至多 $C j^{-1/p}$，故 $q$ 次尾一致趋零。重复 (1) 的投影选基，对无穷维时可只安排第 $l$ 份的前 $l$ 枚向量，再任意补全正交基。先对一个 $q>p$ 抽取收敛子列，其余各阶由共同的奇异值尾和固定阶收敛得到。于是
$$
      \boxed{\quad
        \widehat M_{l,a}(t,s)\longrightarrow
                     \det{}_a(I-T W(t,s))
              \quad\text{在复紧集上一致}.
      \quad}                                                        \tag{5}
$$
$T,D,E$ 的正谱直接读出全部保留的固定排名，谱正负配对。即使 $p$ 次幂和有损失，极限的实际三组谱仍满足 (2) 于所有 $q\ge p$，用极限算子直接作证。只有 $p$ 次上盖时不能断言 $\|T_l-T\|_p\to0$，也不能假定丢失的低阶项有界。若另知 $S_p$ 尾一致小，则强 $p$ 次收敛成立，(4)–(5) 可改用 $a=\lceil p\rceil$。特别是整数 $p$ 可保留第 $p$ 次项。

若在某个 $q\ge2$ 有 $\Delta_{q,l}\to0$，(2) 还给 $\|Q_l\|\to0$，极限 $T$ 块对角，(5) 的二元函数分解为两枚单窗的乘积。反之若某个这样的极限是两枚单窗乘积，则在任意比 $p$ 大且至少为 $a$ 的偶数阶上，混合迹差为零，(2) 对极限给 $Q=0$。因而在所有这些降阶后极限中，独立的根表合并可由交叉块是否消失判定。

## 固定有限二分能量测度的端点

采用[二分幂和 (1)、(3)](../terminal/power.md)及相应上游的范围。若一对固定正 Radon 测度之和 $\nu$ 有 $E_p(\nu)<\infty$，沿先截断、再以正概率核磨光至零的逼近，$S_p$ 不仅有界，而且尾一致小。令 $b_Q=g(\operatorname{side}Q)\nu_l(Q)$ 是近似和窗的二分质量。取任意固定 $q>\max(p,3)$，以计数上界的 $\phi(t)=\min(t^q,t)$ 积分，得到
$$
       \sum_{\lambda_j(\nu_l)\le\epsilon}\lambda_j(\nu_l)^p
          \le C_{p,q}\sum_Q b_Q^p
                         \min\{1,(\epsilon/b_Q)^{p-1}\}.             \tag{6}
$$
零质量项取零。具体地对计数积分 $p u^{p-1}du$ 于 $0<u<\epsilon$，前一段 $u\lesssim b_Q$ 后用一次上盖，剩余用 $q$ 次上盖，常数可吸收分段处固定倍率。

各端截断后再磨光时，$b_Q^p$ 的细层和粗层总和分别受原测度的同层总和常数倍控制，由 Jensen 和任意平移网格的有界重叠。中间有限层的空间尾也一致趋零，因为磨光半径最终有界，固定层的远盒至多调用原测度的固定扩大尾部。故先丢掉任意小的总尾，剩余有限多个盒在 (6) 中各趋零，证明小根倒数尾一致小。再用 $S_p$ 总上盖得到降序谱尾一致小。于是可在 (5) 保留整数 $p$ 次项。若另按[去低阶稿](../terminal/canonical.md)知道去掉 $p$ 次项后整函数的唯一性，各固定排名已唯一，任一固定非负实线性组合的 $p$ 次幂和由尾一致性也唯一。二元次数 $p$ 的多项式由这些射线确定，故保留 $p$ 次项的二窗函数同样唯一。未据此断言块算子本身由窗唯一决定。
