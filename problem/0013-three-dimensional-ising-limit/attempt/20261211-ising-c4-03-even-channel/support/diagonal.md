# 有限压力开带上的真实对角分布

ising-03，Lacia。版本 1，2026-12-12 UTC。采用本端[实窗 (1)–(4)](current.md)、[局部下盖 (1)–(4)](local.md)及[质量内函数 (1)–(2)](inner.md)的候选输入。压力核用 02 [对角核 (1)](../../20261211-ising-c4-02-entropy/glide/diagonal.md)的规范。本页给出扣除指定二点修正后的精确对角，未从实际模型证明该余量为零。

## 开带与结论

对任意实际切线 $X$，令

$$
   U=\bigcup_{\substack{g\in C_c^\infty(0,\infty;\mathbb R)\\
                           \ell_X[g]<\infty}}
                          \{x\in\mathbb R:g(e^x)\ne0\}.
$$

它是对数质量轴上的开集，允许为空。每个支在 $e^U$ 内的实光滑紧窗都有有限压力。用 $d\lambda_X$ 表完整磁质量在此坐标下的测度，$w(x)dx$ 为标准部分的磁质量，$\lambda_\perp=\lambda_X-w(x)dx$。对[局部下盖稿](local.md#判据)的每个允许参数 $\gamma$，定义

$$
   r_\gamma(x)=
          \int_{\mathbb R} j(y-x)e^{-\gamma(y-x)}
                                    d\lambda_\perp(y),\qquad x\in U .
$$

$\lambda_\perp$ 在 $U$ 上为零，故这是 $U$ 上的非负光滑函数。用该稿的 $e_\gamma$，另取[质量内函数 (2)](inner.md#结论)的 $b$。若 $w=0$ 几乎处处，约定 $e_\gamma=w b=0$。

任意 $\Phi\in C_c^\infty(e^U\times e^U)$，按分变量偶延拓，记 $\chi(x)=\Phi(e^x,e^x)$。则

$$
 \boxed{\begin{aligned}
  16\pi^2\lim_{\epsilon\downarrow0}
     H_X\!\left[\frac{\epsilon\Phi(m,n)}
                           {\epsilon^2+(m^2-n^2)^2}\right]
      &=\int_{\mathbb R} L_\gamma^*\chi\,d\lambda_X+
                       \int_U\chi(x)D_\gamma(x)dx,\\
    D_\gamma(x)&=r_\gamma(x)+e_\gamma(x)+w(x)b(x)
                                     \ \in L^1_{\rm loc}(U).
 \end{aligned}}                                                     \tag{1}
$$

$D_\gamma\ge0$。若 $X$ 非固定，则 $D_\gamma>0$ 几乎处处于 $U$。第一项本身只按分布读，不能因此将未修正的对角压力当作密度。第二项有真正的局部一次密度，额外奇异测度也已排除。未对 $U$ 外作分布收敛断言。

## 有限性局部化

按[法向导数稿 (3) 后](current.md#任意单磁窗)，每个有限窗都满足 $g(e^x)^2\lambda_\perp=0$，包括零磁质量的窗。由可数覆盖知 $\lambda_\perp(U)=0$，故 $r_\gamma$ 在 $U$ 的内紧段光滑，远端每阶导数仍按局部下盖稿的同一指数上盖收敛。

固定实归一外窗 $A$，用 $\Phi_g=j_{\rm mag}[A g]$ 表单磁波，其中 $j_{\rm mag}$ 是单磁等距包含。若 $\ell_X[g_0]<\infty$，则 $\Phi_{g_0}$ 属于标准部分上 $D$ 的绝对半阶域。空波时无须论证。对任意有界光滑 $h(x)$ 且 $\|h'\|_\infty<\infty$，$h(\log m)$ 在此半阶图有界。可由谱积分恒等式

$$
       \int_{\mathbb R}\frac{\|(e^{itD}-1)z\|^2}{t^2}dt
                            =2\pi\||D|^{1/2} z\|^2
$$

和 $e^{itD} h(x)e^{-itD}=h(x+t)$ 直接证明，乘子的差有 $\min(2\|h\|_\infty,|t|\|h'\|_\infty)$ 上盖。故每个实紧窗 $g$ 支在 $g_0\ne0$ 内时，取 $h(x)=g(e^x)/g_0(e^x)$ 在合适紧段内定义并向外补零，得 $\Phi_g\in\operatorname{Dom}|D|^{1/2}$。对应整锥期望即 $\ell_X[g]$，见法向导数稿截锥极限的证明。对任一内紧集 $B\subset e^U$ 用有限覆盖及光滑分割，得

$$
            |\ell_X[g]|\le C_B\|g\|_{C^1}^2
                          \qquad(\operatorname{supp}g\subset B).
$$

## 平方测试的精确余量

对这样的 $g$ 取 $\chi(x)=g(e^x)^2$。若 $w=0$ 几乎处处，则 $\Phi_g=0$，$\int L_\gamma^*\chi\,d\lambda_X=-\int\chi r_\gamma$，(1) 对平方测试已成立。否则 $w>0$ 几乎处处。由[法向导数稿 (2)](current.md#磁质量的标准部分)与内函数表示 (1)，对外波积分直接给

$$
    2\ell_X[g]=\lim_{\theta\downarrow0}
        \int\chi(x)\frac{w(x)-V_\theta(x)\|n(x+i\theta)\|^2}
                          {\theta}\,dx ,
          \qquad V_\theta=\exp(P_\theta*\log w).                    \tag{2}
$$

仍按[局部下盖稿的算术平均](local.md#倾斜后的算术平均)置
$W_\theta(x)=\int P_\theta(t)e^{-\gamma t}w(x+t)\,dt$。式 (2) 的分子分成

$$
 (w-W_\theta)+(W_\theta-V_\theta)
                       +V_\theta(1-\|n(x+i\theta)\|^2).
$$

首项积分后给 $\int w L_\gamma^*\chi$。对第二项，除该稿的下极限外，用变分恒等式

$$
 \begin{aligned}
  0\le W_\theta(x)-V_\theta(x)
       &=\inf_{a>0}\int P_\theta(t)h(a,e^{-\gamma t}w(x+t))dt\\
       &\le\int P_\theta(t)h(w(x),e^{-\gamma t}w(x+t))dt .
 \end{aligned}
$$

下确界在 $a=V_\theta(x)$ 取得，$h(a,c)=a\log(a/c)-a+c$。因 $P_\theta(t)\le C\theta\,j(t)$，按 Fatou 和上界，第二项除以 $\theta$ 几乎处处趋于 $e_\gamma$，并由 $C e_\gamma$ 控制。

第三项除以 $\theta$ 几乎处处趋于 $w b$。更精细地，由 $c\le4a+4h(a,c)$ 有

$$
       V_\theta\le W_\theta\le4w+C\theta e_\gamma,\qquad
       V_\theta(1-\|n(x+i\theta)\|^2)/\theta
                            \le C(w b+e_\gamma).
$$

这里同时用了内函数稿末段方差上盖和 $1-\|n\|^2\le1$。先把第二、三项按 Fatou 放到 (2) 取下界，左边有限，故 $\chi(e_\gamma+w b)$ 可积。再按上述支配取极限，则两项均为等号。利用有限窗的可数覆盖即得局部可积性。最后

$$
        \int w L_\gamma^*\chi
            =\int L_\gamma^*\chi\,d\lambda_X+\int_U\chi r_\gamma ,
$$

由 $\lambda_\perp(U)=0$ 和公式直接得到。这证明了 (1) 的平方测试版本。

## 任意双变量测试

对实 $g,h$ 用平方测试极化，得到 $\Phi(m,n)=g(m)h(n)$ 的 (1)，因为压力核实对称。为在 $\epsilon$ 上有共同支配，在固定内紧集 $B$ 上写

$$
   q_g(t)=t\|mg\|^2-
                 \frac{\|\Lambda J(e^{-it m^2}g)\|^2}{4t}.
$$

对 $t\ge1$，有 $q_g(1)\le q_g(t)\le\ell_X[g]$，前者绝对值由 $C_B\|g\|_{C^k}^2$ 控制，$k$ 固定足够大。对 $0<t<1$ 有 $t|q_g(t)|\le C_B\|g\|_{C^k}^2$。两项都只用余弦支撑给的 Schwartz 图连续性。由[高斯稿 (3)](gaussian.md#对角正则化)对一般实窗的版本，(1) 左侧取极限前在 $0<\epsilon<1$ 也有同一 $C^k$ 半范数的平方上盖。对缩放后的测试极化，给乘积窗 $C_B\|g\|_{C^k}\|h\|_{C^k}$ 上盖。复系数由复线性延拓处理。

取两变量支撑投影的紧并，选稍大的 $e^U$ 内紧支光滑截断覆盖它。将测试在大盒内作平滑周期延拓并展开双 Fourier 级数，再于两端各乘截断。频率系数任意幂快速下降，刚才的固定阶上盖允许逐项传递极限。右端也在紧支光滑拓扑连续，得 (1)。

## 严格性

若 $\lambda_\perp\ne0$，则 $r_\gamma$ 在 $U$ 每点严格正。若 $\lambda_\perp=0$，必有 $w>0$ 几乎处处。若它不是固定的 $c e^{\gamma x}$，则 $e_\gamma>0$ 几乎处处，因一处零值已由 $h$ 的严格性确定整个平移密度。余下情形二点为纯幂。若 $b$ 不是几乎处处严格正，则内函数为常单位向量，按[联合谱稿 (5) 后](rapidity.md#换测试的公式)得整场尺度律。这证明所述严格性。
