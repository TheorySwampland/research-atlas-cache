# 从正壁位移插入到模不变楔子代数

**ising-c4-05，条件证明。** 采用[零时片](trace.md)、[水平楔对偶](boost.md)、[半球向量 (4)](radial.md)和[反向投影 (3)](../obstacle/pair.md)的前提。设 $\mathcal V\subset\mathcal H=L^2(\pi)$ 为真空及全部正欧氏时间的边界位移插入 $D$ 在互异点的乘积向量的闭线性包。由 Cayley 变换，这是[单位稿](unit.md)中的单份空间。记 $P$ 为其正交投影。目标是右楔中存在 von Neumann 子代数 $\mathcal B_+$，满足
$$
   \overline{\mathcal B_+\Omega}=\mathcal V,\qquad
   B(s)\mathcal B_+ B(-s)=\mathcal B_+,\qquad
   \mathcal B_+\subset\mathcal A_+ .                                 \tag{1}
$$
若 $\mathcal V=\mathcal H$，这份子代数连同它经保持零时片的共形运动得到的各像，全部由分离点 $D$ 普通矩确定。这里不假设时间零存在位移场的乘法算子。

## 逼近及夹持范数

取固定光滑非负概率窗 $\varphi$ 在 $\Pi$ 内，以 $(0,1)$ 为心，半宽 $1/10$。记 $\varphi_{\epsilon,x}$ 为缩小 $\epsilon$ 倍再沿水平方向移至 $x$ 的概率窗。令 $Z_{\epsilon,x}$ 为这枚零时磁迹，$Z_{R,\epsilon,x}$ 为其格点版本，单位同[零时片](trace.md)。有
$$
           a_\epsilon=\lim_R R^{-3}\chi(Z_{R,\epsilon,0})
                              =a_1\epsilon^{3-\Delta}>0 .            \tag{2}
$$
沿[洞底稿 (6)](mouth.md)，用递增函数 $Z_{R,\epsilon,x}$ 和远窗的协方差代替加硬钉的增量。反向梯度估计只需递增性。固定远窗时两份磁窗的配对有唯一格极限，由内部局部等价性及一致高阶矩。让远窗远移，照该稿各容量除以同一参考图样的论证即可。正下盖用[正壁二点 (1)](../positive.md)与非负窗。水平方向平移不变。伸缩时磁窗为概率窗，故多出 $\epsilon^{-\Delta}$。同稿 (7b) 已经固定了容量单位。

用 $A_{\epsilon,x}$ 表零时乘以 $(Z_{\epsilon,x}-E Z_{\epsilon,x})/a_\epsilon$。它是自伴乘法，谱支撑局域于对应的 $\Pi$ 小盘。对 $0<s\le1$，
$$
 \begin{aligned}
       &\|T_s A_{\epsilon,x}T_s\|\le C s^{-3},\\
       &M_s(x):=\lim_{\epsilon\downarrow0}T_s A_{\epsilon,x}T_s
                                      \quad\text{按算子范数存在}.       \tag{3}
 \end{aligned}
$$
先看 $\epsilon\ll s$。在格上，给以 $(x,0,0)$ 为心半径 $sR/4$ 的侧顶壁。用格上的 $R^{-3}\chi(Z_{R,\epsilon,x})$ 作分母，则预测值与 $R^3$ 乘标准中心化壁站的预测之差至多 $C s^{-3}(\epsilon/s)^\gamma$，标准项本身至多 $C s^{-3}$。这对任意两种 $\epsilon$ 用的是同一项。将该预测与时间 $-s,s$ 两张面上的测试配对，由条件独立与 Cauchy，绝对误差至多为上述上盖乘两测试二次范数之积。用紧迹有界柱测试送格极限，再用稠密性。故 (3) 的极限存在且误差至多 $Cs^{-3}(\epsilon/s)^\gamma$。同一证明若把归一中心化磁窗换成[半球稿 (4)](radial.md)的正软源预测，也得到相同的分离配对。

若 $s\le C_*\epsilon$，用[实时间能量界](boost.md)的分片证明。每枚边长 $s$ 的小片的概率窗质量密度至多 $C\epsilon^{-2}$，普通二次范数至多 $C\epsilon^{-2}s^{2-\Delta}$，先取 $s\le \epsilon/100$，片到壁有正比例缓冲。给定时间 $s$ 的另一张面，二次矩只增固定倍。$O((\epsilon/s)^2)$ 枚小片用条件 Minkowski 得 $\|Z_{\epsilon,x}T_s\|\le C s^{-\Delta}$，这里 $Z$ 暂表实际乘法。其余固定倍率用压缩性。除以 (2) 并中心化，$\epsilon^{\Delta-3}s^{-\Delta}\lesssim s^{-3}$，证毕。

所有 $M_s(x)$ 的真空有序乘积在正欧氏间隙下，均与 $D(x,\tau)$ 的向量一致。具体在每一插入两边取短于最小间隙四分之一的同一热夹持，剩余间隙仍用 $T$。乘积由 (3) 按范数收敛。其与软源构造的向量的交叉内积、各自内积，均可按[多片差分稿](boundary.md)逐端用反向预测。这里只需各中心处于互异的边界位置。三者同以分离普通矩为极限，故向量相同。特别 $M_s(x)$ 将 $\mathcal V$ 映入自身，因在较远的正时间位移表之前再插入一枚即可。它自伴，故与 $P$ 对易。

## 实时间涂抹

写 $E_n=\mathbf1_{[n,n+1)}(H)$，$n\ge0$，$\mathcal D_\infty=\bigcap_k\operatorname{Dom}(1+H)^k$。由 (3) 对 $s=(1+n+m)^{-1}$，
$$
     \|E_n A_{\epsilon,x} E_m\|\le C(1+n+m)^3.
$$
这些块各有算子范数极限 $D_{nm}(x)$，由 (3) 乘上两侧能量截止后的 $e^{sH}$ 即得，故只要知道所有 $M_s(x)$ 和 $T_s$ 即可。取实 $g\in C_c^\infty(\mathbb R)$。令
$$
    D_x(g)_{nm}=
        \int g(t) U(t)D_{nm}(x)U(-t)\,dt .
$$
对任一整数 $k$ 有
$$
            \|D_x(g)_{nm}\|
           \le C_{g,k}(1+n+m)^3(1+|n-m|)^{-k}.                      \tag{4}
$$
提出相位 $e^{it(n-m)}$，两边剩余生成元在各块上范数至多一，分部积分即得。$A_{\epsilon,x}$ 的同一涂抹满足一致上盖。因而这些块之和在 $\mathcal D_\infty$ 上定义连续对称算子，保持此域，逼近在该域的每一阶图范数强收敛。取闭包 $\overline{D_x(g)}$，无需断言本质自伴性。

$\mathcal V$ 对 $T_s$ 不变，故 $P$ 与 $H$ 的谱投影对易。由 (3) 和 (4)，$P$ 保持 $\mathcal D_\infty$ 且在其上与 $D_x(g)$ 对易。因此它约化闭包，闭包在 $\mathcal V$ 的限制就是在 $\mathcal V\cap\mathcal D_\infty$ 上的闭包。这些限制由 $D$ 的分离普通矩决定，因为 $T_s$、$M_s(x)$ 在 $\mathcal V$ 中的矩阵元都取自欧氏点表。

若 $x>0$ 且 $\operatorname{supp}g\Subset(-x,x)$，则 $\overline{D_x(g)}$ 从属于 $\mathcal A_+$。确实取任意 $C\in\mathcal A_-$，先把 $C$ 取为有限个严格在左楔内的有界实时间乘法之积与线性组合，再沿实时间作紧支光滑卷积，支撑足够小仍在左楔。卷积后 $C,C^*$ 保持 $\mathcal D_\infty$，因为与 $H$ 的各阶交换子皆有界。对所有充分小的 $\epsilon$，$U(t) A_{\epsilon,x} U(-t)$ 在 $\operatorname{supp}g$ 的每个 $t$ 的谱投影都在右楔，故与 $C,C^*$ 在定义域上对易。积分后用 (4) 取极限，得 $D_x(g)$ 在 $\mathcal D_\infty$ 上与 $C,C^*$ 对易。图闭包相应地被 $\operatorname{diag}(C,C)$ 及其伴随保持，图投影与它对易。去掉卷积再取有界强闭包，对全部左楔成立。由[楔对偶 (4)](boost.md)，图投影的各块在 $\mathcal A_+$，即所需从属性。此处特意没有假设不同无界算子的形式对易推出谱对易。

## 循环子空间

取上述闭包的图投影各块生成的代数 $\mathcal D_+$。它在 $\mathcal A_+$ 中，约化 $\mathcal V$。证明
$$
                      \overline{\mathcal D_+\Omega}=\mathcal V .     \tag{5}
$$
右边包含左边已有。反向，左侧闭空间投影在 $\mathcal D_+'$，由图投影刻画，它保持各闭包的定义域并与各闭包对易。因此 $D_{x_1}(g_1)\cdots D_{x_n}(g_n)\Omega$ 全在左侧，因 $\Omega\in\mathcal D_\infty$。固定各 $x_i>0$，这些乘积在时间上的向量分布由 (4) 有限阶温和。对首时刻和相邻时差这些独立变量，各频率都非负。可先在每个间隙插入能量截止，由谱投影直接看到，去截止在时间涂抹后由 (4) 的绝对和成立。对一般多变量测试，也可对各段分别提出整数能量相位，剩余每个生成元范数至多一，对每一变量分部积分任意次得到可和上盖。

若 $v$ 消去左侧，与这些向量分布的配对在原点附近开时间盒中为零，因每个 $g_i$ 可取在 $(-x_i,x_i)$。换为增量坐标，取一个非空小直积。逐变量用正频率分布的单边解析唯一性，得全部配对为零。说明一步的版本。固定其余测试后，正频率温和分布的正虚时延拓有支撑在非负频率的原边值。可将低频用光滑截断单独取整函数原函数，高频除以足够高次的频率，使原函数连续到实轴。零边值区间内原函数是多项式，减去该多项式后由 Schwarz 反射即得。此论证亦可由上段的整数频带绝对求和直接构造连续原函数。

于是全部严格正的虚时间增量上的配对也为零。插入正热间隙后的值由 (3) 正是欧氏 $D$ 表向量。施一个共同水平平移，将任意给定的点表移到 $x_i>0$，再用第一段正热间隙与[谱锥 (1)](boost.md)的水平解析性移回。故 $v$ 与 $\mathcal V$ 正交。欧氏时间相同时可用分离位置连续性逼近。证 (5)。

## 模不变与条件期望

$\mathcal V$ 在边界 Möbius 群的圆盘自同构、圆盘旋转和径向伸缩下约化。由[推进稿 (3)](boost.md)的初级分解，它对实 $B(s)$ 也约化。给出一个精确核对。盘模型中 $P$ 先与各能量、自旋投影对易。对任意有限能量向量，先小平移再固定内缩的作用与 $P$ 对易，因 $\mathcal V$ 及其伴随像均保持，伴随为反演共轭的特殊共形与缩放的复合。微分得 $P$ 与两个升高算子在该域对易，因自伴性也与降低算子对易。于是 $P$ 与实推进生成元在解析向量核上对易，故与推进群对易。相同证明适用于两份分离 $D$ 普通矩相等时由点表定义的酉交织。

令
$$
       \mathcal B_+=\bigvee_{s\in\mathbb R}
                  B(s)\mathcal D_+ B(-s) .
$$
由 (5)、[水平推进与楔对偶](boost.md)及刚才的约化，这满足 (1)。由 [Takesaki 条件期望定理，Hiai 定理 6.6](https://arxiv.org/pdf/2004.02383#page=56)，存在保持真空态的正规条件期望
$$
   \mathbb E_+:\mathcal A_+\longrightarrow\mathcal B_+,\qquad
     \|\mathbb E_+(A)\|\le\|A\|,\qquad
               \mathbb E_+(A)\Omega=P A\Omega .                    \tag{6}
$$
确实真空在右楔循环且分离，故给忠实正规态，(1) 给模不变性。最后的向量式也直接由与所有 $\mathcal B_+\Omega$ 的配对得到。对任一[双曲半平面](interior.md)，以保持零时片的共形运动共轭此式，$P$ 不变。若 $\mathcal V=\mathcal H$，(6) 由真空的分离性迫使 $\mathcal B_+=\mathcal A_+$。此时 $\mathcal A_+$ 和这些共轭像全部由点表确定，因 $M_s(x)$、$T_s$、上面所用的闭包及推进群皆由该表交织。
