# 分位标记下任意外波的算子范数消去

**ising-05，Lacia，候选证明。** 使用[单轴模型的真空态 (1)–(5)](point.md)、06 [位差的绝对连续性 (1)](../../20261211-c4-06-exterior-response/scalar/atom.md)、02 [分位数的质量二次型 (1)–(3)](../../20261211-ising-c4-02-entropy/review/rank.md)。换单位沿用 07 [粒子模型 (3)](../../20261211-ising-c4-07-radial-comparison/massless/particle.md#法向平移)的适配标架。这里固定成功分位标记和内部向量，容许两个外动量上的整个二次单位球随目标任意变动。

## 命题

固定一枚实际源切线 $X$，取 $Y_\delta=\sigma_{\log\delta}X$。在适配 $b=P\cdot n$ 的标架中，把目标的内部空间识别回源 $\mathcal K$。设 $q=k=-P\cdot e$，$a=P\cdot d$。去真空的目标空间写为
$$
  L^2\left(\frac{db\,dq}{2b};\mathcal K\right),\qquad
  a=\frac{q^2+\delta^2 M^2}{2b},\quad
  H_{n,g}=b\int g(Y+x/\delta)\,\rho_\omega(dx),\qquad Y=i\partial_q.
$$
$M,\rho$ 属于源，$Y$ 只作用外变量。由内部谱的光向位置概率 $\rho_\omega$，依 02 取一枚分位函数 $K$。令 $S$ 为其平滑分位权支撑严格落在一枚原子的开分位区间内的事件。在 $S$ 上有 $K=x_*$ 为那一原子的位置，$w=\rho_\omega(\{K\})\ge w_0>0$，$w_0$ 可取这枚固定权支撑的直径。谱重数保留在 $\mathcal K$ 中。

取任一 $u\in\mathbf1_S\mathcal K$，及紧矩形 $D=[b_-,b_+]\times[-Q,Q]$，$b_->0$。定义
$$
         (J_\delta F)(b,q,\omega)
              =e^{iq K(\omega)/\delta}u(\omega) F(b,q),
            \qquad F\in L^2(D,db\,dq/(2b)).
$$
对任一固定有界菱形 $O$，有
$$
     \boxed{\quad\lim_{\delta\downarrow0}
        \sup_{A\in\mathcal M_{Y_\delta}(O),\ \|A\|\le1}
      \big\| J_\delta^*(A-\langle\Omega_\delta,A\Omega_\delta\rangle)
                        J_\delta\big\|=0.\quad}                    \tag{1}
$$
上确界可再含 $O$ 沿 $n,e$ 的任意平移。$F$ 无需关于 $b,q$ 连续，且两变量可任意相关。固定有限多个这样的 $u$ 和共同分位权时，所有交叉压缩也成立。该式没有对 $u$ 的整个单位球取上确界。

## 用任意外波作模型

沿任一 $\delta_j\downarrow0$ 取目标收敛子列与超滤。令 $\mathcal F$ 为标量 $L^2(db\,dq/(2b))$ 的超积中由全体共同紧矩形内的列所闭张成的空间，允许矩形随逼近扩大。先用 $u$ 和 $[F_j]$ 的有限张量和，由逐项内积等式，$[J_{\delta_j}F_j]$ 给出等距
$$
        \mathcal J:\mathcal F\otimes \mathbf1_S\mathcal K
                        \longrightarrow \mathcal L .                 \tag{2}
$$
尚需说明像的物理能量紧性，以及模型的交织关系。

$b,k$ 两个动量自动传递。法向动量在模型上应为
$$
                         a_*=\frac{q^2}{2bw}.
$$
在每个固定紧矩形内，对每个固定 $u$ 与实 $t$，有
$$
 \sup_{(b,q)\in D}
   \left\|\left(
     e^{-iqK/\delta}\exp\left(\frac{it(q^2+\delta^2 M^2)}{2b}\right)
           e^{iqK/\delta}-e^{it a_*}\right)u\right\|\longrightarrow0 .
                                                                    \tag{3}
$$
在 $|q|\ge\varepsilon$ 上由 02 的分位数强预解极限，参数 $q/\delta$ 的模一致趋无穷。各固定输入的共轭质量平方除以 $(q/\delta)^2$ 的谱测度紧，因为极限质量平方乘子 $1/w-1$ 在 $S$ 上有界。先截共同谱紧段，再用 $tq^2/(2b)$ 的紧性给出一致连续演算。在 $|q|<\varepsilon$ 上，把 $u$ 在普通范数逼近为 $u'\in\operatorname{Dom}M$，该逼近无需支于 $S$。由 [02 分位数 (1)](../../20261211-ising-c4-02-entropy/review/rank.md)，
$$
     \delta\|M e^{iqK/\delta}u'\|
          \le \delta\|M u'\|+C |q|\|u'\|.
$$
用 $|e^{iz}-1|\le 2\sqrt{|z|}$ 控制第一酉与单位的差，另一端在 $u$ 上直接用 $w\ge w_0$。送 $\delta$、$\varepsilon$ 至零再解除逼近，证 (3)。同一估计给 $a$ 的共同谱尾紧性。故 (2) 的确落入能量紧空间，$a$ 的酉作用为所述模型。联合连续乘子 $e^{it a_*}$ 在紧矩形和 $[w_0,1]$ 上用分离变量逼近即可。

在 $Y$ 表示乘以 $e^{iqK/\delta}$ 使横位置在共轭后成为 $Y-K/\delta$。对紧支光滑 $g$ 令
$$
       R_{\delta,g}(y,\omega)=
            \int_{x\ne K}g(y+(x-K)/\delta)\rho_\omega(dx) .
$$
有
$$
        \sup_y\|R_{\delta,g}(y,\cdot)u\|_{\mathcal K}\to0 .          \tag{4}
$$
确实以 $d\nu_u(\omega)=\|u(\omega)\|^2d\sigma(\omega)$，将 $\mathbf1_{x\ne K}\,\rho_\omega(dx)d\nu_u$ 推前至 $x-K$。它受两次取样 $\mathbf1_{x\ne z}\rho_\omega(dx)\rho_\omega(dz)d\nu_u$ 对 $x-z$ 的推前乘 $w_0^{-1}$ 控制，因为 $\rho_\omega(\{K\})\ge w_0$。后者为有限无原子测度，见 06 的零集结论。对 $\rho$ 作 Cauchy 后只需控制长度 $O_g(\delta)$ 的任意移动区间质量，便得 (4)。由此 (2) 对剖面荷的交织是
$$
                         H'_{n,g}=b w g(Y) .                        \tag{5}
$$
$g(Y)$ 仍保持外波的 $q$ 紧性，因在 $q$ 上只是一份固定 Schwartz 卷积。对 $b$ 的紧段可先工作于有界算子，再逐段延伸。式 (3)、(4) 对每个外波单位球一致，故适用于任意序列，不要求外波固定。

## 分离横坐标逃逸

令 $\mathcal G$ 为 $L^2(db/(2b))$ 超积中共同正紧带列的闭张成。自然嵌入
$$
            \mathcal G\otimes L^2(dq)\subset\mathcal F .
$$
以 $\mathcal F_0$ 表此像。它约化 $b,k$ 和每份 $g(Y)$。对 $[F_j]\perp\mathcal F_0$ 有
$$
                    \lim_{\mathcal U}\|g(Y)F_j\|_2=0 .             \tag{6}
$$
先截 $q$ 到共同紧带，截断保正交性。$g(Y)\mathbf1_{|q|\le Q}$ 在 $q$ 这一因子上为 Hilbert–Schmidt 算子，故可按范数用有限秩逼近。每个固定 $q$ 测试与 $F_j$ 配对所得的 $b$ 波的范数沿超滤趋零，否则以此波的归一化为 $\mathcal G$ 中测试即矛盾。去 $q$ 截断得 (6)。这是在 $q$ 因子上的紧性，没有把 $b$ 因子也当成紧的。

在 $\mathcal F_0\otimes\mathbf1_S\mathcal K$ 上，由 (3)、(5)，(2) 的像满足[单点模型 (2)](point.md)，参数为 $l=bw$、$\beta=b(1-w)$。这里允许附加重数空间 $\mathcal G$，横向变量仍是完整的 $L^2(dq)$。由该稿 (1) 诱导真空。另一部分由 (5)–(6) 被所有固定紧横窗荷消去，所以在 $\ker B$，由[底态稿 (2)](ground.md)也诱导真空。两部分均属于真空重数表示的 $\mathbb C\Omega_Y\otimes\mathcal K_s$，故所有交叉配对同样只是内积乘真空值。

最后反设 (1) 失效，按复极化选外波单位向量列与局域算子列。由上面的能量紧性，取越来越大固定物理能量带时，带外误差沿超滤一致小。按[薄带稿 (2)](strip.md#局域有界算子)的小时间卷积转为局域列即可得矛盾。沿 $n,e$ 的任意移动只需在 $F$ 乘相位，仍在同一单位球。
