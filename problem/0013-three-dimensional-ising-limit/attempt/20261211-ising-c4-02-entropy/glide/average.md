# 无穷回归测度下的负部及有限竖线

Lacia，`ising-02`。使用[逐条相对熵 (1)–(2)](entropy.md)、[竖线 (1)](vertical.md)、[小幂回归](../infinite/weight.md)、07 [单倍率 (4)–(8)](../../20261211-ising-c4-07-radial-comparison/orbit/trace.md)及[任意维数的参照截断](../../20261211-conformal-locality/escape/length/upper.md)的候选前提。参照修正的单幂乘子来自同端 [ray 的全角矩阵 (3)–(4)](../ray/matrix.md)及其竖线延拓，下面给出有限实积分版，并估计整条竖线。

## 结果

若存在非固定切线，取[小幂回归 (1)](../infinite/weight.md)的非零测度 $m$。记
$$
        P_s(X)=P_X(1,1/2+is),\qquad
        k(X)=k_X(1/2)=\lim_{s\to\infty}P_s(X)/s
$$
取增广网。则有非负 $B\in L^1(m)$ 使
$$
    \boxed{\quad
      |\dot\Phi(X)|\le B(X),\qquad
        P_s(X)\ge-(1+s)B(X)\quad (s\ge0).
                 \quad}                                           \tag{1}
$$
$\Phi$ 如[相对熵稿](entropy.md)。因此允许 $m$ 总质量无穷，不要求 $k$ 正部可积，也有
$$
  \boxed{\qquad
     \liminf_{s\to\infty}\frac1s\int P_s(X)\,dm(X)
       \ \ge\ \int k(X)\,dm(X)>0 .
                  \qquad}                                        \tag{2}
$$
两处积分都可能是正无穷，均无须取有限部分。故实际模型只需在一列 $s\to\infty$ 上给出 $\int P_s\,dm\le o(s)$，便可排除此测度，再由[固定点选择](../../20261211-conformal-locality/light/selection.md#回到全部正实格距)得 C。未得到所需上盖。

## 有限表控制

若某个不变概率给非固定集正质量，则可取有限的 $m$，下文的包络直接取 $H(X)=1$，$r=1/2$。其余情形满足 07 [单倍率稿 (P)](../../20261211-ising-c4-07-radial-comparison/orbit/trace.md#结论)。取[小幂回归稿](../infinite/weight.md#同一个选取)的网格长 $\tau$ 和指数 $0<r<1$，取该网格在单倍率稿的有限表磁矩差 $d_j(X)$。对任意充分小的 $\lambda>0$，定义
$$
  H(X)=\sum_{j\in\mathbb Z} e^{-\lambda|j|\tau}d_j(X).
$$
它连续有界且 $H^r\in L^1(m)$。确实对真实流的任一近固定点连续段，按小幂回归稿 (2) 的证明，在实现网格的相位 $u\in[0,\tau]$ 上，段内完整步的 $d_j(\sigma_{-u}X)^r$ 之和有统一界。也可以测 $d_j(X)^r$，只须把每份固定测试及其参考窗按 $e^u$ 同时改变倍率。07 [停留 (3)](../../20261211-ising-c4-07-radial-comparison/orbit/length.md#靠近固定点集的区间)对这一紧几何一致。对段内各初相位 $0\le t\le\tau$ 同样成立，将 $d_0(\sigma_v X)^r$ 的时间积分按相位和整步数拆开便有统一界，至多两个端步用平凡界。按[回归分解 (5)](../balance/return.md#回归分解)即得 $d_0^r$ 可积。$m$ 不变和 $r$ 次幂次加性给 $H^r$ 可积。此论证并不要求每个 $X$ 一开始就在指定网格的极限集上。

令 $Q_X(v)=\log K_X(e^v)$。对所有 $v\in\mathbb R$ 有
$$
 \begin{aligned}
    |Q_X'(v)-Q_X'(0)|&\le C_\lambda e^{\lambda |v|} H(X),\\
    |Q_X''(v)|&\le C_{\lambda,\theta}
                     e^{\lambda\theta |v|}H(X)^\theta,
                          \qquad r<\theta<1 .
 \end{aligned}                                                       \tag{3}
$$
在有限测度分支两行直接用二点 Laplace 上盖。其余情形先看 $v\in[-1,1]$。07 单倍率稿 (8) 可以用分离点核和轴距一二点的商，具体为 $K_{\sigma_t X}(e^v)$。在该稿 (4) 的归一微分中先取收缩窗，再用同稿 (5) 的逐环带证明，迹预测在时间 $t+w$ 的费用为
$$
                  A(\sigma_{t+w}X)
                     \le C e^{\lambda|w|}\sup_j
                            e^{-\lambda|j\tau-t|}d_j(X)
                     \le C e^{\lambda(|t|+|w|)}H(X)
$$
由该稿 (7) 之后的估计，预先减小 $\lambda$ 即可。最近磁腿、内外行列式和远端混合的费用在 $e^{-1}\le e^v\le e$ 上一致。收缩窗的 $L^1$ 归一足够，因为在各固定分离小壳上的磁条件代表由[磁点预测](../../20261211-conformal-locality/local/point.md#外侧条件代表)一致控制，最近磁腿也只付该壳尺度的磁增益。故先保留内外截断再去窗，同一绝对上盖也可去截断。分母有统一正下界，左侧还原为
$$
       |Q_X'(v+t)-Q_X'(t)|\le C e^{\lambda |t|}H(X)
                                                \quad (|v|\le1).
$$
整数段累加即给 (3) 首式。二点 Laplace 表示和滑动幂给 $Q_X$ 的全部正阶导数一致有界。对 $Q_X'(t+v)-Q_X'(t)$ 在 $0\le v\le1$ 用有限差分求一阶导。若函数上界 $a<1$，以 $N$ 个节点、步长 $a^{1/N}/N$ 作插值，$N$ 阶余项和差商均为 $O_N(a^{1-1/N})$。取 $1-1/N>\theta$ 即得第二行。

于是[相对熵稿 (7)](entropy.md#取边与严格性)在 $0<h<1$ 用 $Q_X''$ 的界，在 $h\ge1$ 用 $Q_X'(v)-Q_X'(0)$ 的界，得
$$
                   |\dot\Phi(X)|\le C H(X)^\theta.                 \tag{4}
$$
这已给出 $\int \dot\Phi\,dm=0$ 和 $\int k\,dm>0$，先用回归平衡，再用相对熵稿 (2)。负部以 (4) 支配。

## 有限竖线的参照

给定 $1/2<D<3/4$，记 $F(v)=e^{2Dv}K_X(e^v)$，
$$
      d\omega(u)=\frac{du}{4\pi\sqrt{u(1-u)}}\quad (0<u<1),
        \qquad A(u,t)=\tfrac12\log\big(u(1+4t^2)\big).
$$
对 $s\ge0$ 定义
$$
 \begin{aligned}
   E_D(X,s)={}&\tfrac14 F'(0)-\int F'(A(u,0))d\omega(u)\\
            &+4\int_0^s\frac{s-t}{1+4t^2}
                             \int F''(A(u,t))d\omega(u)dt .
 \end{aligned}                                                      \tag{5}
$$
则
$$
                   P_s(X)+E_D(X,s)\ge0 .                           \tag{6}
$$
这里 $s=0$ 与[实中点参照 (1)](../../20261211-conformal-locality/escape/length/upper.md)完全相同。给出全部有限 $s$ 的证明。

沿用[全角矩阵 (3)](../ray/matrix.md#参照热波)中的 $W_a,G_{a,T},f_a$ 与 $E_D(a,b;\rho)$。按第一槽共轭的约定将该式扩到 $\Re a,\Re b>0$，第一槽向量参数取 $\bar a$。这时配对在 $a,b$ 分别全纯。确实在 $|\arg a|\le\pi/2-\epsilon$，由[矩阵稿 (6) 后的分部公式](../ray/matrix.md#一次矩阵退化)，
$$
     \|G_{a,T}\|_{L^2(\rho)}
        \le C_{D,\epsilon}e^{-c_\epsilon T/|a|}
                     \sum_{\delta=\delta_-,\delta_+}T^{-\delta/2},
       \qquad \delta_-=\alpha-1/2,\quad\delta_+=\beta-1/2.
$$
在 $T\ge |a|$，边界项及尾积分中的 $T/|a|$ 固定次幂由指数吸收。在 $T<|a|$，尾积分用 $l^{-\delta/2}\le T^{-\delta/2}$ 于 $l\ge T$，余下只积归一 Gamma 权。平方对 $T$ 积分得 $C_{D,\epsilon}\sum |a|^{1-\delta}$，$f'_a$ 有同阶上盖。由此延拓等式，再令 $a=w/(4l),b=(1-w)/(4l)$，$w=1/2+is$，按[线段公式 (1)](../../20261211-conformal-locality/light/single.md)作 $l$ 积分。$W$ 的两份参数相同，平方范数非负。所以只须验证 $E_D(a,b;\rho)$ 的线段变换为 (5)。

先取 $d\rho_\eta=M^{2\eta-1}dM$，$0<\eta<D-1/2$，记 $z=2D-1-2\eta>0$。此时 $F(v)=K_X(1)e^{zv}$，这里仅在这一验证中不要求 $K_X(1)=1$。按[全角矩阵的 Beta 积分](../ray/matrix.md#参照热波)，变换为
$$
                  K_X(1) z G_{z/2}(w),
$$
$-G_{z/2}''(w)=[w(1-w)]^{z/2-1}/\mathrm B(z/2,z/2)$，端点取零。$G_{z/2}$ 对中点偶，由其 Green 核在中点的积分及沿竖线的二阶导数得
$$
   G_{z/2}(1/2+is)=\tfrac14-C_z
            +4z C_z\int_0^s(s-t)(1+4t^2)^{z/2-1}dt,\qquad
     C_z=\int u^{z/2}d\omega(u)
        =\frac{\Gamma((1+z)/2)}{4\sqrt\pi\,\Gamma(1+z/2)} .
$$
具体地，中点值为 $1/4$ 减去 Beta 密度关于 $|w-1/2|$ 的一阶矩的一半。将 $[w(1-w)]^{z/2}$ 求一次导即可算该矩。沿竖线的正二阶导为上述 Beta 密度的全纯值，常数由 Gamma 倍角公式核对。代入便是 (5)。

按[一阶平均稿 (5) 的单质量反演](../../20261211-conformal-locality/escape/length/average.md#计算参考修正)，对一般 $\rho$ 取两端单点质量核之差。它在正质量紧带连续，且对这些 $\rho_\eta$ 绝对可积。左侧由上述 $G,f'$ 一致界和 Cauchy，右侧将磁二点换成 $2\pi e^{-M e^v-v}$，两次导数仅付 $M e^v$ 的固定多项式。按 $\rho_\eta$ 积绝对值后右侧只用 $e^{zv}$ 的相同上盖。故差核的 Mellin 变换在开带全纯并在实开段为零，差核处处为零。再对真实 $\rho$ 用同样的 $G,f'$ 上盖及二点滑动幂换序。$u$ 在零端只需 $2\beta-2D<1$，$s$ 此步固定。得 (5) 与 (6)。

## 统一上盖

取闭区间 $[d_-,d_+]\Subset(1/2,3/4)$，使 $[\alpha,\beta]$ 在其内部。令 $D$ 为 $-Q_X'(0)/2$ 投影到该闭区间的值。有
$$
                  |2D+Q_X'(0)|\le C H(X).
$$
在有限测度分支显然。其余情形 $H=0$ 由 07 单倍率控制给固定切线，故 $-Q'_X(0)/2\in[\alpha,\beta]$。连续性和紧性使所有 $H$ 充分小的切线均无须投影。结合 (3)，$F''=F((2D+Q'_X)^2+Q_X'')$，滑动幂和 $d_+-d_-<1/4$ 给
$$
       |F'(v)|+|F''(v)|\le C H(X)^\theta e^{\gamma |v|}
                        \qquad(v\in\mathbb R)
$$
其中可取 $\gamma=2(d_+-d_-)+\lambda<1$，平方项的一份因子只用一致上盖。代回 (5)，因为
$$
       e^{\gamma |A(u,t)|}
          \le u^{-\gamma/2}(1+4t^2)^{\gamma/2},\qquad
       \int_0^\infty (1+4t^2)^{-1+\gamma/2}dt<\infty ,
$$
有 $|E_D(X,s)|\le C(1+s)H(X)^\theta$，即 (1)。在 $s\ge1$ 用可积下盖，Fatou 给 (2)。可测性可按[增广截锥的强预解连续性](../infinite/cone.md)及[有限截锥点波谱尾](../charge.md#域与极限)读出，或直接用[可测图](../axis.md#图投影)的增广版本。

**限制。** 对有限 $s$ 的正部没有取得统一可积上盖。式 (2) 只给必要的严格正性，未推导实际的反向符号。
