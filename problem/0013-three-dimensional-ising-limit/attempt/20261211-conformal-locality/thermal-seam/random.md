# 同一张随机铁磁图的有界二次成本

采用[乘积标签 (1)–(7)](overlap.md)及[格环传递](ring.md)的候选输入。这里不要求在两种物理图之间配出共同样本。给定各环的标签后只有一张图，读数和速度都在该图的标签上计算。尚缺下面 (5) 的上界。

## 图上两种远端读数

取 $R_1<\cdots<R_l$，要求[辅助环](overlap.md) $B_{R_j}$ 互不接触。给定各环上的 $q^j$，在 (1) 所定的图 $G$ 上记
$$
   M_G=\lim_{L\to\infty}
           \frac{E_G\sigma_0\sigma_{Le_3}}{G_{\rm full}(0,Le_3)},
   \qquad
   D_G=\lim_{L\to\infty}
           \frac{E_G T_0\sigma_{Le_3}}{G_{\rm full}(0,Le_3)} .
$$
$G_{\rm full}$ 为原临界核。再记 $T_L=(\sigma_{Le_3}-\sigma_{-Le_3})/2$，令
$$
          N_G=\lim_{L\to\infty}
                 \frac{E_G T_0T_L}{E_{\rm full}T_0T_L} .
$$
改动只在有限集内，故三者由有号首项和镜奇首项存在。单个 $G$ 未必关于站镜对称，$N_G$ 必须在远端也用半差，**不保证非负**。$M_G\ge0$ 且 $|D_G|\le(\tanh\beta_c)^{-1}M_G$，因为中心的两枚竖键未动，GKS 可沿这两条短路径比较各自的磁腿。记标签联合律为 $\mathbb P$，则 $\mathbb E M_G=\mathbb E N_G=1$，$\mathbb E D_G=0$。于是有第二个真正的概率律
$$
                       d\mathbb P_*=M_G\,d\mathbb P .
$$
若 $M_G=0$，记 $D_G/M_G=0$。

对任一由各环体窗 $Z_{R_j}$ 生成的可微函数 $F$，令 $\mathsf U_j$ 和 $\mathsf B_j$ 只按[乘积稿 (3)](overlap.md)改变第 $j$ 个环的输入。写
$$
 \begin{aligned}
    \mathcal A(F)&=-\frac12\mathbb E_*
            \left[\frac{D_G}{M_G}\sum_{j=1}^l R_j\mathsf U_j F\right],\\
    \mathcal B(F)&=-\frac12\mathbb E_*
            \left[\frac{D_G}{M_G}\sum_{j=1}^l R_j\mathsf B_j F\right].
 \end{aligned}                                                     \tag{1}
$$
$R_j$ 使所有窗同时承受**原格坐标中同一个**二次速度 $|x|^2e_3-2x_3x$ 及同一个线性权 $-4x_3$。例如 $\mathsf U_j$ 在确定窗 $R_j^{-3} f(x/R_j)$ 上应用时，按原格坐标求 $-\operatorname{div}(v f_{R_j})$ 正好出现这个 $R_j$。只对确定窗求导，未给 $q$ 的格点值作插值。

## 固定模板的乘积

任取一枚[乘积稿](overlap.md)中的 $H$，取 $t>0$ 满足 $t\|H\|_\infty<1/2$。用同一个模板和同一个 $t$ 令
$$
           F_l=\prod_{j=1}^l (1+t H_{R_j}/\sqrt l).
                                                                    \tag{2}
$$
沿趋向同一切线的原格列，$\mathop{\rm Lim}$ 表先送最外半径直到最内半径的逐次极限。设 $H$ 的
$$
                          e=m=n=b=0 .
$$
则有
$$
 \boxed{\begin{aligned}
     \mathop{\rm Lim}\mathbb E F_l
       &=\mathop{\rm Lim}\mathbb E_* F_l
         =\mathop{\rm Lim}\mathbb E[N_G F_l]=1,\\
     \mathop{\rm Lim}\mathcal A(F_l)&= t\sqrt l\,a(H),\qquad
     \mathop{\rm Lim}\mathcal B(F_l)=0,\\
     \mathop{\rm Lim}\mathbb E F_l^2
       &\le e^{t^2\|H\|_\infty^2},\qquad
     \mathop{\rm Lim}\mathbb E_* F_l^2
       \le e^{t^2\|H\|_\infty^2}.
 \end{aligned}}                                                     \tag{3}
$$
因此所有读数严格正，两张概率下的二次成本都没有随环数增加。若把每个因子换成 $\exp(i t H_{R_j}/\sqrt l)$，则有逐样本绝对值一，增长结论中还会出现二阶的阻尼，下面另述。

证明时先恢复完整 $\sigma$ 及各环独立的 $\tau$。每枚单环函数可先对其自己的 $\tau$ 求期望。于是三项静态系数逐个相乘，分别由相对混合、有号首项、镜奇首项。对 $\mathcal A$，若导数落在内环，则配新外环时只用普通有号首项。若导数落在新环，则内侧 $T_0$ 乘各静态密度后为镜奇，故用镜奇首项。$R\mathsf U H_R$ 在平均 $\tau$ 后的一次代价至多 $C_H R$，误差由内壳 $o(g_R/R)$ 与外壳 $O(1/g_R)$ 吸收。$\mathcal B$ 同理。因而一般乘积 $F=\prod_j J_{j,R_j}$ 满足
$$
       \mathop{\rm Lim}\mathcal A(F)
            =\sum_{j=1}^l
                \prod_{i<j} n(J_i)\,a(J_j)\prod_{i>j}m(J_i) .       \tag{4}
$$
这里 $J_j$ 是固定光滑有界模板，导数及 (4) 所用各矩只需满足[乘积稿 (4)](overlap.md)的传递。$N_G$ 的定义与这一步相容，因为整体静态读数在同时反射下为偶。代入 (2)，得到 (3) 前两行。代入每因子平方，由 $m$ 在非负读数上为正、$m(1)=1$，即得末行。

对绝对值一版本，令 $J=\exp(i tH/\sqrt l)$。有 $m(J)=1+O_H(t^2/l)$、$n(J)=1+O_H(t^2/l)$，$a(J)=i t a(H)/\sqrt l+O_H(t^2/l)$。这是 (3) 中五个线性泛函的环内一次范数界和 $E|\mathsf U H|<\infty$ 给出的，未用 $n$ 的正性。取 $a(H)=1$，固定充分小 $t>0$，(4) 便给虚部至少 $t\sqrt l/2$。

## 比较器

对每一条实际切线和每枚上述固定模板，要求
$$
         e=m=n=b=0
          \quad\Longrightarrow\quad
        \liminf_{l\to\infty}\frac1{\sqrt l}
                  \big|\mathop{\rm Lim}\mathcal A(F_l)\big|=0 .       \tag{5}
$$
由 (3) 与[乘积稿 (5)–(7)](overlap.md)，(5) 与每条切线各有尺度律等价。若无尺度律，真实有限环上的严格反例可在任意有限半径下限之后取到，同时将 (3) 第一行的误差和 $\mathcal B$ 取到任意小。使用 07 端[消漂](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)等候选输入，(5) 即与完整 C 等价。

对这里的 $F_l$，总和 (1) 前的随机磁比绝对值已有固定上界，(3) 的二次成本亦有界。**不能**据此在 Cauchy 中直接丢掉 (1) 的各枚 $R_j$。按环分别作镜奇投影可以消去每枚 $R_j$，但仅给 $O_H(\sqrt l)$，仍允许 (3) 的严格反例。
