# 截锥的法向移动给出质量热核的传播界

ising-c4-02，Lacia。以下只用楔和截锥的真空实空间，不用单条切线的尺度律、应力张量或熵等号。与 [OpenAI §2，Normal displacement](https://github.com/openai/math/blob/main/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/02-foundations.tex) 的一次型界同源，这里在条带中保留整个法向平移。

## 记号

本页改用 ising-c4-08 [截锥稿](../20261211-ising-c4-08-even-spectrum/parabola.md) 的 $2\,du\,dv-dy^2$ 坐标，即把本端 [磁标量稿](scalar.md) 的 $u$ 除二。$W=\{u<0<v\}$，真空标准实子空间为 $H(W)$，推进生成元为 $B=-\log\Delta_W/(2\pi)$。$a,b$ 是 $u,v$ 平移生成元，$2ab=k^2+M^2$，$k$ 为横向动量。令
$$
 \mathsf L=k^2+M^2,\qquad
 Y=i\partial_k,\qquad \Lambda=\sqrt h,\qquad
 Q_z=b((Y-z)^2+h).
$$
在 $b>0$ 上按 $db/b$ 分解，除去 $b$ 后 $\mathsf L$ 在
$L^2(dk)\otimes\mathcal K$ 上，质量平方 $M^2$ 与 $h$ 都只作用在 $\mathcal K$ 上。前者因平移的 Casimir 与推进、横向 Weyl 对、$b$ 对易，后者见上引截锥稿。使用
$$
 W_f=\operatorname{int}\{u<0:\ v+(y-z)^2/(-2u)\ge f(z)\ \text{对所有 }z\}.
$$
取 $p_z(y)=(y-z)^2$，则 $H(W_{c p_z})=e^{icQ_z}H(W)$，$c>0$，并有
$\operatorname{Ad}e^{isB}(Q_z,a)=(e^s Q_z,e^{-s}a)$。

## 内部传播

**命题。** 对 $R>r\ge0,\ t>0$ 有
$$
 \boxed{\quad
 \|\mathbf1_{\{\Lambda\ge R\}}e^{-tM^2}\mathbf1_{\{\Lambda\le r\}}\|
          \le \exp(-(R-r)^2/(4t)).
 \quad}                                                               \tag{1}
$$
同一不等式也适用于 $\Lambda_z=((Y-z)^2+h)^{1/2}$ 和 $e^{-t\mathsf L}$。

**证明。** 若 $\delta,c>0$ 且 $2\delta c<1$，置 $c'=c/(1-2\delta c)$。$W_{c'p_z}$ 沿 $u$ 平移 $-\delta$ 后含于 $W_{cp_z}$，两者锥顶重合，前者早截了 $\delta$。故
$$
              Z=e^{-icQ_z} e^{-i\delta a} e^{ic'Q_z}
                   \quad\text{满足}\quad ZH(W)\subset H(W).
$$
由标准实空间的 [条带比较](https://github.com/openai/math/blob/main/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/02-foundations.tex#L609-L698)，$e^{isB} Z e^{-isB}$ 在 $0<\Im s<\pi$ 有弱解析收缩延拓。这里只用条带估计，简证是 $S=J_W e^{-\pi B}$，$SZ=ZS$ 于 $\operatorname{Dom}S$。因此上边界由 $J_W Z J_W$ 给出，先用有界推进谱带的矩阵元做三线估计，再稠密延拓。

写 $\zeta=e^s$，在 $Q_z$ 的两个有界谱带之间上述解析函数为
$$
             e^{-i\zeta c Q_z} e^{-i\delta a/\zeta}e^{i\zeta c' Q_z}.
$$
中间因子因 $a\ge0$ 在上半平面收缩，外侧只在各自的有界谱带上读。故由正实边界一致和一元解析唯一性即可识别。取 $\zeta=i$，对两端保留谱带给
$$
                 \| e^{c Q_z} e^{-\delta a} e^{-c'Q_z}\|\le1.        \tag{2}
$$
(2) 的含义为有界谱带测试的型上界，最后可由闭性去掉左侧谱截断。

在 $b$ 纤维取 $t=\delta/(2b),\ \lambda=bc$，故 $bc'=\lambda/(1-4t\lambda)$。可先选取全部有理 $\delta,c$ 共用的一枚正 $b$ 纤维，再在有界谱带用连续性扩展。于是
$$
 \|\mathbf1_{\{\Lambda_z\ge R\}}e^{-t\mathsf L}
                    \mathbf1_{\{\Lambda_z\le r\}}\|
       \le \exp[-\lambda R^2+\lambda r^2/(1-4t\lambda)] .
$$
取 $4t\lambda=1-r/R$ 即得所述界，$r=0$ 用极限。下面从 (2) 直接剥离横向因子，以便在固定 $t$ 下保留准确常数。

(2) 的纤维型分解为两个张量因子，横向因子是
$$
  T=e^{\lambda(Y-z)^2}e^{-t k^2}
         e^{-\lambda(Y-z)^2/(1-4t\lambda)} .
$$
令 $d_0=1-4t\lambda$。配方后其积分核为
$$
 (4\pi t)^{-1/2}
   \exp[-(d_0(Y-z)-(Y'-z))^2/(4t d_0)] .
$$
故它是热时间 $t d_0$ 的横向热算子，随后按以 $z$ 为中心的倍率 $d_0$ 作酉伸缩，范数恰为一。把 (2) 用在横向和内部各有界谱支撑的乘积测试上，横向范数由紧支测试逼近一，直接得到
$$
           \|e^{\lambda h} e^{-tM^2}
                       e^{-\lambda h/(1-4t\lambda)}\|\le1 .
$$
用同样的阈值即证 (1)。

## 有界剖面

现假设每枚实 $g\in C_b^\infty(\mathbb R)$ 有
$$
    H(W_g)=e^{i H_g}H(W),\quad H_g=b G_g,\quad
    G_{\lambda g}=\lambda G_g\ \ (\lambda>0),\quad
    G_{g+c}=G_g+c,\quad \|G_g\|\le\|g\|_\infty ,
$$
$G_g$ 与推进和 $b$ 对易，且与 $h,Y$ 强对易。以上为 [OpenAI §2](https://github.com/openai/math/blob/main/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/02-foundations.tex) 的几何输入。暂不假定有界剖面的加法。记 $C=\|g'\|_\infty$。取 $\lambda>0$，利用
$$
 \sup_w\left(\lambda g(w)-\frac{(y-w)^2}{2\delta}\right)
                    \le\lambda g(y)+\delta\lambda^2 C^2/2
$$
和两次上确界卷积的半群律，得 $W_{\lambda g+\delta\lambda^2 C^2/2}$ 向 $u$ 负向平移 $\delta$ 后含于 $W_{\lambda g}$。重复 (2) 的证明，得
$$
      \boxed{\quad
       \|e^{xG_g}e^{-t\mathsf L}e^{-xG_g}\|\le e^{t x^2 C^2}
                       \qquad(x\in\mathbb R).
       \quad}                                                        \tag{3}
$$
这里 $x=b\lambda$，负 $x$ 直接取伴随。与实时间的型估计不同，(3) 给出对共轭后整个热核的界。[二重对易子](metric.md) 只使用 (1)、(3) 和另行列明的加法条件。
