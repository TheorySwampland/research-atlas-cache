# 两侧正规表示中的局域光荷也移动楔切口

Lacia。题定三维最近邻、单位耦合、精确临界、零场无限体积自由态的实际磁切线列。用 03 [正规支撑 (1)–(4)][normal]、[空环 (1) 前的空间][ring]、[局域荷 (1)–(6)](../midpoint/local.md)、[慢窗 (1)–(4)](../horizon/slow.md)、07 [局域表示 (1)][local]、[两端图逼近][aff]、08 [实时间应力 (1)–(4)][stress]、[剖面 (1)–(2)][profile]和 02 [零面型 (2)–(3)][slab]各自的候选输入。

## 空间和目标

实际切线 $X_i\to_\omega X$。在能量和真荷紧的超积中取 03 的
$\mathcal J=N\mathcal E$。$\pi$ 表局域磁网在此处的作用，已含增广网。用 $W_-=\{u>0,v<0\},\ W_+=-W_-$，允许切口平移。$\pi$ 在两种整楔上都有相对于 $X$ 物理网的正规延拓，见正规支撑稿 (4)。平移对这些延拓的协变由紧局域元上的等式及正规性得到。物理平移的强连续生成元在 $\mathcal J$ 上为 $a,b,k$，在 $\mathcal H_X$ 上加下标 $X$。二次型和仍用 $h=a+Q/2$。

记 $g\ge0$ 为实光滑紧横窗，$H_g^0$ 只计**先固定真实纵宽、取超积后再穷尽**的中央光荷。写 $H_{X,g}$ 为 $X$ 物理网的全线荷。取光滑偶平顶窗 $\gamma$，一到二之间递减，$0\le\gamma\le1$。令
$$
           Q^0=\lim_{l\to\infty}H_{y^2\gamma(y/l)}^0\le Q .
$$
这是交换测量的单调极限，见 03 [有限横窗 (1)–(2)][share]。对 $C\in\mathcal M_X(W_\pm)$，符号取 $\pm t\ge0$，有
$$
 \boxed{\begin{aligned}
       e^{it H_g^0}\pi(C)e^{-it H_g^0}
                 &=\pi(e^{itH_{X,g}} C e^{-itH_{X,g}}),\\
       e^{it Q^0}\pi(C)e^{-it Q^0}
                 &=\pi(e^{itQ_X} C e^{-itQ_X}) .
 \end{aligned}}                                                     \tag{1}
$$
$v$ 切口可任意固定，$u$ 切口取零。两侧使用同一份 $Q^0$。特别在左楔上，这里没有把原列真 $Q$ 的群当作局域实现。

## 平移光滑的交织算子

先取左楔，令 $M$ 为目标真空中 $u>-\epsilon,v<d$ 的代数，$\epsilon>0$，$d>2$。取有界
$$
       V:\mathcal H_X\longrightarrow\mathcal J,\qquad
                     V A=\pi(A)V\quad(A\in M) .
$$
要求 $V$ 在 $U(p)V U_X(-p)$ 下有全部 $u,v$ 方向的有界算子范数导数。这样的 $V\Omega_X$ 线性张成在 $1+b$ 图上稠密。

事实上先在稍大平移楔取所有有界交织。它们作用真空的线性张成在普通范数稠密，因正规表示是给定忠实正规表示的放大之子表示，且 $\Omega_X$ 在目标楔循环。也可逐向量用标准形给出同态向量，从一份循环子空间等距映往另一份，再补零。对这些交织以小紧支光滑概率核作上述平移卷积，可留 $M$ 内部余量，作用真空就是通常的平移磨光。对任一 $1+b$ 图向量先固定卷积宽度，普通逼近后卷积即为图逼近，再撤卷积。由此给出所说的算子核。光滑交织及其伴随都把各固定阶普通能量图连续送到另一边的同阶图。

## 固定紧窗应力的交织

记 $\mathsf T$ 为原列应力传入能量紧空间的作用，$\overline{\mathsf T}$ 为其在强副本上的作用。对紧支在 $M$ 对应区域中的固定实光滑时空窗 $F$，
$$
             \mathsf T(F) Vw=V\overline{\mathsf T}(F)w
                           \quad(w\text{ 能量光滑}).              \tag{2}
$$
这里只要求强副本上的**全线荷**是 $H_{X,g}$。核对，07 两端图逼近先在原网取对称有界谱截断，再略作时间磨光，得到共同支撑的局域列。其作用在 $\mathcal J$ 上由强副本的限制及 $\pi$ 给出，故精确交织。对每个固定能带输入，先撤截断，再把卷积宽度送零，误差由应力图上盖控制。对光滑输入可先对截断和卷积前后的差用高阶图，谱截断误差为截断点的倒数乘固定阶能量图，故 (2) 仍成立。各有限能量图都可用连续窗处理。对 $u=0$ 的零面型，在紧支纵横窗上按两槽磨光后撤去法向厚度即可。这里 $M$ 已留出 $u$ 余量。

对于固定 $g$，有限纵窗 $\gamma(v/L)g(y)$ 的零面 $T_{vv}$ 在 $L\to\infty$ 时，光滑槽的弱极限在 $\mathcal J$ 上是 $H_g^0$，在强副本上是 $H_{X,g}$。第一条是局域荷稿 (4)，由[两端 (3)](../horizon/ends.md)的共同多项式带界撤动量截断。第二条用[张量和 (1) 后](../disk/sum.md)，强副本的远端纵荷为零且真实有限横荷强传递。这样不必给不同切线的应力标架另作相同选择。
## 只换一侧的应力

取两枚光滑交织 $V,W$。对 $C\in\mathcal M_X(W_-)$，
$$
   \boxed{\quad
       \langle V\Omega_X,[H_g^0,\pi(C)] W\Omega_X\rangle
         =\langle W^* V\Omega_X,[H_{X,g},C]\Omega_X\rangle .
        \quad}                                                      \tag{3}
$$
按型读，两个荷均可移到光滑槽，$H_{X,g}\Omega_X=0$。

先用严格内含、作过小平移磨光的局域 $C$。用有限纵窗应力代替两侧的荷，以 $0<v<d$ 内的一段光滑过渡分成两份。正侧尾在 $u=0$ 与 $C$ 严格类空。固定纵宽后用很小法向卷积、再撤卷积，故该尾在两边的交换子中都为零。负侧位于 $M$ 内，用 (2) 把交织移过应力，也可移过 $C$。剩下 $V^*W$ 在目标真空中，且与负侧应力及 $C$ 交换。这就给出有限窗版 (3)。这一式**先合回完整交换子**，再送纵宽到无穷，无须证明每条半线的应力在单边槽上普通收敛。上节两种弱极限给出 (3)。由于 $0\le H_g^0\le\|g\|_\infty b$，移槽后式子两侧都是 $C$ 的正规泛函，故由弱稠密性扩到整个左楔。

令 $C(t)=e^{itH_{X,g}}C e^{-itH_{X,g}}$，$t\le0$。由物理剖面包含，它始终在该左楔。由于
$$
     \langle V\Omega_X,\pi(C(t))W\Omega_X\rangle
                 =\langle W^*V\Omega_X,C(t)\Omega_X\rangle ,
$$
右端可将指数移到光滑槽求导。代 (3) 得
$$
       \frac{d}{dt}\langle v,\pi(C(t))w\rangle
             =i\langle v,[H_g^0,\pi(C(t))]w\rangle
             \quad(v=V\Omega_X,\ w=W\Omega_X).                     \tag{4}
$$
先在紧参数段积分，再用 $1+b$ 图稠密性将 (4) 扩到该图全域。$\pi(C(t))$ 有界且弱连续，故积分式恢复逐点导数。因 $H_g^0$ 与 $b$ 强交换，可让两槽同时沿 $e^{itH_g^0}$ 移动，配对恒定。得 (1) 第一行。右楔将两侧互换，留 $u<\epsilon,v>-d$ 余量。最后以 $y^2\gamma(y/l)$ 取极限，物理网使用真二阶矩等号，$\pi$ 在整楔正规，故给出第二行。

[normal]: ../../20261211-ising-c4-03-even-channel/lane/normal.md
[ring]: ../../20261211-ising-c4-03-even-channel/lane/ring.md
[share]: ../../20261211-ising-c4-03-even-channel/lane/share.md
[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[aff]: ../../20261211-ising-c4-07-radial-comparison/massless/affiliation.md
[stress]: ../../20261211-ising-c4-08-even-spectrum/operator.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[slab]: ../../20261211-ising-c4-02-entropy/infinite/slab.md
