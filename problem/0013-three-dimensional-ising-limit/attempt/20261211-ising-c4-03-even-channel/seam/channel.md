# 两楔交叉配对的正映射和迹软波

ising-03，Lacia。2026-12-12 UTC，条件证明。用[剪切软波 (1)–(5)](packet.md)、[应力楔 (1)–(4)](shear.md)、07 [双面核的跨切线用法](../../20261211-ising-c4-07-radial-comparison/massless/kernel.md)、[固定变换的强收敛](../../20261211-ising-c4-07-radial-comparison/massless/fiber.md#强收敛下的固定变换)、[有界提升](../../20261211-ising-c4-07-radial-comparison/massless/local.md#共同有界区域的提升)、t13t [分离核连续性](../../20261211-conformal-locality/trace/compact.md#连续性)及所引候选输入。后三稿的本机 Git blob 前缀为 7e492c81、40861a7c、bd57fdcc。全篇两楔均指物理楔和对楔。用 $P$ 表换元尺度，以下投影另记为 $E$。

## 结论

固定实际磁切线 $X$，$X_t=\sigma_t X$，$Y_{P,t}=\sigma_{-\log P}X_t$，$0\le t\le1$。用剪切软波稿的双代表测试 $x_t=A_t\Omega=A'_t\Omega$ 和 $R_{x,t}=A'_t-A_t$，$U_{P,t}$ 实现 $(P^3u,v/P,Py)$ 的反向换元。原测试所需的 08 位置纯奇异、横窗球消项等前提保留，特别是扇区限制。对任意固定
\[
     F\in L^2(d\alpha\,dm\,d\lambda/\alpha)^3 ,
\]
现在取三列 $\ell,\tau,\omega$，$\ell=-\Theta/M^2$，都有
\[
  \boxed{\quad
        \lim_{P\to\infty}\int_0^1
           \|R_{x,t} U_{P,t} w_{Y_{P,t}}(F)\|^2\,dt=0 .
        \quad}                                                       \tag{1}
\]
包括只读 $\ell$ 的情形。对任意固定实光滑紧支时空张量窗 $f$，也可将 $w_{Y_{P,t}}(F)$ 换成 $T_{Y_{P,t}}(f)\Omega$。这里是两个楔代表作用在同一个软波上的**差的强极限**。单侧真空边际的极限只能给出两项各自的范数。

## 跨切线的应力向量

若实际切线 $Y_j\to Y$，以下使用 07 的强收敛，即列尾和极限可同时由相同的有限面柱函数在各自二次范数中任意逼近。对任意固定 Schwartz 张量窗 $f$，
\[
               T_{Y_j}(f)\Omega_j \longrightarrow T_Y(f)\Omega
                                        \quad\text{强收敛}.         \tag{2}
\]
说明所需连续性。取零时应力点型的一份指标，先乘固定正时间阻尼 $e^{-hD}$，$D$ 是物理时间能量。所得真空波与固定面磁多项式的内积是欧氏高度 $h$ 的分离插入，乘相应的 Wick 相位，见 08 [正间隙上的型 (3)](../../20261211-ising-c4-08-even-spectrum/operator.md#正间隙上的型)。与同一波的内积用正距 $2h$ 的两插入。两类配对都连续，由 t13t 的分离多点连续性。第一类中面磁窗可先按互隔小片分解，去掉磁点彼此近对角的费用一致趋零。具体用距面至少 $h/2$ 的有界应力壳代表和 Wick 配对上盖，每个因子至多按 $|x_i-x_j|^{-2\beta}$ 奇异，$2\beta<2$。近对角包括不在同一 Wick 对的两个点。面多项式其余的强收敛也可用统一高矩和有界截断。故弱配对及范数同时收敛，得到阻尼点波的强收敛。

把 $T(f)\Omega$ 截到任意固定紧能带，用光滑截断。在这枚点波上乘联合谱的连续函数，即用 $f$ 的 Fourier 系数乘回带内 $e^{hD}$ 及截断，取各指标的和。联合谱乘子强收敛由固定实时间和空间平移的强收敛及 Fourier 积分得到，能谱锥允许截动量。高带误差由 08 [实时间图 (1)](../../20261211-ising-c4-08-even-spectrum/operator.md#结论)一致趋零，得 (2)。对局部剪切导数 $S(f)\Omega$ 自动相同。对 $(\alpha,m,\lambda)$ 正质量正光向紧带上的光滑系数 $F$，
\[
                 w_{Y_j}(F)\longrightarrow w_Y(F)
                                        \quad\text{强收敛}.          \tag{3}
\]
确实在前向时间样带上，静止系的三列经光滑换基和除以 $m^2$ 可由 $T$ 的张量分量取出。令相应动量测试在该带外光滑补零，(2) 即可。单切线上使用 (3) 时只取此种光滑紧带系数。

## 两个等距嵌入

先固定一枚源切线 $X_*$，与任意有界两楔代表 $A,A'$，$x=A\Omega_*=A'\Omega_*$。此节不要求 Gaussian 测试。取 $P_j\to\infty$ 使
\[
             Y_j=\sigma_{-\log P_j}X_*\longrightarrow Y ,
             \qquad U_j:\mathcal H_{Y_j}\to\mathcal H_{X_*}.
\]
右楔代数记 $\mathcal M_j,\mathcal M$，分别在 $Y_j,Y$ 上。$A$ 属于源的右楔，$A'$ 属于其对楔。若 $x=0$，由真空分离性两个算子均为零。否则先令 $\|x\|=1$。

对每个 $B\in\mathcal M$ 有一致有界的 $B_j\in\mathcal M_j$，它和伴随在强收敛向量上都强收敛到对应的极限算子。对楔亦然。具体使用[物理楔的磁生成元](../../20261211-ising-kac-fold/modular/wedge.md)，固定时刻的局部磁指数酉在 07 的固定变换稿中已有这种收敛。以其有限多项式在极限楔内作有界强星逼近，每个固定多项式有某个公共范数上盖。用连续函数演算将范数截至 $\|B\|$，对稠密柱表对角选取，见 07 有界提升稿。该论证只需逐个 $B$ 提升，有限个提升可同时使用，乘积仍为乘积的提升。

取任意自由超滤，在源空间的 Hilbert 超幂 $\mathcal L$ 中定义
\[
             I v=[A'U_j v_j],\qquad J v=[A U_j v_j]
                       \qquad(v_j\to v\text{ 强收敛}).
\]
每个 $v$ 都有如此提升，定义不依赖提升。两映射均为等距，且 $I\Omega=J\Omega$。事实上若 $z_j\to z$ 强收敛，则
\[
                     U_j z_j\rightharpoonup
                                 \langle\Omega,z\rangle\Omega_* .   \tag{4}
\]
在输入单位第二光向动量 $\beta$ 上，此列一致紧，由固定平移的强收敛或物理时间能量紧性及谱锥。到源单位即 $b=\beta/P_j$，故极限只在 $b=0$，这里由零质量排除及真空唯一性仅有真空。投影到真空由换元直接计算。

对 $v=B\Omega$，用 $v_j=B_j\Omega_j$，则 $U_jB_jU_j^*$ 与 $A'$ 对易。因而
\[
         \|A'U_j v_j\|^2
              =\langle A'^*A'\Omega_*,U_j B_j^*B_j\Omega_j\rangle
                \longrightarrow\|B\Omega\|^2 .
\]
右楔循环性给 $I$ 等距。$J$ 用对楔测试同证。对上述任意提升，记 $\widetilde B=[U_jB_jU_j^*]$ 在 $\mathcal L$ 上逐分量作用。若 $B\in\mathcal M$ 则 $\widetilde B I=I B$，若 $C\in\mathcal M'$ 则 $\widetilde C J=J C$，因为分别与 $A'$ 和 $A$ 对易。不同侧的两个提升在 $\mathcal L$ 上仍对易。

## 从交叉配对恢复有界代数

置 $L=J^*I$。则存在保真空态的正规含幺完全正映射 $\Phi:\mathcal M\to\mathcal M$ 使
\[
              \Phi(B)\Omega=L B\Omega,\qquad
              \Phi(B)=J^*\widetilde B J .                            \tag{5}
\]
第二式右边与 $\mathcal M'$ 对易，因为 $J$ 交织对楔且每对提升对易。作用在 $\Omega$ 上，用 $I\Omega=J\Omega$ 得第一式，故由分离性与提升无关且线性。有限矩阵的正性可先将正矩阵取平方根，逐项提升根矩阵再相乘。含幺与保真空态由同一式子给出，保忠实正规态的正映射正规，可对有界递增正网取上确界再用忠实性。

记 $\mathcal C=\{B\in\mathcal M:\Phi(B)=B\}$。由 Schwarz 不等式及真空忠实性，任一不动元 $B$ 的 $B^*B$ 与 $BB^*$ 也是不动元。对 $B+\lambda A$ 应用相同不等式，看关于复 $\lambda$ 的一次项即得 $\Phi(BA)=B\Phi(A)$ 与 $\Phi(AB)=\Phi(A)B$。故 $\mathcal C$ 为 von Neumann 子代数。若 $E$ 投到 $\ker(1-L)$，则
\[
   \boxed{\quad
           E\mathcal H=\overline{\mathcal C\Omega},\qquad
       E B\Omega=\mathbb E(B)\Omega,\qquad
       (E B E)|_{E\mathcal H}=\mathbb E(B)|_{E\mathcal H} ,
         \quad}                                                      \tag{6}
\]
其中 $\mathbb E$ 是 $\Phi^j$ 的 Cesàro 极限。确实按收缩的均值遍历定理，作用于真空时极限是 $E B\Omega$，在算子球上每个超弱聚点都是该向量的实现，由分离性唯一且属于 $\mathcal C$。最后一式用左右 $\mathcal C$ 模性质检验。对 $\mathcal M'$ 亦有相同的结论，交换 $I,J$ 后用 $L^*$。由于 $L$ 为收缩，$\ker(1-L)=\ker(1-L^*)$，故两边的 $E$ 完全相同。把对楔的期望记为 $\mathbb E'$。又
\[
            Ev=v\quad\Longleftrightarrow\quad I v=J v
\]
由等距性和取实部得到。

若对每一枚实光滑紧支剪切测试 $f$ 有
\[
                     E S_Y(f)\Omega=S_Y(f)\Omega,                  \tag{7}
\]
则 $E$ 也固定整个应力真空循环空间。为证，先取 $\operatorname{supp} f\Subset W$，写 $D_f$ 为 $S_Y(f)$ 在 $\mathcal D_\infty$ 上的闭包。$\mathcal M'\Omega$ 为其图核。它包含于定义域，因为 $D_f$ 从属于 $\mathcal M$ 且真空在定义域。对任一 $\mathcal D_\infty$ 向量，在严格移入对楔的一枚小楔中，以有界算子的真空向量作 Hilbert 逼近，再作支撑足够小的时空平移卷积。固定卷积后是任意指定阶能量图逼近，撤卷积则恢复原向量。用应力能量图上盖得到图核断言。

对 $C\in\mathcal M'$，由 (6) 两侧版本及 (7)，
\[
       D_f E C\Omega
          =D_f\mathbb E'(C)\Omega
          =\mathbb E'(C) D_f\Omega
          =E C D_f\Omega=E D_f C\Omega .
\]
由图核，$E$ 约化 $D_f$。从而它的有界右谱截断 $B$ 与 $E$ 对易，(6) 及真空分离性给 $B=\mathbb E(B)\in\mathcal C$。所以 $\mathcal C$ 包含 $\mathcal S_Y(W)$，由[应力楔 (1)–(2)](shear.md)得所说结论。特别 $E$ 固定所有 $T_Y(f)\Omega$，也固定 (3) 的三列波。此证明没有将小的无界交换子直接通过非线性函数演算。

## 补回中心窗

反设 (1) 在某个固定光滑正紧带 $F$ 上失败，取一列 $P_j$ 使左边的积分有严格正下界。按实际切线紧性，可取子列使 $\sigma_{-\log P_j}X\to Y$，故所有 $t$ 有 $Y_{P_j,t}\to\sigma_t Y$。选实紧支光滑时空测试的可数稠密表。在 $Y_{P_j,t}$ 的剪切导数 $S(f)\Omega$ 上，系数是固定的两列函数，属于剪切软波稿的 $L^2$。确实在时间样壳上张量系数至多为动量的固定幂，近零无负幂，高端用 Fourier 迅降，$d\alpha\,d\lambda/\alpha$ 也可换为通常的 $d^2\mathbf p/E_{\mathbf p}$。因此由该稿 (1)，再取子列使该表上全部双代表差在几乎所有 $t$ 上趋零。

对每个这样的 $t$ 单独作以上构造，取 $X_*=X_t$，两代表为 $A_t,A'_t$，$x_t=0$ 时直接略去。由 (2) 与等距性得 (7)，先对可数表，再由应力能量图上盖扩张。由 (3)、(6) 及 (7) 的推论，对目标三列波的双代表差沿任意自由超滤的范数极限为零，故沿这枚子列通常趋零。对光滑正紧带 $F$，逐截面范数由一致质量累积上盖控制，代表范数本质有界。故支配收敛给出矛盾。这里先得到逐点的普通极限再积分，未交换超滤与中心积分。

最后用 02 有限窗中三列的共同 $dm$ 上盖和 $R_x$ 有界，在 $F$ 的普通二次范数中逼近，即得 (1) 全部情形。固定 $T(f)\Omega$ 的三列同样可用。仍然没有固定正幂速度，也没有改变两端的动量比例。此处的新信息是从横频差本来完全消去的迹列中恢复相同的双楔结论。
