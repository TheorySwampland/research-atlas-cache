# Pauli–Lubanski 型恒等式传至单个应力插入

采用[反向旋转 (1)](../commutator/rotation.md)、[两端独立搬运](../commutator/shear.md)、[自旋图估计 (1)](../commutator/spin.md)、[02 的额外四分之一阶](../../20261211-ising-c4-02-entropy/audit/quarter.md)及[08 的饱和式](../../20261211-ising-c4-08-even-spectrum/ward/saturation.md)。所有上游仍为候选，工作空间是伸缩不变概率下的增广网。下述推广只对单个光滑应力插入及其线性组合使用。

## 物理型

坐标为 $2du\,dv-dy^2$，记 $J=bN+kB-aG$，$G=bY$ 是零旋转，$E=1+a+b$。本页剖面算子记作 $H_f$，以免与 $G$ 混淆。令 $\mathfrak m$ 为交换谱表示的内部测度 $\mu$，在外变量 $Y$ 写
$$
  L_Y(f)=\int f(Y+z)\mathfrak m(dz),\qquad H_f=b L_Y(f).
$$
取实 $f,g\in C_c^\infty(\mathbb R)$。写
$$
 \mathcal B_Y(f,g)= L_Y((x-Y) f'g')-L_Y((fg)')
               +L_Y(f')L_Y(g)+L_Y(f)L_Y(g').
$$
其中 $x$ 表函数的自变量，例如首项积分为 $\int z f'(Y+z)g'(Y+z)\mathfrak m(dz)$。取 $x_1,x_2$ 为[独立搬运](../commutator/shear.md)中的任意两向量。则
$$
 \begin{split}
  &\langle H_f x_1,J H_g x_2\rangle+\langle J H_g x_1,H_f x_2\rangle\\
  &\qquad-\langle H_f H_g x_1,Jx_2\rangle
                  -\langle Jx_1,H_f H_g x_2\rangle
      =\langle b x_1,\mathcal B_Y(f,g)b x_2\rangle .                 \tag{1}
 \end{split}
$$
首行是 $|J|^{1/2}$ 的极分解型。等式由 $bN$ 项在[反向旋转 (1)](../commutator/rotation.md)多作用一次 $b$，$-aG$ 项在[饱和式 (3)](../../20261211-ising-c4-08-even-spectrum/ward/saturation.md)多作用一次 $-G$，$kB$ 项用 $[k,H_f]=-iH_{f'}$ 与 $[B,H_f]=-iH_f$，得 $H_{f'}H_g+H_{g'}H_f$。附加的 $b,G$ 作用于原测试，移过推进只添固定指数，故仍可用相同图估计。具体地，反向旋转稿在移动 $b$ 后，$bN$ 一项可按首槽 $b$、第二槽 $N$ 的配对读；$bN$ 单独非对称，换次序的单对易子 $[N,b]=ik$ 与 $[G,a]=ik$ 反号消去。也可分别取两种次序的对称平均。$\mathcal B_Y$ 中首项虽含 $Y$，在 $b x_i$ 上由 $G x_i$ 控制。恒等式的 $J$ 号取上式的物理方向，未将它与换轴相位的 $j$ 号混用。

**本页结论。** (1) 中任一端允许用支在 $W=\{u<0<v\}$ 的紧支光滑张量应力测试真空向量作原始测试，先作固定宽度的推进 Gaussian 卷积，再允许 $e^{isb+itG}$ 搬运。还允许在 $u<0,v>0$ 内非紧支的 Schwartz 窗，若其在 $u=0$ 或 $v=0$ 的延拓为零且所有导数平坦。后者按下面的截断定义。没有由有限序能量控制声称 $J$ 型在全部能量图域中连续。

## 反向零旋转的严格半阶

先用未搬运、原始紧支有界 Poincaré 光滑测试 $A$，$x$ 为推进 Gaussian 平均。若 $h\in C_c^\infty$ 实，则
$$
        H_h x,\quad bH_h x\in\operatorname{Dom}|N|^{9/16}.           \tag{2}
$$
在 Gaussian 宽度及 $h$ 固定，$R\ge2$ 时，若原测试支撑位于
$$
    R^{-1}\le -u,v\le R,\qquad |y|\le R ,
$$
且取范数至多 $R$ 的有限组固定阶 Poincaré 导数及原算子范数，则 (2) 中两图范数至多 $C R^m$，只用固定阶数，允许增大 $m$。实部虚部分开即可。下述证明也适用于卷积核乘任意固定指数。

具体取[反向旋转 (3)–(7)](../commutator/rotation.md) 的 $\delta=2^{-n},\eta=\delta^{3/4}$，纵向截断 $d/\delta$，$w_\delta=F_{h,\delta,d/\delta}x_\delta$。由该稿 (3)–(4) 和 [02 额外四分之一阶 (1)](../../20261211-ising-c4-02-entropy/audit/quarter.md) 对固定紧窗在指数 $2/3$ 的估计，
$$
         \|H_h x-w_\delta\|\le C_R\delta^{2/3}.
$$
因为 $d_\delta(H_h x)\le C\delta^{2/3}\|a^{2/3}H_hx\|$，其余误差为 $O_R(\eta+\delta)$。由反向旋转稿的 (5)–(6)，
$$
                    \|N w_\delta\|\le C_R\delta^{-1/2}.
$$
这里 $K_{h_*}$ 只用原来的半阶估计，$h_*'=y h'-h$，原函数 $h_*$ 无须紧支。$v h'$ 项最多损失 $\delta^{-7/16}$。在 $[L,2L)$ 的 $|N|$ 带，按 $\delta\asymp L^{-6/7}$ 取二幂，两个上盖给 $O_R(L^{-4/7})$。因 $9/16<4/7$，求和即得 (2) 第一项，第二项对 $b x$ 用同一证明。

核对 $C_R$ 的依赖。上面只需要 02 对**固定紧窗**的额外指数。其证明中 [quarter (4)–(8)](../../20261211-ising-c4-02-entropy/audit/quarter.md) 取横壳宽一即可。纵窗过渡点取 $c\delta^{2\gamma}$，推进截断 $|s|\le\gamma\log(1/\delta)$，$0<\gamma<1/20$。近端几何比较在 $\delta<R^{-m_0}$ 有效，固定 $m_0$ 充分大使 $R\delta^\gamma$ 足够小。推进高斯尾与 [02 的 Tomita 图恢复 (10)–(12)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#tomita-图的恢复) 中高低谱截断对原测试只用算子范数、有限个平移图范数。关于推进的任意高阶导数均作用在核上，故 Gevrey 常数不依赖 $A$。另一处 [rotation (3)–(6)](../commutator/rotation.md) 也可把推进截断限制到 $\gamma\log(1/\delta)$，固定正 $\gamma$ 不影响任意次幂的尾界。移动原始固定阶平移、旋转通过推进仅付有限个 $e^{C|s|}$，可由 Gaussian 积分。其余步骤是有限阶应力平滑窗界与固定 Fourier 估计，只损失 $R$ 的固定幂。对 $\delta\ge R^{-m_0}$ 的低谱段直接用 $\|H_h x\|\le\|h\|_\infty\|b x\|$，补足多项式界。故没有在变动的测试上无条件使用固定向量的渐近记号。

## 从有界算子到紧支应力

取紧支实应力 $T(F)$，先在小菱形作有限分片。用 [08 有界极截断](../../20261211-ising-c4-08-even-spectrum/ward/flux.md#两端均为应力) 中的有界 Hermitian 算子 $A_n$，极截断参数 $n$。在任意小且固定的 Poincaré 参数集上，搬运后 $A_n\Omega$ 距对应原真空向量在 Hilbert 空间为 $O_j(n^{-j})$，每个固定 $j$ 成立。因为 $F$ 光滑且支撑紧，真空上任意阶应力乘积有限。将 $A_n$ 再作宽度 $n^{-1}$ 的实光滑群卷积，卷积核取积分一、所有 $1$ 到 $K$ 次坐标矩为零。可在单位坐标球内以固定光滑函数与有限阶导数构造，卷积允许有号。$K$ 稍后选为充分大的固定整数。

所得有界输入 $C_n$ 的每个固定阶群导数范数至多 $C_K n^{m'}$，指数 $m'$ 只取决于导数阶数和群维数，与 $K$ 无关。其真空向量在所需固定阶群图范数内逼近 $T(F)\Omega$，误差 $O_K(n^{-K})$。确实对有界截断误差将导数转到核上，取充分大的固定 $j$；对未截断的真空向量作 $K$ 阶 Taylor，前述消矩消去低次项。再作固定宽度的推进 Gaussian 卷积，所有图误差同阶。取 $n$ 为二幂，在相邻两项的差上用 (2)，并用 $H_h$ 的 $b$ 上盖给普通范数误差。按谱插值，
$$
 \||N|^{1/2} z\|
       \le\|z\|^{1/9}\||N|^{9/16}z\|^{8/9}
       \quad(z=H_h(x_{2n}-x_n)\ \text{或}\ bH_h(x_{2n}-x_n)),
$$
其中 $x_n$ 表 $C_n$ 真空向量的推进平均。$K$ 取足够大，使右侧为 $O(n^{-2})$。由 [自旋图 (1)](../commutator/spin.md) 得 $H_h x_n$ 在 $|J|^{1/2}$ 图范数 Cauchy。其余图项用 $[k,H_h]$、$[B,H_h]$、$[G,H_h]=0$ 和法向半阶界 (1) [有限窗](window.md)，只需有限阶原始群图收敛。$H_h$ 与 $e^{isb+itG}$ 强对易、$J$ 也与它强对易，故同样给搬运后的图收敛。$H_fH_g$ 项只需原始的 $b^2$ 图收敛。由此即将 (1) 两端分别传递。

## 支撑外移

上述极截断插值给出固定 Gaussian 宽度下 $H_h x$ 的 $|J|^{1/2}$ 图范数的多项式上盖。明确地，取支撑参数 $R$ 如 (2)，假定 $F$ 的有限组固定阶 Schwartz 半范数至多一。用固定尺度 $c/R$ 的小菱形分片，数目、各有限阶分片半范数及局域余量倒数均为 $R$ 的固定多项式上盖。按阶数固定的应力能量与群导数估计，上一段普通图误差常数是 $O_K(R^{m_K})$，这是由有限次应力作用得到的，$m_K$ 可随已选的 $K$ 增加。对 $C_n$ 的导数仍仅付 $n^{m'}$。从 $n\ge R^{m_1}$ 开始比较，以保证支撑余量，较低起步项也至多损失 $R$ 的固定幂。对二幂差求和并用齐次性，即有
$$
    \||J|^{1/2}H_h x\|
       \le C R^{m_2}\sum_{\text{有限组}} p_i(F)                     \tag{3}
$$
其中 $p_i$ 是固定阶半范数。故对楔边界平坦并在无穷远迅降的 Schwartz 窗，用 $[-R,-1/R]\times[1/R,R]\times[-R,R]$ 及其固定倍数作平滑二幂分割，分割差在每个所需半范数下为任意次幂小。使用 (3) 求和即得开头的延拓。全程未要求不动用 Gaussian 时存在类似的几何一致图上盖。
