# 局部变速时钟与光面光滑剖面

**ising-05，Lacia，条件证明。** 采用[同一推进 (1)–(8)](strong.md)及 07 的[空间变速热浴 (1)](../../20261211-ising-c4-07-radial-comparison/review-heat/speed.md)。允许速率为零时，另用 t16x 接本端后所得的[紧能带强极限 (1)](../../20261211-ising-kac-fold/mirror/boost.md)和[能带上盖 (1)](../../20261211-ising-kac-fold/mirror/weight.md)。后两份是进一步的输入，在没有下盖的情形中才需要。全篇同一实际切线，不对不同轨道取平均。

## 闭型

令 $D$ 为真面梯度，$A=D^*D$，$\tau=\sqrt2\epsilon$。对有界连续 $c(x,y)\ge0$，先在 $\mathcal V=\operatorname{Dom}\sqrt A$ 上取
$$
          \mathcal E_c(u)=\|\sqrt c\, D u\|_{L^2(\pi M)}^2 .
$$
这是一份可闭的 Markov 型。对有正下界的 $c$ 由范数等价。一般取递增的非负光滑紧支 $c_j\le c$ 趋于 $c$，可先对越来越大紧集上的 $(c-\delta)_+$ 由下逼近，用光滑最大值在正余量内合并，或逐步对非负余量 $c-c_j$ 在更大紧片上加光滑下逼近。对每个光滑紧支 $c_j$，紧能带上的任一 $w$ 满足 $D^* c_j D w\in\mathcal H$，由所引能带上盖。故这份型限制在所有紧能带的并上是非负对称算子的型，从而可闭。紧带截断在 $\mathcal V$ 中收敛，因而也给在 $\mathcal V$ 上的可闭性。

若 $u_n\to0$ 于二次空间且 $\sqrt c D u_n\to v$ 强，乘 $\sqrt{c_j/c}$（分母零时补零）可知每个 $\sqrt{c_j/c}\,v=0$。$v$ 本来在 $c=0$ 上为零，所以 $v=0$。因此一般 $c$ 也可闭。光滑收缩由真面链式法则，继以型闭包和弱下半连续性给 Markov 性。以下 $A^c$ 是此闭包的非负自伴算子。在 $\mathcal V$ 上逼近的次序固定，特别不需要预设退化速率下的其它扩张相同。

## 变速传递

置 $c_0(y)=c(0,y)$。则有
$$
 \boxed{\begin{aligned}
     \tau B_\epsilon A^c B_\epsilon^*
                    &\longrightarrow H_{c_0}=bG_{c_0}
                                            &&\text{强预解},\\
     B_\epsilon e^{-s\tau A^c}B_\epsilon^*
                    &\longrightarrow e^{-s H_{c_0}}
                                  &&\text{强收敛，}\quad s\ge0 .
 \end{aligned}}                                                     \tag{1}
$$
收敛在每个固定输入和紧时间区间上一致。对任意有限列 $c^j,s_j$，
$$
 \boxed{\quad
    \lim_{\epsilon\downarrow0} B_\epsilon
             \left(\prod_{j=1}^m e^{-s_j\tau A^{c^j}}\right)
                    B_\epsilon^*
       =\exp\!\left(-b\int\sum_j s_j c^j(0,y)\,\lambda(dy)\right) .
 \quad}                                                            \tag{2}
$$
$\lambda$ 为带回横向中心位置的光面交换位置概率。在真空上取恒等。原来变速的各段无需交换，极限与排列无关。每段下界正时，可以先沿实现该切线的原格列使用 07 变速稿 (1)，再让 $\epsilon\downarrow0$。此处作用于两端的输入是固定 $\epsilon$ 时的连续场向量，先以原格强逼近，不对原格直接定义推进。

令 $E=E_\epsilon=b+\epsilon^2 a$，$m(E)=\sqrt{E/(1+E)}$。若 $c\ge\delta>0$，按闭型有
$$
  (1+\tau B_\epsilon A^c B_\epsilon^*)^{-1}
    =(1+E)^{-1/2}
       [1+m(E) Q_{\epsilon,c-1}m(E)]^{-1}(1+E)^{-1/2}.
                                                                    \tag{3}
$$
方括号在整个空间至少为 $\min(1,\delta)$。用同一推进的强极限及一致的逆上盖，右边逐因子强收敛，得到 $(1+bG_{c_0})^{-1}$。即使 $c$ 只在某张开片上恒定，此式也不依赖片的几何正则。

对于光滑非负紧支 $c$，任一物理紧能带向量 $w$ 属于 $A^c$ 算子域。在 $\mathcal V$ 核上以 $L_c w=D^*c D w$ 配对，再按上节闭包即得。固定 $\psi$ 为紧能带输入，则 $B_\epsilon^*\psi$ 在某个依 $\epsilon$ 的紧能带上。t16x 的强极限给
$$
       \tau B_\epsilon A^c B_\epsilon^*\psi\longrightarrow H_{c_0}\psi .
$$
紧能带全体的并是 $H_{c_0}$ 的算子核，先按与其对易的 $b$ 截断，再截 $A$ 即可。用预解式作用于 $(1+H_{c_0})\psi$ 后取极限得强预解收敛。

对一般 $c$，以 $c_j\le c\le c+\delta$ 夹住。闭型的序允许定义域反向包含，由共同原始域上的逼近得出。两端预解算子已经收敛，且在极限光面空间中 $j\to\infty,\delta\downarrow0$ 给同一取值。对正收缩 $0\le T\le S\le1$ 用 $\|(S-T)u\|^2\le\langle u,(S-T)u\rangle$，便得中间算子也强收敛。正时间的有界函数演算和收缩性给 (1)–(2)，时间紧段一致可先在固定谱截断上用连续模，再用输入的谱质量紧性。实时间酉 $e^{is\tau A^c}$ 的强极限同理为 $e^{isH_{c_0}}$，这里的初始 $c$ 始终非负。

## 无需条件样本的检验

给定有界开横区 $O$，取 $0\le c\le1$ 连续，使 $c_0$ 恰在 $O$ 内为正。任意真空正交的 $\psi$ 有
$$
 \boxed{\quad
  \lim_{s\to\infty}\lim_{\epsilon\downarrow0}
       \|e^{-s\tau A^c}B_\epsilon^*\psi\|^2
                = \langle\psi,\mathbf1_{\{\lambda(O)=0\}}\psi\rangle .
 \quad}                                                            \tag{4}
$$
因为 $b>0$ 于真空外。更一般地，可以用 (2) 对一组窗口作联合 Laplace 变换。特别对两枚隔开正距的开区间，联合概率的测试包括位置概率同时在两区间上有正质量以及在其余给定开集上质量为零。未把 (4) 的两个极限互换。先取长时间会得到固定真面上变速闭型的零空间投影，目前没有一致的混合时间上盖。

还有一个只用非负有正下盖速度的形式。对任意有界连续 $0\le c\le1$，
$$
   bG_{c_0}=\lim_{\delta\downarrow0}\lim_{\epsilon\downarrow0}
                    \tau B_\epsilon A^{c+\delta}B_\epsilon^*
                            \quad\text{按强预解}.
$$
因此对牵涉原格热浴的 (2)、(4) 可把 $\delta\downarrow0$ 放在推进之后、$s\to\infty$ 之前。这份版本只依赖 (3) 和 07 的统一正速率输入。
