# 角型的优化与光面迹的低阶界

采用[真长度联络型 (1)–(8)](../ward/connection.md)、[光面迹 (2)](../charge/flux.md)、[压力判据 (1)](../charge/criterion.md)及 02 [质量余弦的有限传播](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)为候选前提。以下是闭型层面的等价定理，允许中心总质量无穷。这里没有假定 $C$ 已是算子，也不要求 $i[A,C]$ 有界。用于远离的两簇时，物理压力的相加和低长度投影的消失另行验证。

## 精确等价

写 $H=\mathsf M^2,\ \kappa=\Lambda^2$，真长度为 $\lambda>0$，质量型 $h(\psi)=\|\mathsf M\psi\|^2$。在角空间 $\mathcal N$ 写 $\mathcal V=\operatorname{Dom}\sqrt{1+A}$。内积对第二槽线性。令
$$
 \begin{gathered}
   P_\xi=A+2\xi C+\xi^2 I\quad\text{按型},\\
   R(u)=\inf_{\xi\in\mathbb R}P_\xi[u]
        =A[u]-|C[u]|^2/\|u\|^2\ge0,\qquad R(0)=0,\\
   K(u,v)=i\{C(Au,v)-C(u,Av)\},
            \qquad u,v\in\operatorname{Dom}(1+A)^{3/2}.
 \end{gathered}
$$
$R$ 只是一份二次齐次读数，未当成线性算子的二次型。$P_\xi$ 同时表示该闭型的自伴算子。取任意 $a,b\ge0$。以下两条等价，常数如式中所示。
$$
 \boxed{\begin{aligned}
      |K(u,u)|&\le a R(u)+b\|u\|^2
             &&(u\in\operatorname{Dom}(1+A)^{3/2}),                 \tag{1}\\
      |\mathcal J(\psi,\psi)|&\le 4a h(\psi)+4b\|\Lambda^{-1}\psi\|^2
             &&(\psi\in\mathscr D).
 \end{aligned}}                                                     \tag{2}
$$
$\mathscr D$ 为[压力判据](../charge/criterion.md)中有紧正长度支撑、属于全部质量幂域的波。具体地
$$
     \mathcal J(\psi,\psi)
       =2\Re\langle H^2\psi,\kappa\psi\rangle
          -2\langle H\psi,\kappa H\psi\rangle+8h(\psi).
$$
(1) 也可只在其所列域的任一图核检验。特别若 $i[A,C]$ 是范数为 $b$ 的有界算子，可取 $a=0$。用于双簇消项时，可对任意 $a>0$ 分别给出有限 $b=b(a)$。相反，一旦取得 (2) 的零值，(1) 就给全角图核上的零交换子，可直接使用[紧交换子定理](../pencil/compact.md)中的 $K=0$ 情形，包括该稿末节的中心缩减。

## 压力的 Fourier 表示

令 $x=\log\lambda$，$\mathcal T v=\lambda^{1/2}v(x)$。令 $\mathfrak q$ 为[联络稿](../ward/connection.md#对数长度上的闭型)的对数闭型，$Q$ 为其非负自伴算子。本页 $Q$ 只表示此算子。它与光面几何记号中的 $Q$ 不同。记 $p=-i\partial_x$，傅里叶变换取酉规范。$Q$ 在 Fourier 侧是 $P_\xi$ 的直积分。还有闭型图上的 Hermitian 配对
$$
    \mathfrak s(w,v)=\int_{\mathbb R}(C+\xi I)
                           (\widehat w(\xi),\widehat v(\xi))\,d\xi .
$$
这是合法的，因为对每个实 $\xi$，$P_{\xi+t}\ge0$ 对所有实 $t$ 给
$$
          |(C+\xi I)[u]|\le\|u\|\sqrt{P_\xi[u]} .
$$
用极化即在 $1+P_\xi$ 的平方根图上有一致的连续界。此处不把 $\mathfrak s$ 拆成两个分别有界的型。

对 $\psi$ 支在紧正长度带且 $\psi\in\operatorname{Dom}H^{3/2}$，记 $v=\mathcal T^{-1}\psi$。有 $v\in\operatorname{Dom}Q^{3/2}$。反过来，对任意紧支 $v\in\operatorname{Dom}Q^{3/2}$，$\mathcal T v$ 在上述域中。确实由有限传播，$H\psi$ 的长度支撑不超过 $\psi$ 的支撑。对紧带测试，令 $w=\mathcal T^{-1}H\psi$，则
$$
                          Qv=e^{2x}w .                               \tag{3}
$$
按闭型定义，紧支图测试已为 $\mathfrak q$ 的核，故等式给 $v\in\operatorname{Dom}Q$。$w$ 在 $\mathfrak q$ 域，乘以局部光滑函数仍在其中，故 $v\in\operatorname{Dom}Q^{3/2}$。逆向同理。$Qv$ 仍有相同的支撑，由异带型为零即可。把物理质量图的任意测试先乘一枚在所用带邻域为一的正长度紧支窗，不改变配对，这也排除了零长度子空间留下的附加项。因此 (3) 的逆向验证使用整个物理质量图。

在 $\operatorname{Dom}H^{3/2}$ 上把 $\mathcal J$ 首项解释为 $2\Re h(H\psi,\kappa\psi)$，其中 $h(\cdot,\cdot)$ 为质量型。其余两项不变。$h(H\psi,\kappa\psi)-\langle H\psi,\kappa H\psi\rangle$ 等于
$$
  \mathfrak q(w,e^{2x}v)-\mathfrak q(e^{2x}w,v)
       =-4\langle e^{2x}w,v\rangle-4i\mathfrak s(e^{2x}w,v).
$$
右式可先在紧支、$x$ 光滑的角图向量上对 $p^2+2p C+A$ 分部。一般的紧支 $\mathfrak q$ 图向量由 $x$ 上小的光滑卷积在同一图中逼近，卷积后单独的 $p$ 导数存在，从而也有角图正则性，见联络稿的 Fourier 界。所有乘子可取同一紧带延拓。由 (3)，第一项取两倍实部恰消去 $8h(\psi)$。所以
$$
 \boxed{\quad
    \mathcal J(\psi,\psi)
       =-4\int_{\mathbb R}K_\xi(\widehat v(\xi),\widehat v(\xi))\,d\xi,
 \quad
    K_\xi(u,u)=i\{C(P_\xi u,u)-C(u,P_\xi u)\}.
       \quad}                                                       \tag{4}
$$
这里 $u\in\operatorname{Dom}(1+P_\xi)^{3/2}$。$P_\xi u$ 和 $u$ 均在 $\mathcal V$。积分的连续界来自用 $C+\xi I$ 替代 $C$ 后的 $\mathfrak s$ 图界，附加的 $\xi$ 项逐频率相消。全过程不需 $C u$ 先有 Hilbert 代表。

## 从物理图到全部角图

假设 (2)。用质量余弦的小时间光滑卷积将 $\operatorname{Dom}H^{3/2}$ 的紧正长度波逼近为 $\mathscr D$ 波，长度带只需放大固定小量。$\mathcal J$ 在同一带的这个图中连续，故 (2) 对全部这些波成立。因
$$
             \|\Lambda^{-1}\psi\|^2=\|v\|_{L^2(dx)}^2,\qquad
                          h(\psi)=\mathfrak q(v),
$$
(4) 给全部紧支 $\operatorname{Dom}Q^{3/2}$ 波的相应积分不等式。

这些紧支波是 $\operatorname{Dom}Q^{3/2}$ 的图核。说明原因。对数闭型的局部乘子公式给
$$
      \tfrac12[f,[Q,f]]=|f'|^2
$$
对任意实光滑有界且一阶导数有界的 $f(x)$ 按型成立，先在紧支上核验，用[联络稿 (5)](../ward/connection.md#对数长度上的闭型)的统一图界延拓。对 $\|f'\|_\infty\le1$，微分 $\|e^{t f} e^{-sQ}u\|^2$ 得
$$
          \|e^{t f}e^{-sQ}e^{-t f}\|\le e^{s t^2}.
$$
具体地，实部 $\Re\mathfrak q(z,e^{2tf}z)$ 等于 $\mathfrak q(e^{tf}z)-t^2\|f'e^{tf}z\|^2$。取 $f$ 为到初始区间的截断距离的光滑逼近并优化 $t$，得 $Q$ 在 $x$ 上的热传播界。由 02 [余弦传播证明](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)，$\cos(s\sqrt Q)$ 的传播距离不超过 $|s|$。固定小时间光滑卷积，先用底空间紧支波逼近再令时间窗趋于单位质量，得所述图核。于是积分不等式可延到全域。

在每个 $1+P_\xi$ 的平方根图上，$C$ 的型与 $\xi$ 局部一致连续。令 $R_\xi=(1+P_\xi)^{-1}$。对给定 $z\in\mathcal N$，$\xi\mapsto R_\xi z$ 在 $\mathcal V$ 中连续，直接用型的预解恒等式及紧参数上的统一图等价即可。取 $\widehat v(\xi)=\chi(\xi) R_\xi^2 z$，其中 $\chi$ 支在任意小实频段。因 $P_\xi R_\xi^2 z=R_\xi z-R_\xi^2 z$ 也在 $\mathcal V$ 连续，由 (4) 的积分不等式缩窗得到
$$
          |K_\xi(u,u)|\le a P_\xi[u]+b\|u\|^2
                   \quad\big(u\in\operatorname{Dom}(1+P_\xi)^{3/2}\big)
                                                                    \tag{5}
$$
对每个实 $\xi$ 成立。给定 $\xi$，先对 $u=R_\xi^2z$ 得式，再用其像在所列域中的图稠密性。反之 (5) 直接积分给 (2)。

## 优化频率

从 (5) 取 $\xi=0$ 或只从 (1) 出发，都有
$$
                   |K(u,u)|\le (a+b)\|u\|_{\mathcal V}^2 .
$$
故 $K$ 有唯一的 $\mathcal V$ 连续型延拓。一个重要结果是 $C$ 这时有 $\mathcal V\to\mathcal N$ 的连续对称算子代表。这里把[紧交换子证明](../pencil/compact.md#从型取得单位群)中的高低频估计改为图上有界的 $K$。记 $L=1+A$，$E_j=\mathbf1_{\{2^j\le L<2^{j+1}\}}$。相邻的三条带由 $|C[u]|\le\|u\|\sqrt{A[u]}$ 给块范数 $O(2^{j/2})$。若 $j\ge k+2$，$K_{jk}$ 的底空间范数至多 $(a+b)2^{1+(j+k)/2}$。用
$$
    C_{jk}=-i\int_0^\infty e^{-sL_j} K_{jk} e^{sL_k}\,ds
$$
即得 $\|C_{jk}\|\le 4(a+b)2^{-(j-k)/2}$。积分式由 $i(L_j C_{jk}-C_{jk}L_k)=K_{jk}$ 直接积分。另一侧取伴随。远带不等式在指标上按绝对可和核卷积，近带用有限重叠，得到所需图上盖。原型由有限谱窗稠密性恢复。

由于这个代表存在，$P_\xi$ 在每个频率的算子域都等于 $\operatorname{Dom}A$。确实 $u\in\mathcal V$ 时 $P_\xi u-Au$ 已有底空间代表，所以二者同时有或没有底空间代表。对 $u\in\operatorname{Dom}A$，有
$$
        i\{\langle P_\xi u,Cu\rangle-\langle Cu,P_\xi u\rangle\}
            =i\{\langle Au,Cu\rangle-\langle Cu,Au\rangle\}=K(u,u).
$$
只用 $P_\xi-A=2\xi C+\xi^2 I$，并对末项用 $A$ 谱窗逼近。因此 (5) 对每个 $\xi$ 恰是 $|K(u,u)|\le aP_\xi[u]+b\|u\|^2$ 在 $\mathcal V$ 上的延拓。取下确界就得到 (1)，反向也成立，证毕。

## 无穷中心的读法

若仅在有界中心支撑或有限测度中心片上证明 (2)，且常数一致，结论不变。取有限片 $E_n\uparrow S$，将测试乘中心投影 $Q_{\mathbf1_{E_n}}$，它同时约化 $H,\Lambda$，所以保持 $\mathscr D$、质量图及各项支撑。由强收敛取极限即可。这里的中心无需在角空间约化 $A,C$，也不要求固定角坐标处的中心表示对给定物理测度正规。仅当限制的中心片本身不变时，才按[有限不变片](center.md#有限不变片)作常角投影。

式 (2) 到 (1) 的方向也说明，若两簇的独立输入迫使所有紧正长度测试上的 $\mathcal J$ 消失，则完整的角型交换子已消失。单凭角窗有限维或物理总空间可分，均得不到这里的一致上界。另见[有限角共轭与 $W$](transport.md)。
