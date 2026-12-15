# 六轴键与小球内的两份等权票

本篇从 [t1f5 的固定点抵消](../../20261214-fixed-point-subtraction/ATTEMPT.md)接续，取该端提出的六轴向内预测。这里将条件期望改成只比较两组原始格点磁化的绝对值。排除稀疏偏离所需的是一个数值上界，下面尚未证明它。

## 原格实验

在[题定模型](../../../problem.md)中，写
$$
 P_i(x)=\tfrac12\sigma_x(\sigma_{x+e_i}+\sigma_{x-e_i}),\quad
 E(x)=\tfrac13\sum_iP_i(x),\qquad
 H_N=\tfrac16\sum_{i=1}^3\sum_{\pm}(P_i-E)(\pm N e_i).
$$
各轴都读该处法向键减当地三向均值。给定球内任一有理分片常数表 $p:B_1\to[0,1]$，取整数 $m$，将 $|z|<m$ 的每站恰分给甲、乙之一。在每根平行第一轴的格线上依次累加 $p(z/m)$，累计值的整数部分增加就分给甲，其余给乙。仅用有理长方体分割与球的交，不取几乎处处恒为 $1/2$ 的表。枚举全部这样的表 $p_i$，$i\ge1$。写
$$
 B_{i,m}=\operatorname{sgn}\left(
          \left|\sum_{\text{甲}}\sigma_z\right|-
          \left|\sum_{\text{乙}}\sigma_z\right|\right),\qquad
 A_{N,j}=\left(\sum_{i\ge1}2^{-i}\big(E[H_N B_{i,\lfloor 2^{-j}N\rfloor}]\big)^2\right)^{1/2},\quad j\ge3.
$$
平票或 $m=0$ 时记零。这里的 $E[\cdot]$ 表期望。任何处处正、和为一的固定权重都可以。平方也可用取同一张表的两份独立读数相乘。不需在原格用磁二点、磁指数或方差定标。记 $L_{N,j}=\min(1,A_{N,j+1}/A_{N,j})$，分母为零时定为零。

**候选结论。** 采用下节所列输入，尤其有一枚实际全倍率固定端。则
$$
\boxed{\begin{aligned}
 \mathrm C&\ \Longrightarrow\
              \lim_{j\to\infty}\limsup_{N\to\infty} L_{N,j}=\tfrac1{32},\\
 \neg\mathrm C&\ \Longrightarrow\
              \liminf_{j\to\infty}\limsup_{N\to\infty} L_{N,j}\ge\tfrac18 .
\end{aligned}}                                                     \tag{1}
$$
特别，只要第二行的左边严格小于 $1/8$ 就够。另有一个允许误差累积的版本。令 $D_{N,j}=2^{3j}N^3 A_{N,j}$。若 C 失败，有同一列 $N_l\to\infty$ 使每个固定 $j\ge3$ 的 $D_j=\lim_l D_{N_l,j}$ 存在，且
$$
    \boxed{\qquad
      \sum_{j\ \text{充分大}}\frac1{D_j}<\infty,\qquad
      \lim_{k\to\infty} \frac1{k^3}
                     \sum_{j=k}^{2k}D_j^2=\infty .
    \qquad}                                                        \tag{2}
$$
所以 $\liminf_k k^{-3}\limsup_N\sum_{j=k}^{2k}D_{N,j}^2<\infty$ 也足够。以上不允许把两个极限随意互换。

## 输入与六轴读数

* 用 [固定端选择第 1–2 节](../../20261213-bridge-entropy/work/selection.md)及其上游。若 C 失败，从指定实际固定端 $Q$ 可取一条实际非固定场 $X$，向短距离换单位后收敛到 $Q$。固定端的存在可作假设，或再采用 [t1f5 的经验固定候选](../../20261214-fixed-point-subtraction/ATTEMPT.md)。本篇不要求滑动长段的经验固定。
* 用[两轴守恒 (3)–(4)](../../20261212-ising-trace-ward/axis.md)、[剪切定标 (1)](../../20261212-ising-trace-ward/unit.md)、[球面资料](../../20261211-ising-c4-05/globe/germ.md)、[变动球面强核](../../20261211-ising-c4-05/globe/kernel.md)与[固定端径向传递](../../20261211-conformal-locality/radial/space.md)及其候选前提。固定端用[应力第三级初级性](../../20261213-bridge-entropy/work/radialnull.md#2平面内的插入和应力)、分离核导数和反演协变。一般场只取旋转协变和平移不变。票数传递另用[磁投影的非原子性](../../20261213-bridge-entropy/work/conditionaldensity.md)及[取整估计 (6)](majority.md)。所有引用均保留原来的核验状态。

用 $S$ 表无迹应力、$\Theta$ 表应力迹。在 $X$ 的单位下写
$$
 H=\tfrac16\sum_{i,\pm} S_{ii}(\pm e_i),\qquad
 V_r=E[H\mid\mathcal F_{B_r}],\quad a(r)=\|V_r\|_2,\qquad
 W_r=r^3 E[\Theta(0)\mid\mathcal F_{B_r^c}],\quad w(r)=\|W_r\|_2 .
$$
点插入先换成互离小球的外预测，内、外两份条件代表都可在半径 $r$ 的球面上读取。对 $0<r\le1/8$，由分隔与两轴守恒，
$$
 \langle V_r,W_r\rangle
 =-r^3\left(\tfrac13 b(1)+\int_1^\infty s^2 b(s)\,ds\right),
 \qquad b(s)=\langle\Theta(0)\Theta(se_1)\rangle .
$$
若 $X$ 非固定，括号严格正，故
$$
                   a(r)\ge c_X r^3/w(r).                         \tag{3}
$$
短端选择稿的 (1)–(3)、(5) 与停留估计给 $w(r)\to0$、$\int_0^{1/8}w(r)\,dr/r<\infty$ 及 $w(r/2)/w(r)\to 2^{h-3}$，其中 $h\le3$。半径间也可用 $r^{-3}w(r)$ 非增。因此 $\sum_{j\ge3} w(2^{-j})<\infty$。

## 反向传递的能量

置 $r_j=2^{-j}$，$v_j=V_{r_j}/a(r_j)$，$d_j=a(r_{j+1})/a(r_j)$。由塔式，$d_j v_{j+1}$ 是 $v_j$ 反传一档。反传是球面核的伴随，沿短端在变动二次空间中强核收敛到 $Q$ 的紧正自伴传递 $T=2^{-D}$，$D$ 为径向生成元。可对[固定端选择 (4)](../../20261213-bridge-entropy/work/selection.md)的比值论证反向使用。给出细节。

若某子列 $d_j\to d>0$，再取 $v_j$ 弱趋于 $v$，则
$$
 d=\|Tv\|,\qquad
 v_{j+1}\longrightarrow Tv/d\ \text{强},\qquad
 d_{j+1}\longrightarrow \|T^2v\|/\|Tv\|\ \ge d .
$$
最后一步由 $\|v\|\le1$ 与 Cauchy，取等要求 $\|v\|=1$ 且 $Tv=dv$。因此 $\liminf(d_{j+1}-d_j)\ge0$，在避开零和谱的任一正紧区间内增量有严格正下界。若上下极限不同，二者之间可取这样的区间，充分晚后不能从上向下越过，矛盾。极限若小于 $2^{-h}$，与 (3) 及 $w(r_j)=2^{-(3-h)j+o(j)}$ 冲突。因此
$$
             d_j\longrightarrow 2^{-\ell},\qquad 0<\ell\le h\le3. \tag{4}
$$
这里用球面常数是唯一零能量态及中心化排除 $\ell=0$。每条子列均可再抽到 $v_j,v_{j+1}$ 强收敛到**同一个**单位 $\ell$ 态。该态翻号偶。无需选择简并本征空间中的共同方向。


## 由格点票数看到所有偶态

设 $b_*=1_{B_1}$，$f_i=(2p_i-1)b_*$。在任意场 $Y$ 的单位球内定义
$$
                   C_i(Y)=\operatorname{sgn}(Y(b_*)Y(f_i)).
$$
这是绝对票数差的符号，因为比较平方差时恰得两组的和乘差。分片表与指示窗在 $L^2$ 窗意义下由[行和上界 (2)](order.md)处理，分配甲票按[取整 (6)](majority.md)只有 $O(m^{-1/2})$ 的归一化均方根误差。两个非零窗在任意实际场中均无原子，故符号也传递。

以下仅在固定端 $Q$ 用到一个局部事实。若球面上翻号偶的实二次读数 $v$ 对每个 $C_i(Q)$ 正交，则 $v=0$。

第一步，令 $\mathcal A$ 是由所有有理分片窗 $f$ 的比值 $Q(f)/Q(b_*)$ 生成的资料。对任意有限个这样的窗，所有有理仿射组合的符号都可用一张 $C_i$ 读取，因可将窗口乘一个足够小的正常数。从 $p_i=1$ 得 $E v=0$。以 $v$ 作权，有限个比值的有号联合律在全部有理方向的有理半空间上为零。恒为零的仿射组合只需 $E v=0$。故每个有理方向的投影有号律为零，特征函数连续给联合律为零。于是 $E[v\mid \mathcal A]=0$。

第二步，$|Q(b_*)|$ 自身可由 $\mathcal A$ 恢复。取非零非负有理小盒指示 $g$，紧含于单位球。以 $\Delta$ 为 $Q$ 的磁维数，置 $g_j(x)=2^{3j}g(2^j x)$，$Z_j=2^{-j\Delta}Q(g_j)$。全体 $Z_j$ 同律，$E Z_j^2>0$。由固定端二点核和单盒可积性，$|E Z_j Z_k|\le C2^{-\Delta|j-k|}$。由 GKS 与 Wick，
$$
            0\le\operatorname{Cov}(Z_j^2,Z_k^2)
                              \le2(E Z_jZ_k)^2 .
$$
因此 $n^{-1}\sum_{j=1}^n Z_j^2$ 在二次范数下趋于 $E Z_1^2$，可取几乎处处收敛子列。将每一项再除以 $Q(b_*)^2$，极限给出 $E Z_1^2/Q(b_*)^2$，是 $\mathcal A$ 可测的。于是全部窗值除去一个共同翻号均可恢复。通过分片逼近和球面从内恢复，$\mathcal A$ 含球面的全部翻号偶资料。这证明该事实。这里只在完备性证明中使用 $\Delta$，实际票表不读这个数。

令 $X_{[r]}$ 是 $X$ 按长度 $r$ 换单位后的场，任意正磁定标均可。沿给出 $X$ 的实际列，剪切外预测强传递、固定 $j$ 时球内票数的收敛及分隔给
$$
  N^3 A_{N,j}\longrightarrow
  |l_D|a(r_j)c_j,\qquad
  c_j^2=\sum_i 2^{-i}\big(E[v_j C_i(X_{[r_j]})]\big)^2 .            \tag{5}
$$
$l_D$ 是原格固定剪切单位。具体可在外端每个格点取半径 $N/8$ 的外预测，其 $N^3$ 倍有统一二次上盖，允许逐项传递后再求和。若 $a(r_j)=0$，右端直接定为零。

由 (4)，每条 $j$ 子列可再取子列，使 $v_j,v_{j+1}$ 各在自己的球面单位下强趋同一单位 $v$。与固定内部窗的配对传到极限，可先以有界连续球面柱逼近 $v$，再用球面迹和内部场的联合收敛，最后放开柱和票数。两列 $c_j,c_{j+1}$ 的极限相同，且由局部事实严格正。故 $\liminf c_j>0$ 且 $c_{j+1}/c_j\to1$。由此 (4)、(5) 给 (1) 第二行，(3) 给 (2) 首式。由 Hölder，
$$
      (k+1)^3\le
           \left(\sum_{j=k}^{2k} D_j^2\right)
           \left(\sum_{j=k}^{2k} D_j^{-1}\right)^2 ,
$$
得第二式。

## 固定端的五次首项

若 $X=Q$，把 $H$ 的每个位置经换单位移至 $\pm e_i/r$，插入自带 $r^{-3}$。再作单位球反演，因应力为维数三的初级张量，得因子 $r^6$，法向对角分量不变。球面磁资料在反演下逐点固定。故在单位球面上，$V_r$ 对应
$$
 \frac{r^3}6\sum_{i,\pm}P_1 S_{ii}(\pm r e_i)
       =\frac{r^5}6 P_1\Big(\sum_i\partial_i^2 S_{ii}(0)\Big)
                                   +O_{L^2}(r^7),                 \tag{6}
$$
其中 $P_1$ 在本式仅表单位球面外预测。无迹消零阶，对称消奇阶，余项用带固定外缓冲的四阶导数预测上盖。反演等式可先在分离球面磁窗上用初级变换，再由外预测二次上盖传到全部球面读数。

首项非零。固定端应力二点核给
$$
 \langle S_{ii}(x)S_{33}(0)\rangle
     =C_T |x|^{-6}\left[
        \left(\delta_{i3}-2x_i x_3/|x|^2\right)^2-\tfrac13\right],
       \qquad C_T>0 .
$$
在 $x=t e_3$ 分别取 $\partial_i^2$，三项是 $10,10,28$ 乘 $C_T t^{-8}$。取 $t>2$，若球面代表为零，和与远端的配对也必为零，矛盾。故 $a(r)\sim c_Q r^5$，且单位代表收敛到同一非零态。由前节局部事实和 (5)，得 (1) 首行。这里没有将反演用于非固定 $X$。

## 单个预先给定的混合读数

上面的二份样本也能减到一份。令 $u_i$ 独立均匀分布于 $[1,2]$，一次选定后固定。以 $B_m=\sum_i2^{-i}u_i B_{i,m}$ 代替票数表。对 (2) 的同一条 $N_l$，若 C 失败，则几乎每张这样的权表均使
$$
       \left|\lim_l 2^{3j}N_l^3 E[H_{N_l}B_{\lfloor2^{-j}N_l\rfloor}]\right|
                        \longrightarrow\infty .                    \tag{7}
$$
事实上 $c_j$ 的下界和尾权几何和表明只需固定有限个 $i$ 即可使其中某一个归一化配对的绝对值在各晚期 $j$ 超过共同正数。固定其它权，只随机这一项，则 (7) 左边小于任一给定 $K$ 的概率至多 $C K w(r_j)$，由 (3) 得到。求和再用 Borel–Cantelli，无需各 $j$ 独立。若 C 成立，(6) 使同一读数对所有这类表都为 $O(2^{-2j})$。

以上把多尺度上必有的偏离变成每个晚期尺度都可读到的信号。对称消去只在固定端由 (6) 达到五次。一般场中 (3) 保留的是旋转标量，已有的[非立方通道三次界](../../20261213-single-source-dynamics/work/shear.md)不包含这一块。尚未证明 (1) 需要的原格比值上盖，或 (2) 所排斥的均方上盖。

## 在原格精确消去热首项

单独的 $H_N$ 可能在向内传播时主要读到热态。这里给一个只多用相邻两层键的版本，它在一般场先精确消热，在非固定场仍有 (3)。以 $\widetilde E=E-\langle E\rangle$ 为中心化的三向均键，$U_N=\tfrac16\sum_{i,\pm}\widetilde E(\pm N e_i)$。令
$$
\begin{aligned}
 F_N&=\tfrac{3N}2\big[(1+N^{-1})^3 H_{N+1}-(1-N^{-1})^3 H_{N-1}\big],\\
 G_N&=-\tfrac N2(U_{N+1}-U_{N-1}),\\
 H_N^\circ&=F_N-\frac{E[F_N\widetilde E(0)]}{E[G_N\widetilde E(0)]}\,G_N .
\end{aligned}                                                       \tag{8}
$$
分母在所有充分大的 $N$ 严格正。把 $H_N$ 全部替换为 $H_N^\circ$，(1)、(2)、(7) 都成立。而且在短端反例上，$L_{N_l,j}$ 的逐次极限为 $2^{-\ell}$，其中
$$
              \lambda_1<\ell\le h\le 3 .                            \tag{9}
$$
检出的是翻号偶、旋转标量、热以外的一枚初级态能量。$\lambda_1$ 是指定 $Q$ 的热能量。以下另采用[任意阶差分与去热独立性](../../20261213-bridge-entropy/work/area-loss.md#2可用的局部性和径向微分)第 2–5 节的候选输入。只作向心比较，不对该传递预设自伴性。

写 $O=(\Theta,\epsilon)$，$\epsilon$ 为中心化热插入，$K_{ab}(s)=\langle O_a(0)O_b(se_1)\rangle$，定标 $K_{22}(1)=1$。以 $H(s),U(s)$ 表半径 $s$ 处对 $S_{ii}$ 与 $\epsilon$ 的相同六点平均。令
$$
             F=3\partial_s(s^3H(s))|_{s=1},\qquad
             G=-\partial_sU(s)|_{s=1}.
$$
对标量 $O_a$，径向应力守恒给
$$
        3\partial_s\big(s^3\langle O_a(0)H(s)\rangle\big)
                              =-s^3 K_{a1}'(s).
$$
因此 $(F,G)$ 与 $(\Theta(0),\epsilon(0))$ 的交叉矩阵恰是
$$
                            M=-K'(1).                              \tag{10}
$$
非固定 $X$ 上这个矩阵严格正定。对任意实非零线性组合，标量自配对是正测度的 Laplace 变换，向无穷衰减，且按去热独立性稿第 3–4 节不为零。故负导数严格正。固定端也有 $M_{22}>0$。这里用导数而非值，可直接在六个位置消掉守恒式中的积分尾。

若 $z_N$ 为热单位，则 $N^3 F_N\leadsto-l_D F$，$G_N/z_N\leadsto G$，中心 $\widetilde E(0)/z_N\leadsto\epsilon(0)$。用去热独立性稿 (8) 同一带缓冲差商论证，先在相应位置的小固定球外预测，高一阶差分上盖将网格差商换成固定小物理步的差商，再由零阶预测收敛撤去物理步。估计对每个预定方向成立。故格上分母除以 $z_N^2$ 的沿列极限为 $M_{22}$，并且
$$
   N^3 H_N^\circ\leadsto-l_D H^\circ,\qquad
   H^\circ=F-(M_{12}/M_{22}) G .
$$
于是 $\langle H^\circ\epsilon(0)\rangle=0$ 且非固定场上
$\langle H^\circ\Theta(0)\rangle=\det M/M_{22}>0$。将 (3) 的括号换成此数，(4) 的推导和读票反演不变。

取固定端 $Q$，此时 $M_{12}=0$。反演计算 (6) 对外半径 $s$ 使用时，首系数 $r^5$ 换为 $r^5s^{-8}$，一次导数的余项仍为 $O(r^7)$，故 $F$ 的五次首项为原首项的 $-15$ 倍。得到 (1) 的固定端值。

最后，非固定场的单位球振幅 $v_j$ 现与热插入的单位球面代表正交，因两者的未归一化内积就是被消去的中心热配对。热代表在当前单位强趋 $Q$ 的唯一热方向，由[球面热传递](../../20261213-bridge-entropy/work/triangle.md#2两个等号给出的球面公式)与热初级性。故每个极限 $\ell$ 态与热正交，给 (9)。它立方不变、翻号偶、反演偶，按[低能自旋分解](../../20261213-bridge-entropy/work/spincircle.md#5自旋和热方向)只有旋转标量可在这部分出现。也可由[记录稿第 4 节](../../20261213-bridge-entropy/work/recordplane.md)使用的平移不变性和初级性，先将 $\ell\le3$ 的反演偶态识别为初级态，然后排除不含立方不变向量的自旋二。
