# 同向零收缩及混合迹在硬横动量上的角阶

用 07 的[物理双 Ward (2)][ward]、[任意有界能量输出][output]、[大动量分裂 (1)–(2)][hard]、[去磨光 (1)–(3)][smooth]和 06 的[单磁硬点 (2)–(4)][six]。另用本目录的[完整双镜磁偶首项](whole.md)、[磁偶高角阶 (3)](twist.md#磁偶扇区)及各项上游。均按候选。此页只用各实际切线上的物理核，内表示的后果见[内波稿](pole.md)。对应模型及单位同[应力首项](stress.md)。

## 估计

<!-- dag
id: mirror-double-shear
claim: 对 07 物理双 Ward 校准的两应力振幅，取第一动量为 q 倍硬横轴加 λ 倍零轴，考察 λ 在零的固定各阶导数。同向两次零收缩在有界能带上按 q 的负二减两倍导数阶加任意小损耗衰减。第一槽零收缩、第二槽迹时，零阶是有界实系数乘真实零向应力波加严格正幂余项，正阶按 q 的负两倍导数阶加任意小损耗衰减。
use: [mirror-even-whole, mirror-spin-even-gap, ../../20261211-ising-c4-07-radial-comparison/metric/double.md#直接在两槽微分, ../../20261211-ising-c4-07-radial-comparison/metric/output.md#直接取任意输出, ../../20261211-c4-06-exterior-response/jet/hard.md#去掉小球外的磨光]
-->

取 $n=(1,1,0)/\sqrt2$，$e=(0,0,1)$，$k=\lambda n+q e$。用 [07][output] 的共同单位和全部输出，$\Theta$ 指 Lorentz 迹，$\mathcal U$ 为该稿的已校准振幅，$P_B=\mathbf1_{D\le B}$ 并剔除真空。所有关于 $\lambda$ 的导数在零读取。对 $|q|$ 充分大、$\epsilon>0$ 和各固定整数 $j$，有
$$
 \boxed{\begin{aligned}
   \|P_B\partial_\lambda^j\mathcal U_{nn,nn}\|
                    &\le C_{B,j,\epsilon}|q|^{-2-2j+\epsilon},
                                             &&j\ge0,\\
   \|P_B\partial_\lambda^j\mathcal U_{nn,\Theta}\|
                    &\le C_{B,j,\epsilon}|q|^{-2j+\epsilon},
                                             &&j\ge1,\\
   \|P_B(\mathcal U_{nn,\Theta}-a_X(|q|)T_{nn}(0)\Omega)\|
                    &\le C_B |q|^{-\delta} .
 \end{aligned}}                                                     \tag{1}
$$
$\delta>0$ 可取小于完整双镜余幂和 $1/2$。系数为实数，$|a_X|\le C$，与 $B$ 无关。可在固定测试参数中按磁切线可测地选取。这里结论只是有界能带内的真空向量上盖。

## 欧氏内环

在欧氏坐标 $x=(x_0,x_1,y)$ 写 $\mathfrak n=(-i,1,0)/\sqrt2$，故 $\mathfrak n\cdot\mathfrak n=0$。按 [07 固定输出的 Wick 换元][ward]，第一槽极化为 $\mathfrak n\mathfrak n$。第二槽为同极化或 $-I$，相对动量测试在 $\lambda$ 求导 $j$ 次给
$$
                         e^{iqy}(i\mathfrak n\cdot x)^j.
$$
整体单位还含从欧氏核到 $\mathcal U$ 的共同常数。该常数是实的，因物理过去分裂在正虚时间拼合多一份 $i$，校准时再按 07 [硬界][hard]和[物理归一][normal]除去这份 $i$ 并取固定实倍。也可用 07 在第一槽纵向收缩给出的实 Ward 系数 $1/4$ 定这个倍数。本页不以猜定的接触数值决定 $a_X$。

对径向光滑分环 $\psi(x/r)$，支在 $1/2<|x|/r<2$，先在分离处配远端。由两应力的[点壳代表][point]及其导数，中间读数有半径 $4r$ 内的二次代表，范数至多
$$
                   C_{N,j} r^{j-3}(1+|q|r)^{-N} .                  \tag{2}
$$
两应力各付 $r^{-3}$，体积付 $r^3$，在 $y$ 上分部的论证同 [06 的 (2)][six]。若需角字符，可对代表作相同群投影，因配对在任一远端读数上协变。该角频率是绕 $e$ 的 $4+j$ 或 $2+j$，因为 $\mathfrak n$ 自身是一份复角向量。于是所含三维自旋至少为此数。

只要频率 $m\ge3$，在固定半径外配对，由[磁偶角阶 (3)](twist.md#磁偶扇区)另得 $C r^{m+1-\epsilon}$。故环上盖变为
$$
            C_{N,j,\epsilon}r^{m+j-2-\epsilon}
                                       (1+|q|r)^{-N}.               \tag{3}
$$
$4+j$ 与 $2+j$ 正分别给 (1) 前两行的二幂和。频率 $m=2$ 只在混合迹的 $j=0$ 出现。此时在任一固定外半径，
$$
       \text{环响应}=a_{X,r}(q)[T^E_{\mathfrak n\mathfrak n}(0)]
                     + O\big(r^\delta(1+|q|r)^{-N}\big),\quad
                  |a_{X,r}(q)|\le C_N(1+|q|r)^{-N}.                 \tag{4}
$$
方括号表示相应外代表。确实先用 $\mathfrak n\mathfrak n$ 的实交叉极化 $01$，它关于两轴都奇，$\Theta$ 和径向窗则为标量。[完整双镜秩](whole.md#完整字符)允许 $e^{iqy}$ 的奇、偶两部分，首项只读 $y$ 偶部，故实且仅依 $|q|$。再按 [06 旋转 $45$ 度][six] 同系数读对角差，组合回 $\mathfrak n\mathfrak n$。由 [07 的早时面方法][output]，固定半径外的二次配对上盖传成 $P_B$ 向量范数上盖，作用在输出带内的普通指数只付 $e^B$。

## 处理零项与一次接触

(4) 的常数上盖不可向 $r=0$ 直接求和。另一方面各个角阶上也不能因普通函数可积就丢掉物理接触。下面使用第一槽的[欧氏接触 Ward (2)][ward]。按该稿和[任意输出][output]，对每枚固定能带早时面测试，实际欧氏延拓 $\mathcal A^E$ 在相对点上与减掉零、一次 Taylor 的延拓之差至多是一阶对角分布。共同点读数可按固定能带反变换读取。设 $\chi$ 为实径向光滑函数，近零恒一，支在半径二内，$\chi_r(x)=\chi(x/r)$。记第二槽为 $J$。取 $V(x)=\mathfrak n(\mathfrak n\cdot x)\chi_r(x)$，则
$$
 e(V)=\mathfrak n\mathfrak n\,\chi_r+
              (\mathfrak n\cdot x)\,\mathfrak n\odot\nabla\chi_r .
$$
按 (2) 的散度公式，$\mathcal A^E(e(V),J)$ 只含第二点上一枚应力。$V(0)=0,\ \operatorname{div}V(0)=0$，余下两个指标变换项给
$-2\,T^E(\mathfrak n,J\mathfrak n)$，与同一早时面测试配对。因此
$$
 \mathcal A^E(\mathfrak n\mathfrak n\chi_r,J)
      =-2T^E(\mathfrak n,J\mathfrak n)
       -\mathcal A^E\big((\mathfrak n\cdot x)
                           \mathfrak n\odot\nabla\chi_r,J\big).
                                                                     \tag{5}
$$
末项在分离的单环上。$J=\mathfrak n\mathfrak n$ 时首项为零，末项角频率四，用 (3) 的无振荡版有 $O(r^{2-\epsilon})$。$J=-I$ 时首项为真实应力的常数倍，末项是含 $\mathfrak n$ 两次的等变式，实交叉极化对两镜奇，另可 $45$ 度旋转。因此仍如 (4)，首项有界，余项 $O(r^\delta)$。这里 (5) 的系数是未乘物理共同单位的欧氏系数。

对任意线性乘子 $l\cdot x$，将 $V$ 换成
$$
   V_l(x)=\left[(\mathfrak n\cdot x)(l\cdot x)\mathfrak n
                     -\tfrac12(\mathfrak n\cdot x)^2 l\right]\chi_r .
$$
其对称梯度除去 $\nabla\chi_r$ 项即 $\mathfrak n\mathfrak n(l\cdot x)\chi_r$。点值和一阶导数均为零，没有指标项。使用 $l=e$ 时额外一份长度，同一角阶；$l=\mathfrak n$ 时还多一阶角频率。故一次 Taylor 项的缩球配对趋零，恰与分离环的绝对求和相容。具体在 $r$ 与更小半径之间用分离环恒等式，再令更小半径趋零即得。高于一次的 Taylor 余项由已给延拓直接积分。

由此，同向零收缩和混合迹正阶都可用 (3) 全部求和。混合迹零阶则在 $r_0\asymp 1/|q|$ 用 (5)，内球余下乘子 $(e^{iqy}-1)\chi_{r_0}$，其各内环多一份 $C|q|r$，含固定阶重标导数。故 (4) 的系数向内求和有界，余项和 $O(|q|^{-\delta})$。外环以 $N>\delta$ 的 (4) 求和同样。所有系数由应力首项 $\ell_X$ 作用于固定尺度处的分离插入给出，可用再远的测试及极限读取，例如按[正性稿 (2)](positive.md#先取得共同符号)用可数固定磁窗表中首个达正下界者作分母，取极限。分离磁矩和应力配对可测，得到可测版本。

也可在任意 $q\ne0$ 都取 $r_0=1/|q|$，以随此外半径一起放大的固定分割在所有 $r>r_0$ 继续加 (4) 的系数。这里仅取分离环插入的应力首项系数，不对整个物理内核作无穷域展开。由[完整首项](whole.md#完整字符)的 $r^3$ 定标和 (2)，上盖 $C_N(1+|q|r)^{-N}$ 同样有效。故和有界，$q$ 大时补入的固定半径外诸项只是任意逆幂误差。结合 t16w [应力的单位换算](../../20261211-conformal-locality/stress/separated.md#单位换算)，可选 $a_X(|q|)=a_{X_{[1/|q|]}}(1)$。具体每枚单点应力按逆长度三次方换算，环积分的体积和外响应各抵消一份，(5) 的指标接触则直接给常数。

## 物理大动量的尾

说明这里将 [07 的物理分裂][output] 换成相对小球中的欧氏配对所用的限度。先取固定稍大的径向窗 $\chi_*$，其支撑在共同早时面的正距内。空间动量在 $qe$ 附近的固定小开集内，时间频率接近零，$q$ 充分大时中间实能量的低带 Cauchy 项在该开集为零，因中间空间动量至少为 $|q|-B-O(1)$。按 [07 的硬界 (2)][hard]，高谱的指数项给欧氏两序；低、高 Taylor 减项合在一起恰为相对原点的同一减项。由[双 Ward 的唯一校准][ward]，共同修正就是上节使用的 $\mathcal A^E$ 的修正。故 $\chi_*$ 内可按上述延拓，余下只有 $(1-\chi_*)$ 的分离欧氏核。对 $\lambda$ 在零的固定阶导数，指数项只多 $(i\mathfrak n\cdot x)^j$，Taylor 项同步求导。

尾项按 [06 去磨光][six] 同一方法是 $O_{B,j,N}(|q|^{-N})$。具体用半径 $|q|^{-1}$ 的空间动量窗，消去足够多的正阶矩，按 [07 强光滑上盖][smooth] 代回点值，导数后仍只损固定幂。$|x_0|$ 小的尾有固定正分离，对 $y$ 任意次分部；新增的 $|x|^j$ 在逆变换测试的一次加权范数上至多添 $C_j |q|^j$。正距大虚时尾有中间空间动量的谱隙，指数衰减吸收所有固定次数。小球中的空间动量平均恢复点值时，取差的测试有任意高阶 Taylor 零点，故无对角项，配对用分离粗上盖即可。这证得 (1)，没有将各静止自旋行的上盖未经控制地相加。

[ward]: ../../20261211-ising-c4-07-radial-comparison/metric/double.md#直接在两槽微分
[output]: ../../20261211-ising-c4-07-radial-comparison/metric/output.md#直接取任意输出
[hard]: ../../20261211-ising-c4-07-radial-comparison/metric/hard.md
[smooth]: ../../20261211-ising-c4-07-radial-comparison/chart/hard.md
[six]: ../../20261211-c4-06-exterior-response/jet/hard.md
[normal]: ../../20261211-ising-c4-07-radial-comparison/metric/contact.md#定出同一归一与第二个极点
[point]: ../../20261211-conformal-locality/local/point.md
