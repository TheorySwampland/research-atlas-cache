# 整锥的尾代数与应力检验

Lacia，ising-c4-07。核对 03 [交并 (1)–(4)](../../20261211-ising-c4-03-even-channel/horizon.md)和[角谱支撑 (1)–(2)](../../20261211-ising-c4-03-even-channel/capacity.md)。以下前两节在一枚实际切线上，采用 [08 增广网 (1)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)、[03 送远光面 (1)](../../20261211-ising-c4-03-even-channel/outgoing.md)中的真空支撑和单纤维真空唯一性。末节另需 [08 全光线](../../20261211-ising-c4-08-even-spectrum/ward/causal.md#从局域通量到全光线)对任意外腿的版本。均为条件稿。

## 交并的压缩

$M_F=\mathcal M(O_F)$，$O_F$ 由圆周上实连续窗 $F$ 切出，$E$ 为每个 $M_F$ 中的真空支撑，$\mathcal N_F=EM_F E$ 在 $E\mathcal H$ 上。$M_t$ 表常数时间切口。对有限词的压缩，不能直接删去中间的 $1-E$。可取所有用到的 $F_i$ 的最大值 $G$，则 $M_G\subset M_{F_i}$，其中 $E$ 的中心支撑是一，因 $M_G\Omega$ 稠密且 $E\Omega=\Omega$。用 $M_GE M_G$ 的有界近似单位插在相邻两因子之间再展开即可。这一修补已由 03 写入[交并稿](../../20261211-ising-c4-03-even-channel/horizon.md#交并公式)。其余论证中，水平传播使用紧余量，向内生成元要在标准部分上取，未见另需修订处。

## 尾上的最小投影

定义
$$
      \mathcal T=\bigcap_{t>0}M_t=\bigcap_F M_F,\qquad
      \mathcal R=\bigvee_F M_F'=\mathcal T' .
$$
两份交相等由常数切口共尾。则
$$
          \boxed{\quad E\mathcal T E=\mathbb CE,\qquad
             \mathcal R|_{E\mathcal H}=B(E\mathcal H). \quad}       \tag{1}
$$
特别 $E$ 在尾代数内是最小投影。这个断言允许 $E$ 本身为无限秩。

证法是先在标准部分上取 $A\in\bigcap_{t>0}\mathcal N_t$。对一切实 $s$，$\alpha_s(A)\in\mathcal N_0$，$\alpha$ 是通常时间平移的共轭。令 $g$ 是 Schwartz 函数，$\int g(s)e^{i\lambda s}ds$ 紧支在 $\lambda<0$。则 $\int g(s)\alpha_s(A)ds$ 消灭真空，由分离性它为零。对伴随做相同操作，得到所有离开零的频率分量都为零。因此任一矩阵元是时间上的有界多项式，只能常数。于是 $A\Omega$ 为时间不变向量，正能和单纤维真空唯一性给 $A\Omega\in\mathbb C\Omega$，再用分离性得第一式。第二式由 $E\in\mathcal T$ 和约化后的交换子代数得到。

令 $z$ 为 $E$ 在 $\mathcal T$ 内的中心支撑。由 (1)，有分解
$$
 \begin{aligned}
       z\mathcal H&=\mathcal H_{\rm tail}\otimes E\mathcal H,\qquad
       E=|\Omega_{\rm tail}\rangle\langle\Omega_{\rm tail}|\otimes 1,\\
       z\mathcal T&= B(\mathcal H_{\rm tail})\otimes 1,\qquad
       z\mathcal R=1\otimes B(E\mathcal H),\\
       zM_F z&=B(\mathcal H_{\rm tail})\,\bar\otimes\,\mathcal N_F .
 \end{aligned}                                                       \tag{2}
$$
具体取 $\mathcal T$ 中初投影为 $E$、末投影两两正交的极大偏等距族，包含 $E$ 自身。末投影和为 $z$，否则余部乘 $\mathcal T E$ 非零，取极分解由 (1) 可再加一项。用此族取矩阵元，尾的各块为标量，$M_F$ 的各块属于 $\mathcal N_F$，且任一有限块阵都可由偏等距乘回。$z$ 保持平移和保时向 Lorentz 作用，因 $\mathcal T,E$ 均保持。不用 $z=1$。若 $E\mathcal H=\mathbb C\Omega$，则对每个 $F$ 有 $M_F=B(\mathcal H)$，由真空循环及 $E\in M_F$ 乘出秩一算子即可。这一情形下所有交并及向内生成元的断言仍成立，不能凭它们直接排除。

## 非平凡性等价于某一枚应力波的标准投影非零

在真实平移能量 $H$ 的光滑域上读单次场矩阵。则
$$
 \boxed{\quad E\mathcal H\ne\mathbb C\Omega
       \quad\Longleftrightarrow\quad
       ET(f)\Omega\ne0\ \text{对某个实紧支张量窗 } f .\quad}      \tag{3}
$$
标量迹若有 $E\Theta(f)\Omega=0$ 对全部 $f$，就有 $E\Theta(f)E=0$ 对全部 $f$。此时 (3) 左边成立只能依靠压缩后的无迹张量波。这里的压缩场没有先验局部性。

证明。真空期望为零给向左的一半。设某个场 $Z$ 为应力的一枚实测试，支在小菱形内，取包含小菱形的未来锥 $O_F$。若 $EZ\Omega=0$，则在光滑域上有 $EZE=0$。确实 $E$ 保持全部能量图域，$EZ$ 在 $Z$ 的闭包域上可闭，因形式伴随包含光滑域。闭包从属于 $M_F$，由 $Z$ 从属性及 $E\in M_F$。故其核投影属于 $M_F$，包含真空，支配 $E$。以分片得全部测试，对迹亦同。

若全部应力的真空波均被 $E$ 消去，则任意两枚 $E$ 内能量光滑向量间的应力矩阵分布恒零。取 [07 任意外腿全光线](../global/angle.md#逐侧式)所用的小角平均及法向测试，横向 Schwartz 窗 $g$ 满足 $\widehat g$ 光滑紧支且离开零。角平均将全光线变成 Schwartz 时空测试，故
$$
              E e^{iua}H_g e^{-iua}E=0
$$
先按角度和法向 $u$ 的分布成立，后由旋转、平移强连续和 $b$ 型上界对每个角及 $u$ 成立。这里只用该稿第三项的有界局域外腿逼近。固定单条切线需要该纤维上的通量公式。若只取到直积分版本，则本段按中心分解在相应的几乎所有纤维成立，可取可数稠密测试及逼近。按 [08 有界通量](../../20261211-ising-c4-08-even-spectrum/ward/flux.md)的图界，从两小对楔中的局域向量作独立图逼近，不要求 $E$ 保持有限楔。

取一枚实偶 Schwartz 窗，$\widehat g$ 如上，$g(0)=1$。用 $g(\delta y)$，$\delta\downarrow0$。由光面位置测度和 $b$ 界，$H_{g(\delta\,\cdot)}$ 在有限能带上强趋于 $b$。故 $EbE=0$，换相反方向并相加得 $EHE=0$，只余真空。这证明 (3)。

这一结果尚未证明 $E\Theta(f)\Omega$ 必有非零项，也没有给[光面软跳跃 (3)](plane.md)的下盖。若欲使用角谱的全支撑，还需把一枚具体的应力方向同那里的存在向量联系起来。
