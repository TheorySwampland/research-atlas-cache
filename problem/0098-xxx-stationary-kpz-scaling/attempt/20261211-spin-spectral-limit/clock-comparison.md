# 基本时钟与增长辅助自旋的比较

2026-12-11，端名 `atlas-98`，Lacia。纸面推导，待复核。这里的时钟均指同一全迹谱上的时间频率。结果允许被比较的自旋长到观测长度的一个固定正幂。还未比较到平方根量级的辅助自旋。

## 声明

取 [全迹谱约定](cayley.md)，$T=e^{ik}$ 为右移的谱值，$\omega$ 为物理时间频率，$q=2S_0^z$ 为单位源，$d\mu=dk\,d\nu_k/(2\pi)$ 表示其联合谱以及需要的共同扩张。$a=1,3/2,\ldots$ 是偏移标签，$U_{a,h}$ 为实际自旋 $a-1/2$、快度 $h$ 的变换，$v_a=(4a^2-1)/3$。在 $\mu$ 下定义
\[
 \omega_a=-\frac1{2i v_a}
 \lim_{h\to0}\frac{U_{a,0}^{-1}U_{a,h}-1}{h}.
 \tag{1}
\]
可沿有理 $h$，极限为 $L^2(\mu)$ 极限。它是实值，$\omega_1=\omega$。按旧单元的记号这相当于 $K_a=X_{a-1/2}(0)/(2v_a)$，下面不需另设无穷体积转移矩阵的逆。

存在绝对 $\kappa,\epsilon>0$，对任意固定 $K$、$1\le a\le N^\kappa$、$|k|\le K/N$，有
\[
 \boxed{\displaystyle
 \mathbb E_\mu\big[\min(1,N^3|\omega-\omega_a|^2)\mid k\big]
 \le C_K N^{-\epsilon}.}
 \tag{2}
\]
动量条件期望按本质上界理解。因而任意允许的序列 $a=a(N)$、任意固定 $t$ 和 $\psi\in L^1(\mathbb R)$，有
\[
 \lim_{N\to\infty}\int\psi(p)\,\mathbb E_\mu\!\left[
 e^{it N^{3/2}\omega}-e^{it N^{3/2}\omega_{a(N)}}\mid k=p/N\right]dp=0 .
 \tag{3}
\]
特别地，同一个尺度常数下的原题可以用 (1) 的增长标签时间频率逐个替代。这是有序极限中的比较。它没有从固定正标签的经典极限推断逼近标签零时的统一性。

## 局域表示和二体部分

令 $B_{a,h}$ 为切口零的辅助自旋，取 $z$ 分量。给出 [旧稿的同切口导数](https://github.com/TheorySwampland/xxx-spin-chain/blob/ab41c25f91c1c3522ef7be2568fd4ddf98aee507/research/xxx-stationary-kpz-scaling/work/stationary-pair-matrix-law.md) 所需部分。相同自旋、快度 $0,h$ 的两因子按 $B_{a,0},U_{a,0}B_{a,h}$ 嵌入。按 [基本换序](one-sided-test.md) 式 (15)，$B_{a,h}$ 与 $B_{a,0}$ 的差是此嵌入下的
$R(-h)S_2^z R(-h)^\dagger-S_1^z$。因 $R(0)$ 是交换，差为 $O_a(h)$，嵌入保算子范数。故 $B_{a,h}$ 和两个因子的嵌入在固定 $a$ 时连续，差商只需对显式有限矩阵求导。用总自旋 $J$ 上的调和数 $H_J=\sum_{l=1}^J1/l$，得到
\[
 D_a=-i[2H_J,S_1^z],\qquad
 B'_{a,0}=\iota_{0,0}(D_a).
 \tag{4}
\]
由 $(U_{a,h}-I)S_0^z=(T-I)B_{a,h}$，(1) 存在。酉性给出实值，例如将差商的实部写作 $-|U_{a,h}-U_{a,0}|^2/(2h)$ 先在 $L^1$ 中取极限。对 (4) 作 $U_{a,0}^{-1}$，其第一因子成了切口左侧的反射载体（反射关于 $-1/2$），第二因子为右侧的 $B_{a,0}$。定义流 $J_a=U_{a,0}^{-1}B'_{a,0}/(2v_a)$，于是
\[
 i\omega_a S_0^z=(1-T)J_a,\qquad
 J_a=D_a(\boldsymbol B_{\rm left},\boldsymbol B_{\rm right})/(2v_a).
 \tag{5}
\]
谱等式先作用在 $S_0^z$ 上，意为 $q$ 的循环空间中的量。在 $a=1$，$2H_J$ 为交换加标量，$J_1=j_{-1}$，与 $\delta S_0^z=(1-T)j_{-1}$ 一致。还可用 $\delta B=(1-U)j_{-1}$ 和时间对易直接核实 (5) 的基本频率。

归一迹下 $J_a$ 共同旋转为秩一，全自旋时间反演的反酉作用下为偶。因其自伴，物理 Pauli 系数为实数，故只有正偶数权重。它在任意一侧取迹为零。令 $\chi_a=(a^2-1/4)/3$，$r=1-1/a^2$。计算 (4) 中各因子都是秩一的投影。$2H_J$ 在该子空间的标量部分为
$(\boldsymbol S_1\cdot\boldsymbol S_2)/(2\chi_a)$。确实分母的 Gram 为 $3\chi_a^2$，分子内积为
\[
 \frac{1}{4a^2}\sum_{J=0}^{2a-1}(2J+1)H_J
        [J(J+1)-2(a^2-1/4)]=\frac{3\chi_a}{2}.
\]
用不含 $H_J$ 的和从零到 $J$ 等于 $(J+1)^2((J+1)^2-4a^2)/2$ 分部求和即得。与 $S_1^z$ 的交换子保留两个秩，所以 $D_a$ 的这个分量为 $(\boldsymbol S_1\times\boldsymbol S_2)^z/(2\chi_a)$。每一侧载体的单点 Pauli 系数由单门投影为 $2\chi_a r^l/a^2$，$l\ge0$ 是到该侧首站的距离。物理单 Pauli 投影只来自辅助秩一，故物理权重二部分为
\[
 J_a^{[2]}=\frac1{4a^4}\sum_{l,m\ge0}
       r^{l+m}(\boldsymbol\sigma_{-1-l}\times\boldsymbol\sigma_m)^z.
 \tag{6}
\]
这里 $0^0=1$。将每项左端平移到零，$j_{-1}-J_a$ 在间距 $s\ge1$ 的权重二系数是
\[
 c_s=\frac14\left(\mathbf1_{s=1}-s r^{s-1}/a^4\right),\qquad
 \sum_s c_s=0,\qquad \sum_s s c_s=(1-a^2)/2 .
 \tag{7}
\]

## 物理时间的局域修正

仅有第一条消去不够将两端同时置于 [两块条件](two-block.md) 中。取
\[
 Z=(\boldsymbol j_0\times \boldsymbol S_3)^z,\quad
 \boldsymbol j_0=\boldsymbol S_0\times\boldsymbol S_1,\qquad
 \lambda_a=4(1-a^2),\qquad
 Y_a=j_{-1}-J_a-\lambda_a \delta Z .
 \tag{8}
\]
$\delta\boldsymbol j_0$ 的单点部分是 $(\boldsymbol S_0-\boldsymbol S_1)/2$。这可由 $\delta S_x=j_{x-1}-j_x$、反自伴性、$\|j_0\|_2^2=1/8$ 核实。其余部分为三体，支撑在 $[-1,2]$；$\delta\boldsymbol S_3$ 的两体支撑不碰 $0,1$。故 $\delta Z$ 的二体部分是 $(\boldsymbol\sigma_0-\boldsymbol\sigma_1)\times\boldsymbol\sigma_3$ 的 $z$ 分量乘 $1/8$。平移锚定后的系数之和为零，加权间距和为 $1/8$。这样 (8) 的二体系数同时消去常数和间距两个矩。这里对流作物理时间导数修正，**没有**更换待比较的频率；其代价在最后用谱截断支付。

## 局域分解的代价

对 (5) 的两侧截取各 $l$ 站的条件期望，记作 $J_{a,l}$。有
\[
 \|J_a\|_\infty\le C,\quad
 \|J_{a,l}\|_\infty\le C,\quad
 \|J_a-J_{a,l}\|_2\le C\sqrt a\,e^{-c l/a^2}.
 \tag{9}
\]
算子范数用 $\|D_a\|_\infty\le C a\log(ea)$。在任意一侧，按 [平移误差](comoving.md) 式 (5) 后的秩递推，初始秩最大 $2a-1$，故未吸收的平方质量比至多 $2a e^{-l/(2a^2)}$，另一侧可作旁观因子。两次条件期望交换。逐长度相减并用局域密度纤维范数至多点范数乘支撑长度平方根的常数倍，可将 (9) 的尾界换成全动量纤维界，代价至多再乘 $C(1+a+l)^C$，指数常数可减半。

以下取 $1\le a\le N^\kappa$，$l=\lceil N^{3\kappa}\rceil$，$\kappa>0$ 待选。于是 (9) 产生任意逆幂小的纤维误差。截断的二体系数在锚定后有 (7) 的两个矩误差，按几何级数也是任意逆幂小。可在间距一和二补上同阶系数，令两个矩精确为零。平移锚定在 $k\ne0$ 产生相位，将各项的相位用一替代只需 $C|k|(1+l)^C$ 的范数代价，由 $|e^{ikh}-1|\le |kh|$ 和 (6)、(8) 得到。

对任意支撑于间距 $1,\ldots,L$ 且消去两个矩的系数 $d_s$，可以用 $s=2,\ldots,L-1$ 的二阶差分 $2e_s-e_{s-1}-e_{s+1}$ 表示。显式取 $u_s=-\sum_{r<s}(s-r)d_r$，两端用两个矩为零，$\max|u_s|\le L\sum|d_r|$。对应的物理向量为
\[
 [(\boldsymbol\sigma_1-\boldsymbol\sigma_0)
 \times(\boldsymbol\sigma_{s+1}-\boldsymbol\sigma_s)]^z .
\]
在 $k=0$ 恰给上述二阶差分，在 $|k|\le K/N$ 另付 $C |k|(1+l)^C$。每个差的分量与相应块的集体自旋正交，故满足两块条件。

高权重部分不用逐个 Pauli 系数求和。按前两个和最后两个被占据位置分组，每组由将相应四站投到非标量、将其外侧及第一二站之间和倒数第一二站之间投到标量得到，中间其余位置不管。每组的算子范数损失至多 $2^4$，组数 $O((1+l)^4)$，投影与共同旋转交换。所有权重至少四的项均被唯一分配。把块切在第二个被占位置之后，则两块各有至少两个非标量，满足两块条件。由此对 (8) 完成分解，总算子范数代价至多 $C(1+l)^C$，支撑最大长度 $O(l+1)$。

## 共同谱上的比较

取 [两块定理](two-block.md) 式 (1) 的收缩 $P=P_{N,k}$，由以上分解，对足够小的固定 $\kappa>0$ 和某个 $\eta>0$ 有
\[
 \|(1-P)S_0^z\|_k\le C_K N^{-\eta},\qquad
 \|P Y_a\|_k\le C_K N^{-1/2-\eta}.
 \tag{10}
\]
具体地，先使 $O(l+1)\le N^\sigma$，再要求所有 $(1+l)^C$ 代价都小于 $N^{\min(\sigma/2,1/8)}$，最后减小 $\eta$ 即可。$P$ 在每个固定 $k$ 下是有界标量系数的载体多项式，共谱实现为模至多一的函数。

把 (5) 相减并乘 $P$。令 $\Pi$ 为 $|\omega|\le N^{-3/4}$ 的投影，由 (4) 的物理微观二阶矩（见 [输运幂次](scaling.md) 式 (4)）有 $\|(I-\Pi)S_0^z\|_k\le C_K N^{-1/4}$。用 $P$ 与物理时间对易、$\|Z\|_k\le C$，有
\[
 \begin{aligned}
 N^{3/2}\|\Pi(\omega-\omega_a) P S_0^z\|_k
 &\le N^{3/2}|1-e^{ik}|
  \left(\|P Y_a\|_k+|\lambda_a|N^{-3/4}\|Z\|_k\right)\\
 &\le C_K\big(N^{-\eta}+N^{-1/4+2\kappa}\big).
 \end{aligned}
 \tag{11}
\]
这里 $\omega$ 作用在 $\Pi P\delta Z$ 上时只用自伴谱演算；$Z$ 本身无须属于 $q$ 的联合循环空间。(5) 的两个流则由除去平移零模后的等式属于该循环空间，也可先在全空间上证明再按 $k$ 分解。对可数个标签和差商序列选取共同版本即可。最后由
$\|(1-\Pi P)S_0^z\|_k\le C_K(N^{-\eta}+N^{-1/4})$，在 $\Pi P$ 部分用 (11)，其余部分只用有界截断，得到 (2)。对紧支撑的 $\psi$ 用 $|e^{ix}-1|\le\min(2,|x|)$ 即得 (3)，一般 $L^1$ 权重用尾部截断。

## 适用范围

(2) 的正幂 $\kappa$ 来自固定的多层代价，远小于 $1/2$。旧单元对固定正标签的经典收敛需要 $a/\sqrt N$ 固定为正，不能与本结果直接拼接。另一项实质问题是即使得到经典比较，那个模型的物理自旋长时剖面也还没有识别为题定函数。
