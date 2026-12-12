# 法向高频下的反向零旋转读数

本端 ising-c2-08，Lacia。采用[临界局域性 (1)–(6)](local.md)及其上游，另用 07 [反向零旋转 (4)–(6)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md)、02 [带权的旋转导数](../../20261211-ising-c4-02-entropy/audit/mixed.md#带权的旋转导数)。仍在有限中心窗的增广网上，反向零旋转满足 $i[N,F]$ 按 07 的符号。只使用两稿的局部流计算和有限窗真空界。$a,N$ 强对易。

## 结论

固定[局域性稿](local.md)的 $x,z$，$\phi,\psi$ 取全轴 Schwartz、在零处为零，也允许正半轴内的光滑紧窗。沿任意 $\delta\downarrow0$ 序列可选子列，有复 Radon 测度 $d\Sigma_{z,x}(y,s)$，$y\in\mathbb R,\ s>0$，使一切实 $t$ 和紧支光滑 $f,g$ 满足
$$
 \boxed{\quad
 \begin{aligned}
    &\lim
        \langle F_{\delta,z}(g,\psi),e^{it\delta N}F_{\delta,x}(f,\phi)\rangle\\
    &\hspace{1em}
       =\int_{\mathbb R\times(0,\infty)}
                 \overline{g''(y)\psi(s)}\,f''(y)\phi(s)
                             e^{itsy}\,d\Sigma_{z,x}(y,s).
 \end{aligned}
 \quad}                                                             \tag{1}
$$
对任意有限组输入同时选取，矩阵测度非负，且
$$
         \Sigma_{x,x}(D\times[L,2L])\le C_x |D|L^{-3/2}
                           \qquad(L>0) .                             \tag{2}
$$
$|D|$ 表一维 Lebesgue 测度。故在这个二次型极限里，法向能量 $\delta a$ 读作 $s$，反向零旋转 $\delta N$ 读作 $sy$。特别地两端的法向窗支在固定正紧带时，把 $e^{it\delta N}$ 换成任一有界连续的 $h(N/a)$，右端最后的因子相应换为 $h(y)$。本结论不假定系数非零，也不宣称 $N/a$ 与 $H_f$ 精确交换。

## 小横窗上的一阶估计

记 $A_\delta(f,\lambda)$ 为[局域稿 (5)](local.md#小尺度的局部流)的局部流，$\int\lambda=0$，允许复 Gevrey 窗。取固定 $c\in\mathbb R$，则
$$
    \limsup_{\delta\downarrow0}
         \delta^{1/4}\|(1+b)^{-1}(N-ca)A_\delta(f,\lambda)x\|
           \le C_{x,\lambda}
                 \big(\|(y-c)f''\|_2+\|f'\|_2\big).                 \tag{3}
$$
右端常数与 $c$ 及 $f$ 的支撑无关。证明先交换 $i(N-ca)$，在 $x$ 上的直接作用由局域稿 (5) 消失。由 07 [紧流公式 (5)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md#反向零旋转)，令 $l'=(y-c)f'-f$，$l$ 取有界原函数，$l''=(y-c)f''$。所得三个流是
$$
 \begin{aligned}
      &-\int\lambda_\delta\zeta(v/L)\, l' T_{yv},\\
      &-\int\lambda_\delta\zeta(v/L)\,v f' T_{vv},\\
      &\phantom{-}\int\lambda_\delta L^{-1}\zeta'(v/L)(y-c)f T_{uv},
                     \qquad L=d/\delta ,
 \end{aligned}                                                       \tag{4}
$$
省略 $du\,dv\,dy$。末项在 $x$ 上有固定上盖，因 $L^{-1}\zeta'(v/L)$ 只在两远端，真空系数以 $C ab$ 乘 $(1+Lb+\delta a)^{-m}$ 控制。按两侧代表分开作用，见 07 的 (6)。

第一项作用于 $x$ 后，与
$$
      -\int\lambda_\delta'(u)e^{iua}H_l e^{-iua}x\,du
          =i a\widehat\lambda(\delta a)H_l x+O_{x,l,\lambda}(1)
$$
相差有界，使用 07 的局部流 (4) 和 02 的有界原函数。这里从扩楔回原点只需图误差 $O(\delta)$ 乘 $\delta^{-1}$，可同[局域稿 (5)](local.md)按 Taylor 式换回。用局域稿 (3) 的法向窗 $s\widehat\lambda(s)$ 即给 $\|l''\|_2$ 项。

对中间项，照 02 [带权旋转导数](../../20261211-ising-c4-02-entropy/audit/mixed.md#带权的旋转导数)，取宽度 $O(\delta)$ 的纵向阶跃。划成两半，真空波的 $T_{vv}$ 系数含 $b^2$，与 $v\zeta(v/L)$ 乘阶跃的两次分部积分抵消。把 $(1+b)^{-1}$ 送过有界代表，其平移一阶导数一致有界。这给向量范数平方上盖
$$
     C_x\int|\widehat{f'}(k)|^2
             (1+b)^{-2}(1+\delta a)^{-m}
                              \frac{db}{b}\,dk\,dM
         \ \le\ C_{x,\lambda}\delta^{-1/2}\|f'\|_2^2 .
$$
固定 $m$ 充分大，按 $M=\sqrt{b/\delta}\,r$ 即得。若用有限窗的 02 质量嵌入，上式的 $dM$ 只用其上盖。在这个估计中不必在 $b$ 无穷端保留纵向阶跃给出的 $\delta b$ 截断。回到原点测试时仍可按局域稿 (5) 的有限 Taylor 展开，补正项多一个 $\delta$。这就给出 (3)。它保留纵向权，后文直接在另一槽支付该权。

令 $\phi=\widehat\lambda$。由 (3) 和强连续群的积分公式，
$$
 \begin{aligned}
    \limsup_{\delta\downarrow0}
       \big| \langle F_{\delta,z}(g,\psi),
          (e^{it\delta N}-e^{it c\delta a}) F_{\delta,x}(f,\phi)\rangle \big|
       \le C_{x,z,t,\lambda,\psi}\|g''\|_2
                      \big(\|(y-c)f''\|_2+\|f'\|_2\big).
 \end{aligned}                                                       \tag{5}
$$
确实第二槽可先换为 $\delta^{-3/4} A_\delta(f,\lambda)x$，不对这个换元的误差求导。积分中 $(1+b)$ 移到第一槽。对 $|r|\le|t|$，$e^{ir\delta N}$ 把 $b$ 变为 $b-r\delta k+r^2\delta^2a/2$，而 $a$ 保持不变。第一槽在 $b,\delta a$ 图中的上极限均由局域稿 (3) 控制，分别换用 $bz$ 和 $s\psi(s)$。$k^2\le2ab$ 给中间项。故 (5) 的常数与 $c$ 无关。此处可先在平移谱紧带上检验共轭公式，按上述图估计取极限。

## 不含零旋转的测度

先对 $t=0$ 构造 (1)。对任意紧支连续 $h$ 于 $s>0$，取正紧光滑 $\chi$ 在其支撑上为一。用 $h(\delta a)$ 插在两份 $\chi(\delta a)$ 之间。局域性稿 (2) 给 $y$ 上的乘法密度，先对 $s$ 各紧带的可数稠密族及有限组输入抽取共同子列，再由 (4) 的二幂上盖和稠密性扩张。局域性稿中对光滑法向窗的结论在正紧带上按一致范数连续，所以这里的 $\chi$ 选择无关。若 $h\ge0$，两边输入相同的密度非负。对 $h$ 支在 $[L,2L]$ 内，这个正映射的范数至多 $C_x L^{-3/2}$。可用带宽略大的截断，再从外逼近闭带。

具体地在正有理端点的紧带上先取可数有理向量空间的连续函数和可数正锥，去掉共同零测集后，对几乎每个 $y$ 得到局部有界的正泛函。由连续延拓及 Riesz 表示得 $d\Sigma_{x,x}(y,s)=dy\,d\sigma_{x,y}(s)$，正泛函在每个紧支连续测试上可测。有限组按极化处理，任一常列的正性在同一零测集外成立。由此有 (2)。$L_2$ 截断给所述 Schwartz 窗版本。

## 单个横点上取值

固定 $\psi,\phi,t$，其中 $\phi=\widehat\lambda$ 如上。沿已有子列再取任一有[局域性稿 (2)](local.md)读数的子列。将该读数的 $L^\infty$ 密度记为 $D_t(y)$，与已确定的
$$
         D^c(y)=\int\overline{\psi(s)}\phi(s)e^{itcs}\,
                                         d\sigma_{z,x;y}(s)
$$
比较。$d\sigma_{z,x;y}$ 是前节的极化密度。由 (2)，后者对 $c$ 一致 Lipschitz，因两个窗在零端都至少一次消失、在大端迅降。先取有理 $c$ 的共同 Lebesgue 点，另要求是 $D_t$ 的 Lebesgue 点。对其中的 $y_0$ 取
$$
      g(y)=f(y)=r^{3/2} u((y-y_0)/r),\qquad
                  u\in C_c^\infty(-1,1),\qquad\|u''\|_2=1 .
$$
则 $\|g''\|_2=\|f''\|_2=1$，$\|f'\|_2=r\|u'\|_2$。在 (5) 先取子列极限再令 $r\downarrow0$，得到
$$
             |D_t(y_0)-D^c(y_0)|\le C |y_0-c|.
$$
有理 $c\to y_0$ 即得 (1)。进一步的子列约化不改变答案，所以在确定 $t=0$ 的子列上每个固定 $t$ 都有 (1)。用局域稿 (3) 去掉 $\phi$ 的 Gevrey 限制，这一步在 (1) 的两边作，毋须控制 (5) 中的 $\lambda$ 常数。

最后取正紧法向窗和同一输入，考虑 $\delta a,\delta N$ 的联合谱测度。(1) 允许将法向窗另乘 $e^{irs}$，从而给出联合特征函数收敛，极限为 $(s,sy)$ 的推前测度。总质量也收敛，极限特征函数在原点连续，故得弱收敛。由于第一坐标离零，$h(N/a)$ 的断言随之成立。交叉读数由极化恢复。
