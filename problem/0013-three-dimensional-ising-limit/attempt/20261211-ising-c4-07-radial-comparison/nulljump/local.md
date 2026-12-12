# 不带质量权的奇行与固定动量区间

Lacia，ising-c4-07。采用[逐切线 (1)–(11)](fiber.md)、[三变量消去](cycle.md)及[分离能量](gap.md)的全部候选前提。$U_p$、$\Pi_w$ 是该组三页的换轴波和横反射奇投影。这里改用
$$
              e_X(p)=\|\Pi_w U_p\|^2,\qquad B=B_X(1).
$$
本页 $e_X$ 不带质量一阶图权。以下所有常数均对实际切线一致。

## 整轴的幂次下盖

有常数 $c>0,k\ge1$ 使
$$
      \boxed{\qquad
            \int_{\mathbb R}(\omega*\omega)(t)
                 e_{X_t}(1)\,dt\ \ge c B^k .
         \qquad}                                                     \tag{1}
$$
其中 $\omega(t)=(\pi_{\rm c}\cosh t)^{-1}$。确实[逐切线稿 (4)–(7)](fiber.md#第一次平均的-stieltjes-式)中只把 $\kappa w_j(p)-w_j''(p)$ 同另一枚普通波配对。该稿 (9) 也只用普通范数，(11) 的图权来自独立的长度双对易式。[三变量消去 (6)](cycle.md#参考项和轴误差)只需 $\langle W f_s,\kappa W f_y\rangle$。最后的能量式直接使用真实的 $U_p$ 与其图范数统一上盖，无须另控制 $\Pi_w U_p$ 的图小量。所以三页的证明全程可将 $E$ 换为 $e$，且 $e_{X_t}(p)=p\,e_{X_{t-\log p}}(1)$。

由正性，对任意伸缩不变的正 $\sigma$ 有限测度，
$$
           \int e_X(1)d\mathfrak m(X)
                      \ \ge c\int B_X(1)^k d\mathfrak m(X).
$$
若采用 [02 的无穷测度记号 (1)](../../20261211-ising-c4-02-entropy/infinite/cutoff.md#输入和结论)，$B_{\mathfrak m}=\int B_X(1)d\mathfrak m$ 有限，则
$$
       \boxed{\qquad
         2 B_{\mathfrak m}-J
          =\int\|U_1\|_X^2d\mathfrak m\ge c\int B_X(1)^k d\mathfrak m .
         \qquad}                                                     \tag{2}
$$
这里严格余量可完全在横反射奇行上取得。若采用 [02 的小幂可积性 (1)、(3)–(4)](../../20261211-ising-c4-02-entropy/infinite/weight.md#逐条切线的包络)，则[能量差稿末尾](gap.md#由两个伸缩窗回到单条切线)的 Hölder 下盖可取 $\gamma=r/2$，$r$ 为所引小幂。事实上同一包络给 $B_X(1)\le C W(X)^2$。按真长度二幂段求和，用 $|\nu(1)|\le C\min(1,\Lambda^2)$ 及尾平方上盖 $C L^{-1}\max(L^{2d},L^{-2d})W(X)^2$，任一固定 $0<d<1/2$ 即可。

## 固定紧区间

设 $B>0$。对任意闭区间 $I\Subset(0,\infty)$、$|I|>0$，存在 $C_I,c_I,K_I>0$，使
$$
 \boxed{\qquad
       \int_I e_X(p)\,dp\ \ge\ c_I\exp(-C_I B^{-K_I}),
       \qquad
       \#\{p\in I:e_X(p)=0\}\le C_I B^{-K_I}.
       \qquad}                                                       \tag{3}
$$
只读普通范数。第二式亦可按 $\Pi_w U_p$ 的向量全纯零点重数计。第一式的开区间下盖比整轴的幂次弱，不将二者等同。

证明。令
$$
             f(s)=e^{-s/2}\Pi_w U_{\exp s},\qquad s\in\mathbb R .
$$
$f$ 在 $|\Im s|<\pi_{\rm c}/2$ 有全纯延拓，任一闭内条带上一致有界。对 $|\Re s|\le1$，按 04 [右半平面式 (3)](../../20261211-scale-information/relative/fiber.md#先从奇行恢复常密度) 用有理质量波及显式长度尾。这里 $U_p$ 的复参数由 $\kappa w(p)-w''(p)$ 指定，无须将实换轴相位逐个自旋复化。一般实部用单纤维换单位将 $\Re s$ 平移到零，$e^{-s/2}$ 恰去掉单位系数，以全纯唯一性得到统一上盖。

由 (1)，$\int (\omega*\omega)(t)\|f(-t)\|^2dt\ge c B^k$。两份权的卷积由 $C e^{-|t|/2}$ 上盖。去掉尾部可取
$$
         |s_*|\le C\log(C/B),\qquad \|f(s_*)\|\ge c' B^{k/2}.
$$
先在 $s_*$ 方向取单位内积，再除以统一常数，得标量全纯函数 $g$，在 $|\Im s|\le\pi_{\rm c}/3$ 上模至多一，$|g(s_*)|\ge c'' B^{k/2}$。

设 $d=\int_I e_X(p)dp$。在 $\log I$ 的一个固定内段，$g$ 由 Cauchy 在同一实段有统一 Lipschitz 常数，因而 $\sup|g|\le C_I d^{1/3}$。可先在最高点附近取长度与该值同阶的小段，用一次二次范数下盖，再用 $dp=e^s ds$ 和紧段权比较。若 $d$ 离零则第一式平凡。否则在一个固定小圆盘内以该实段为裂口，用两常数定理，将小量传到一枚固定半径的内圆盘。再沿实轴到 $s_*$ 用等半径步长作三圆比较，每次只将小量取固定的 $\theta$ 次幂，$0<\theta<1$，因外部上盖为一。步数至多 $C_I+C|s_*|$。所以
$$
           c'' B^{k/2}\le |g(s_*)|
                    \le (C_I d^{1/3})^{c_I\exp(-C|s_*|)} .
$$
取对数并吸收一次 $\log(C/B)$ 即得第一式。

为计零点，用 $z=\tanh(3(s-s_*)/4)$ 将 $|\Im s|<\pi_{\rm c}/3$ 映到单位圆盘，$s_*$ 送到零。$\log I$ 中各点的像满足 $1-|z|\ge c_I e^{-3|s_*|/2}$。对任意有限组零点，逐次除以相应 Blaschke 因子并在零点评价，得到这些 $1-|z|$ 之和至多 $\log(1/|g(s_*)|)$。故有第二式，扩大 $K_I$ 即可共用一份幂。所有向量零点均是相应标量零点，重数不减。证毕。

以上均是条件下盖，没有找到原格上使这些量为零的机制。
