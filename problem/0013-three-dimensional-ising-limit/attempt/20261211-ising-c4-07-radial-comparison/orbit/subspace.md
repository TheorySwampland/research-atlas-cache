# 迹多项式闭空间约化所有光面位移

Lacia，ising-c4-07。采用 [08 的增广网 (1)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)、[凸剖面的外楔交 (3)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)、[实时间应力 (1)–(4)](../../20261211-ising-c4-08-even-spectrum/operator.md)、[全部切线上的伸缩搬运](../../20261211-ising-c4-08-even-spectrum/net.md)及其上游候选输入。以下取任意伸缩不变概率，用含中心的物理增广网 $\mathcal M$，记共同真空为 $\Omega$。本页的结论**不要求整锥等号**。

## 结论

取洛伦兹迹 $\Theta$。在整个直积分 Hilbert 空间 $\mathcal H$ 中取闭复子空间
$$
    \mathcal H_\Theta=\overline{\operatorname{span}}\{
            \Theta(f_1)\cdots\Theta(f_n)\Omega:
                   f_i\in C_c^\infty(\mathbb R^{1+2}),\ n\ge0\},
                  \qquad P=P_{\mathcal H_\Theta}.
$$
$n=0$ 表示真空。不要求在生成表中另乘中心函数。$P$ 约化 Poincaré 群、时空反射、几何伸缩和所有楔的模数据。对每个光面方向及每一实连续、至多二次增长的剖面 $g$，
$$
   \boxed{\qquad
             P e^{itH_g}=e^{itH_g}P\quad(t\in\mathbb R).
        \qquad}                                                     \tag{1}
$$
在正零向动量表示上，$P$ 还约化 $\mathsf M$、$\kappa$、$\mu(g)$ 和静止换轴。特别令 $J_j^\Theta=PJ_j$，$j=t,w,\ell$，则 $J_\ell^\Theta=J_\ell$，压缩后的两份剪切标号具有相同的常数平方范数 $D_\Theta$。若 $A>0$ 且正长度尾非零，则 $D_\Theta>0$。真实全光线公式、[完整向量式 (1)–(2)](../global/vector.md)、[02 的和式 (1)](../../20261211-ising-c4-02-entropy/sum.md)可按末节同时限制到 $\mathcal H_\Theta$。特别有
$$
   \boxed{\qquad
     \|\sqrt\kappa\, Z_1^\Theta\|^2=\pi_{\rm c}D_\Theta/4,
        \qquad Z^\Theta=Z=-\tfrac12 J_\ell 1
                                      \quad(\sqrt\kappa>0).
        \qquad}                                                     \tag{2}
$$

## 楔的局部子代数

$\mathcal H_\Theta$ 对协变群和反射不变，由真空不变及迹槽的几何换元。每个楔的模群与模共轭为几何变换，故均约化 $P$。以 $H$ 记普通时间能量，$\mathcal D_\infty=\bigcap_j\operatorname{Dom}(1+H)^j$。任意限定光滑紧时空窗的 $\Theta(f)$ 在 $\mathcal D_\infty$ 上图连续。所有迹多项式真空向量在 $\mathcal H_\Theta\cap\mathcal D_\infty$ 中按每个有限能量图范数稠密。具体先用共同时间平移的光滑紧卷积将 Hilbert 逼近改为图逼近，再在每个多项式向量上用有限和逼近卷积，最后送卷积到恒等。故 $\Theta(f)$ 及其形式伴随均将 $\mathcal H_\Theta\cap\mathcal D_\infty$ 送入 $\mathcal H_\Theta$。以这些向量测矩阵元，正交补在共同光滑域上也不变。因此
$$
               P\Theta(f)\xi=\Theta(f)P\xi\qquad(\xi\in\mathcal D_\infty).
$$
由于 $P$ 保持该域，它还约化从该域取的闭包。特别 $P$ 与这个闭包的有界极截断对易。这里没有假设应力窗的本质自伴性。

令
$$
           \mathcal N(W)=\mathcal M(W)\cap\{P\}' .
$$
则 $\overline{\mathcal N(W)\Omega}=\mathcal H_\Theta$。说明稠密性。所有支在楔内的局部迹窗的闭包从属于 $\mathcal M(W)$，可先只用支于内小菱形的窗。有界极截断属于 $\mathcal N(W)$。迹多项式真空向量在 $\overline{\mathcal N(W)\Omega}$ 内，因可从最左因子起依次作强逼近，已经截好的左端是有界的，右侧余下的多项式真空向量在光滑域中。仅用楔中一枚固定小菱形内的测试就有全局多项式空间的稠密性。确实，若某向量消灭这些乘积，对每个 $n$，与 $n$ 个迹点的矩阵元有正能谱管，因在该小菱形的乘积开集上边值为零而处处为零。此为[实时间稿](../../20261211-ising-c4-08-even-spectrum/operator.md#协变与守恒的核验)和 [08 局部实空间](../../20261211-ising-c4-08-even-spectrum/net.md#局部实空间)所用的同一管边唯一性，用到了各有限次乘积的温和图估计。反向包含由 $P\Omega=\Omega$ 得出。

## 楔压缩的唯一提升

对任意 $A\in\mathcal M(W)$，存在唯一 $A_W\in\mathcal N(W)$ 使
$$
          A_W|_{\mathcal H_\Theta}=P A|_{\mathcal H_\Theta}.
                                                                    \tag{3}
$$
特别 $A_W\Omega=PA\Omega$，$A_W^*\Omega=PA^*\Omega$，且 $\|A_W\|\le\|A\|$。

给出模图证明。在 $\mathcal H_\Theta$ 上 $\mathcal N(W)$ 的限制是忠实标准表示，因原真空对楔分离，而上段给循环性。它的 Tomita 对合是大楔对合在 $\mathcal H_\Theta$ 上的限制。确实大楔模群保持 $\mathcal N(W)$，因为与 $P$ 对易。$\mathcal N(W)\Omega$ 因而为大楔模群的不变稠密域，故是大楔半模算子在该子空间上的图核。可先用模群的 Gaussian 卷积把 Hilbert 收敛改成图收敛，再对固定代数向量用有限和逼近该卷积，最后让卷积趋于恒等。于是小楔模共轭就是 $J_W|_{\mathcal H_\Theta}$。$P A P$ 和 $J_W\mathcal N(W)J_W$ 对易，因为后者在 $\mathcal M(W)'$ 且与 $P$ 对易。限制到 $\mathcal H_\Theta$，后者正是小楔的交换子代数。二重交换子给 (3)。忠实表示保范数，真空分离给唯一性。此论证不预设 $P$ 与中心乘法对易。

## 同向外楔的共同提升

采用 $W=\{u<0<v\}$，光面 $u=0$，横向坐标 $y$。先取凸的 $g$，连续且至多二次增长。按 [08 的剖面式 (3)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md#凸剖面是楔交)，
$$
         \mathcal M(W_g)=
                \bigcap_{\ell\text{ 仿射},\ \ell\le g}\mathcal M(W_\ell).
                                                                    \tag{4}
$$
对 $A\in\mathcal M(W_g)$，每条仿射下盖给出 (3) 中的一个提升 $A_{W_\ell}$。任意两条这样的楔的对楔交含一个小菱形。在 $u>0$ 固定的内点，先取固定 $y$，再取充分负的 $v$，即可同时严格满足两条仿射对楔的不等式。因此两个提升都与同一个小菱形代数对易，而且在真空上相同。小菱形的物理真空循环性给两个提升相等。由 (4)，所得共同提升属于 $\mathcal M(W_g)$。

故对每个 $A\in\mathcal M(W_g)$，$(PA\Omega,PA^*\Omega)$ 仍为此代数的图向量。闭图给 $P$ 约化该代数的 Tomita 对合，从而也约化模群。这一步对代数的交作了实际提升，没有将实子空间的交认成代数交的实子空间。由 [08 的剖面式 (1)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)，
$$
          \Delta_g^{-is/(2\pi_{\rm c})}
                    = e^{i(1-e^s)H_g}e^{isB_{\rm w}},
$$
$B_{\rm w}$ 为楔推进。$P$ 与推进群对易，故与 $e^{itH_g}$ 对所有 $t<1$ 对易，因群律即得所有 $t$。这先给正抛物线和所有凸剖面。

对任意实 $g\in C_c^\infty(\mathbb R)$，取 $c$ 充分大使 $g+c y^2$ 凸。因光面位移强交换且相加，两个凸剖面的差给 (1)。对一般连续二次增长剖面，用光滑紧支函数在统一二次上盖下逐点逼近。按共同概率核的有限二次矩，位移酉逐谱点收敛，再用支配收敛取强极限，证明 (1)。

同样，任一菱形 $O$ 上的有界算子 $A\in\mathcal C(O)$ 都有共同提升在 $\mathcal C(O)$ 内。确实所有严格包含 $\bar O$ 的楔由两条相异未来零方向及两份严格截距给出。方向取单位时间分量时，两个有序相异的圆周方向组成的空间连通，截距在各自的开半轴，可连续选择正余量。因此楔族路径连通，相近楔的对楔交有非空内部，沿紧路径有限步衔接即可。对 $V_+$ 的全部内菱形可作有向穷尽，因为任一紧子集都在一枚下顶接近锥顶、上顶在充分远未来时间轴的内菱形中。故由 [08 的区域生成式](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md#增广实空间)，$P$ 也把整未来锥图送入自身。这个断言在图多值时仍按图子空间理解。

## 内部位置和全光线

先在 $b>0$ 的光面表示上工作。$P$ 约化 $b$ 及推进、横平移和保持同一光向的零旋转，故分解成外部恒等乘内部投影，内部仍以 $P$ 记。具体先对 $b$、横动量 $k$ 的联合谱分解。零旋转在适配标架上是 $k\mapsto k+\alpha b$ 的平移，推进使 $b$ 取任意正倍数。对所有有理参数的不变性和测度平移连续性即可去掉两个外变量。因而 $P$ 与横向位置 $Y=i\partial_k$、内部质量 $\mathsf M$ 及静止换轴酉对易。对仿射外的位移，(1) 和
$$
       H_{e^{iqy}}=b\,e^{iqY}G(e^{iqx}),\qquad
       H_{y^2}=b(Y^2+\kappa)
$$
给 $P$ 与全部位置测度及 $\kappa$ 的谱投影强对易。第一式先用正 $b$ 紧带和余弦、正弦两实剖面，再以有限测度 Fourier 唯一性回到有界 Borel 测试。第二式按正抛物线酉的共同谱演算。对静止换轴也可按运动谱以简单函数逼近用到的 Poincaré 参数。

定义压缩应力 $T^\Theta(f)=PT(f)P|_{\mathcal H_\Theta}$，先在光滑能量域。在 $\xi,\eta\in\mathcal H_\Theta$ 的共同图域之间，其单次矩阵就是原来的矩阵。因而对任意原先能取的全光线测试，两端取在 $\mathcal H_\Theta$ 上时，光线算子等于 $H_g$ 的限制。特别在三应力中把两外端都改取为光滑化的 $T^\Theta\Omega$，在原有实动量支持或相应密度意义下可直接用同一 $G$。若使用虚时点波，可以先作共同的角、横向和法向平均，再用[全光线稿](../../20261211-ising-c4-08-even-spectrum/ward/causal.md#从局域通量到全光线)的分布限制和谱传递。下面说明为何两外腿改成 $PT\Omega$ 不需要新的光线生成元公式。

取各自紧局域的有界算子 $A,C$，按共同提升令压缩后的真空波为 $A_*\Omega=PA\Omega,\ C_*\Omega=PC\Omega$。$A_*,C_*$ 仍在原两菱形内且范数不增。原来的局部通量式适用于这些提升在同样小的 Poincaré 磨光之后。把 $A,C$ 取为真实应力涂抹的有界极截断，用[通量稿末节](../../20261211-ising-c4-08-even-spectrum/ward/flux.md#两端均为应力)中的能量图收敛。此处只要两份外端的单波图收敛，提升后左、右两端的向量都恰为 $P$ 作用于原向量，因 $P$ 约化运动学表示且 (3) 唯一。故在角平均下、横转移支离零处，实时间带光线窗的矩阵分布与 $H_g$ 的矩阵均可传到 $PT\Omega$ 两端。前者用[全光线稿](../../20261211-ising-c4-08-even-spectrum/ward/causal.md#从局域通量到全光线)中角平均对普通 Schwartz 测试的收敛及任意有限阶应力图上盖，后者用 $\|H_g\|\le\|g\|_\infty b$ 的带上界。若先在外端的局部支撑开集验证，则按两端的正能管唯一性延到所有实平移。对共同的虚时真空波，可在外腿动量上按正能量乘指数再去空间窗，固定正阻尼使每个图范数收敛。由此没有把应力点值本身当成有界算子。

## 强投影后原向量式仍成立

$P$ 固定所有单迹真空波，故固定 $J_\ell$ 的整个像。由平移、转动、横反射及伸缩的约化性，$J_t^\Theta,J_w^\Theta$ 仍是一对正交剪切列，平方范数为相同常数乘恒等，记常数为 $D_\Theta$。具体在静止系用两个实自旋二标号的不可约性及反射，再由正质量缩放去掉质量依赖。三类真空质量波原有的参考长度支撑均传给压缩列，因为 $P$ 与 $\kappa$ 对易。取[02 接触波 (1)–(3)](../../20261211-ising-c4-02-entropy/contact.md)的正长度窗解释，有
$$
 \begin{split}
     Z^\Theta &= PZ=-\tfrac12P J_\ell 1=-\tfrac12 J_\ell 1=Z,\\
     v_r^\Theta&=Pv_r,\qquad Z_r^\Theta=Z-v_r^\Theta=P Z_r .
 \end{split}
$$
若 $D_\Theta=0$，则所有 $PJ_t H(\epsilon M)$ 为零，稳定的 $Z^\Theta$ 亦零，与正长度尾非零矛盾。此处的尾非零可由[08 判据](../../20261211-ising-c4-08-even-spectrum/criterion.md)或[位置压缩的正系数](../global/cross.md)给出。

对原[全向量式 (1)–(2)](../global/vector.md)逐项乘 $P$。由于 (1)，得到
$$
      \frac{\nu(q) Z_r^\Theta}{q^2}
          -\mathscr R(q+r)\frac{\nu(r)Z_q^\Theta}{r^2}
                                 =P\mathcal E(q,r).
$$
右边原有的标量系数不变，列换成 $J_t^\Theta,J_w^\Theta$。若按两行伴随压缩，前系数 $D$ 恰换成 $D_\Theta$。原式中 $\mu(\{0\})$ 对剪切波的消去也直接投影传下，$u=0$ 不变。于是[02 和式 (1)](../../20261211-ising-c4-02-entropy/sum.md)的每一步，包括正长度常波的近似、两轴取极限及对参数求导，都可对这些投影后的式子重作，给出 (2)。这里重作的是已投影等式中的积分，不把未投影的平方范数等式直接当作投影后的等式。
