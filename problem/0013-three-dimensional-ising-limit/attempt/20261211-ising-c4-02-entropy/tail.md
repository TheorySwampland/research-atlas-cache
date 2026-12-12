# 逐枚切线上的有号高自旋极限

ising-c4-02，Lacia。沿用[总动量的读数](spin.md)关于 $S,L_v,E_v$ 的约定，只使用其中的乘子式 (3)。模型输入取 [单枚完整向量](balance/vector.md)、[逐纤维内积](balance/spin.md) 及其所列上游条件。特别 $h_X=\kappa_X$，每枚切线的偶扇区无非真空质量零。下文 $X$ 表切线，光面位置写作 $x$，$N_{v,X}=\nu_X(v) Z_X$。可测迭代只在末节使用。

## 结论

在每枚实际切线上，取 $v\to+\infty$ 或 $v\to-\infty$，不取平均。对任意 $f\in C_c^\infty(\mathbb R\setminus\{0\})$ 有
$$
 \boxed{\quad
 \left|E_v\big(f(L_v)N_{v,X}\big)^{1/2}
        -\left(\int |f(x)|^2\,d\zeta_X(x)\right)^{1/2}\right|
                           \le C_f |v|^{-1/2}
                      \qquad(|v|\ge2),\quad
        d\zeta_X(x)=\langle Z_X,\mu_X(dx)Z_X\rangle .
 \quad}                                                             \tag{1}
$$
常数与切线无关。左侧 $L_v$ 可换 $-L_v$，因为 $\zeta_X$ 为偶测度。也可把 $N_{v,X}$ 换成
$$
    Y^\natural_{v,X}
           =\mathscr R(v)N_{v,X}
           =\tfrac{v^2}{2}\kappa_X Z_{v,X}
                 +\frac{v^2}{v^2+M^2}(v_v-2v\,v'_v).
$$
这里 $v_v$ 是 [有理波 (1)](contact.md) 在参数 $v$ 的值。$\mathscr R(v)$ 与质量对易并将 $S$ 变为 $-S$。在足够大的 $|v|$，式中的无迹应力校正项由 $f(L_v)$ 消灭，因为该项只有自旋 $\pm2$，而 $2M/(v^2+M^2)\le1/|v|$。

## 单枚证明

在本节略去 $X$ 下标。标量正测度 $\zeta$ 在正距紧集有限。由 [单枚零动量](balance/zero.md) 的长度尾、测度质心和二阶矩，有
$$
   B(v)=\int(1-\cos(vx))d\zeta(x)\le C|v|,\qquad
   E_v(N_v)=2B(v).
$$
最后等号由 [逐纤维内积](balance/spin.md) 的对角值。按 [调和波](harmonic.md) 的极化，对任意复 $F$ 紧支于离零区间，
$$
 \begin{split}
 E_v\big(G(e^{ivx} F)Z\big)
  &= \frac{\|(iv F+F')e^{ivx}\|_{L^2(\zeta)}^2}{v^2}\\
  &\quad+\|G(e^{ivx}F)Z\|^2
                   -v^{-2}\|G(e^{ivx}(iv F+F'))Z\|^2 .
 \end{split}
$$
等价的更直接表述是将 $G(e^{ivx}F)Z$ 和
$v^{-1}M G(e^{ivx} F)Z$ 作为两个分量。第二分量的平方范数恰为 $i e^{ivx} F+v^{-1}e^{ivx} F'$ 在测度膨胀空间的正交补投影平方范数。此处投影为 $1-\iota\iota^*$，作用于该函数乘 $\iota Z$。这是 $\Gamma_g=G(g'^2)-G(g')^2$ 的等号及 $Z$ 的内部实性。因此由两个投影相加，
$$
 \left|E_v\big(G(e^{ivx} F)Z\big)^{1/2}
             -\|F\|_{L^2(\zeta)}\right|
                         \le |v|^{-1}\|F'\|_{L^2(\zeta)} .          \tag{2}
$$

对 $w=v+h$，$|h|\le |v|/2$，有
$$
         E_v(Y^\natural_{w}-Y^\natural_v)^{1/2}
                        \le C\,|h|/\sqrt{|v|}.                     \tag{3}
$$
在 $v$ 的绝对值为一时由 [自旋尾稿](balance/spin.md#具有可积包络的增量) 的逐纤维一致 Lipschitz 及校正波的有理公式得出。任意 $v$ 用单位换元到另一枚实际切线，质量权 $M/v$ 随之化为新质量，普通向量范数多付 $\sqrt{|v|}$。反射给负参数。不要求一条切线有尺度律。

用 [乘子 (3)](spin.md#把自旋谱乘法化成换轴) 于 $Y^\natural_v$，写 $f(x)=\int\eta(h)e^{ihx}dh$。按 (3) 更换输入，得
$$
    \mathscr R(v) f(L_v)Y^\natural_v
        =\int \eta(h)N_{v+h}\,dh+O_{E_v^{1/2}}(|v|^{-1/2})
        =-G(e^{ivx}f(x)) Z+O_{E_v^{1/2}}(|v|^{-1/2}).
$$
第一式在 $|h|>|v|/2$ 外尾只用 $E_v(N_{v+h})^{1/2}\le C\sqrt{|v+h|}(1+|v+h|/|v|)$ 和迅降。第二式用 $f(0)=0$，先在长度紧带按普通向量读，再由 (2) 和闭图取完整等式。代回 (2) 得 (1)。

## 全律的必要障碍

记 $\sigma_s$ 为作用在实际切线集上的对数伸缩，$L=L_1$。将 (1) 用于 $\sigma_{\log R}X$，以 $R>0$ 为参数，换单位后有
$$
   \sqrt R\, E_1\big(f(L/R)N_{1,X}\big)^{1/2}
                   =\|f\|_{L^2(\zeta_{\sigma_{\log R}X})}
                                         +O_f(R^{-1/2}).             \tag{4}
$$
本式的换元方向由 [有限窗换元](balance/dispersion.md) 决定。具体来说，若 $X'=\sigma_{\log a}X$，则 $M'=aM$，$\Lambda'=\Lambda/a$。$N_{p,X'}$ 对应 $\sqrt a\, N_{p/a,X}$。因此将参数 $p=R$ 从 $X'$ 搬到 $X$ 的单位参数要取 $a=R$。
还有一种同纤维写法。$\int |f|^2d\zeta_{\sigma_{\log R}X}=R\int |f(x/R)|^2d\zeta_X(x)$，故
$$
    \left|E_1(f(L/R)N_{1,X})-
                \int |f(x/R)|^2d\zeta_X(x)\right|\le C_f R^{-3/2}.  \tag{5}
$$
这里两份平方根均为 $O(R^{-1/2})$，用一致长度尾及 (4) 即得。特别地，单切线上 $N_1$ 的 $M|S|$ 型值有限，当且仅当 $\int_{|x|>1}|x|d\zeta_X(x)<\infty$。以非负平方窗覆盖二幂环，(5) 乘 $R$ 后误差可和，且 $|L|(1+M^2)=2M|S|$。所以单枚切线的角向可积性还可能只反映其向前轨道上的积分。

若 C 失败，按 [全轨道角判据](balance/spin.md) 的候选链选 $\sigma$ 有限伸缩不变测度 $m$，记 $B=\int B_X(1)dm>0$。在其直积分上
$$
  \boxed{\quad \lim_{R\to\infty} R E_1(f(L/R)N_1)
             =\frac{B}{\pi}\int |f(x)|^2\,\frac{dx}{x^2} .\quad}     \tag{6}
$$
确实 (4) 两侧平方都可积，右侧由不变性有统一积分，先忽略它的误差项。设两份非负平方根为 $a_R,b_R$。由 $|a_R-b_R|\le C_f/\sqrt R$，
$$
       (a_R-b_R)^2\le C_f R^{-1/2}(a_R+b_R).
$$
右侧第一项由 $C_f E_1(N_{1,X})^{1/2}$ 支配且逐纤维趋零，支配函数一次可积，见 [可积包络](balance/spin.md#具有可积包络的增量)。第二项积分是 $O_f(R^{-1/2})$，因不变性和同一包络对 $b_1$ 适用。故 $a_R-b_R$ 二次范数趋零。$\int \zeta_X dm$ 由伸缩和反射确定为 $B\,dx/(\pi x^2)$，代回即得 (6)。

于是 (6) 可读到每一边的固定区间 $0<a<b$。对任一符号有
$$
 \lim_{R\to\infty} R E_1(\mathbf1_{\{aR<\pm L\le bR\}}N_1)
                         =\frac{B}{\pi}(1/a-1/b).
$$
先用光滑平方窗夹逼指标即可，$b=\infty$ 用二幂求和。故只须排除任一符号一段远自旋带在该尺度上的正首项。此处的 $N_1$ 也可换成 $Y_1^\natural$。

**核验边界。** (1)–(5) 是逐切线可检验的候选证明，依赖完整角换系的单纤维实现和剖面饱和。(6) 仍要求上游 07 局部选择和本端的全轨道归约。尚未从实际场得到任何单侧固定倍率带的严格改进。
