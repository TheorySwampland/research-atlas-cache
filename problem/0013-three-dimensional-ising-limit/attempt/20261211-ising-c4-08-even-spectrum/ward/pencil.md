# 一阶型的两侧自伴逼近

在[增广网](algebra.md)中，取[二阶矩识别](equality.md)及[抛物线型等式 (2)](radial.md)为候选输入。亦可用 [02 精确内部型](../../20261211-ising-c4-02-entropy/review/internal.md)。这里 $Q=b(Y^2+h)=Q_*$，$D$ 仅指 $i[a,Q]/2$ 的一阶型。下列自伴族在参数非零时确实存在。原点处的收敛仍需估计。

## 截锥顶点与公共域

对实 $t\ne0$ 置
$$
      L_t=e^{it a}e^{iQ/(2t)},\qquad
      K_t=L_t^* B L_t,\qquad T_t(s)=e^{isK_t}.
$$
$t>0$ 时 $\operatorname{Ad}L_t\mathcal N=\mathcal M(I^+(0)\cap\{u<t\})$，$\mathcal N=\mathcal M(W)$。$t<0$ 时由楔反射给 $\operatorname{Ad}L_t\mathcal N=\mathcal M(I^-(0)\cap\{u>t\})'$。推进正参数把两种截锥均送入自身。故
$$
 \begin{aligned}
  \operatorname{Ad}T_t(s)\mathcal N&\subset\mathcal N\quad(s\ge0,\ t>0),\\
  \operatorname{Ad}T_t(s)\mathcal N&\supset\mathcal N\quad(s\ge0,\ t<0).
 \end{aligned}                                                       \tag{1}
$$
真空均固定。显式公式为
$$
  T_t(s)=e^{-iQ/(2t)}e^{-it(1-e^{-s})a}
                        e^{i e^s Q/(2t)} e^{isB},\qquad
  e^{irB}T_t(s)e^{-irB}=T_{t e^{-r}}(s).                             \tag{2}
$$

设 $\mathcal W=\operatorname{Dom}|B|^{1/2}\cap\mathcal V$，$\mathcal V$ 沿用[径向稿](radial.md)。在 $\mathcal W$ 上按型，
$$
                        \boxed{\quad K_t=B-D-t a.\quad}               \tag{3}
$$
说明其域。$e^{isB},e^{iva},e^{icQ}$ 都保持 $\mathcal V$，由仿射群、[法向位移 (5)](domain.md) 和 [抛物线型等式](radial.md)。再用 [domain (2)](domain.md) 的半阶 Gagliardo 积分，各自及其逆均保持 $\mathcal W$，且在该图范数强连续。后一断言对 $a,Q$ 可将半阶差分写成原向量差分和仿射相位差分，两部分分别用支配收敛与相应一阶绝对矩。各群在紧参数集上的图范数一致有界。$\mathcal W$ 在 $\operatorname{Dom}|B|^{1/2}$ 图中稠密，可用小推进卷积及 $\mathcal V$ 的 Hilbert 稠密性。故它也是每个 $\operatorname{Dom}|K_t|^{1/2}$ 的图核。

$L_t$ 是已给定的酉，故 $K_t$ 的期望可以先用 $e^{-ita}B e^{ita}=B-ta$，再用 $e^{-icQ}B e^{icQ}=B+cQ$，均在上述域按型读。以 $c=1/(2t)$ 得
$$
          K_t=B+cQ-t(a+2cD+2c^2Q)=B-D-ta .
$$
这并不把非半有界型的和自动认成自伴算子，(3) 右边是左边的有限谱一阶绝对矩域上的限制。

## 参数的全纯压缩

对 $s\ge0$，$T_t(s)$ 在 $\Im t<0$ 有算子值全纯收缩延拓，实轴除零外取回 (2)。确实令 $C=\Im(1/(2t))>0$，$\delta=-(1-e^{-s})\Im t$。在 (2) 中间三个含 $a,Q$ 的因子，去掉最外两份 $Q$ 的实酉后是
$$
       e^{C Q}e^{-\delta a-i(1-e^{-s})(\Re t)a}e^{-e^s C Q}.
$$
仅对纯虚 $t$ 可直接应用 [02 热核 (2)](../../20261211-ising-c4-02-entropy/heat.md)。一般 $t$ 使用该稿同一条带证明的**复参数**。具体固定 $t_0>0$，在 $0<\Im z<\pi$ 内延拓
$$
             e^{izB}T_{t_0}(s)e^{-izB}.
$$
实边界为酉，顶边界由 $T_{t_0}(s)K(W)\subset K(W)$ 及 Tomita 关系给 $J_W T_{t_0}(s)J_W$ 的实推进共轭。故整个条带收缩，由有限推进谱带和三线定理即可。取 $t=t_0e^{-z}$。在两端有界 $Q$ 谱带的矩阵元上，(2) 右边把 $t$ 换为该复数即给同一延拓，因中间的 $a$ 指数收缩且两侧紧谱，正实边值一致。顶边界也与 $t<0$ 的 (2) 相同。此论证不把 $\Re t$ 的法向酉从两个 $Q$ 指数之间直接移走。

不同 $s\ge0$ 的群乘法在半平面内仍成立，由弱全纯一致有界、实正边界的强连续及一维唯一性。尤其在 $t=-i\eta,\ \eta>0$，得到收缩半群
$$
        T_{-i\eta}(s)=
          e^{Q/(2\eta)}e^{-\eta(1-e^{-s})a}
                         e^{-e^s Q/(2\eta)}e^{isB}.                  \tag{4}
$$
可先按外端有界谱带读。$s\downarrow0$ 时这些矩阵元趋恒等，收缩性给强连续。

## 精确交叉式

对非零实 $t,r$，$\xi,\eta\in\mathcal W$，任意实 $s$，
$$
 \boxed{\quad
  \langle T_t(s)\xi,T_r(s)\eta\rangle-\langle\xi,\eta\rangle
      =i(t-r)\int_0^s
          \langle\sqrt a\,T_t(v)\xi,\sqrt a\,T_r(v)\eta\rangle\,dv .
       \quad}                                                       \tag{5}
$$
对左边求导，两份单独差商按 $K_t,K_r$ 的半阶型域得到。两份向量增量的乘积是 $o(|\Delta s|)$，也由一阶绝对谱矩。轨道在 $\mathcal W$ 中连续，(3) 相减即得 (5)。由 (2) 用 $r=t e^{-w}$ 和右向量 $e^{iwB}\xi$ 代入 (5)，令 $w\to0$ 还得
$$
      \langle T_t(s)\xi,B T_t(s)\xi\rangle-\langle\xi,B\xi\rangle
                        =t\int_0^s\|\sqrt a\,T_t(v)\xi\|^2dv .        \tag{6}
$$
特别是 (1) 两侧的模差可直接由法向能量积分读出。对 $t\ne0$ 的每个紧邻域，(2) 与图强连续性给取极限所需的一致上盖。

## 不用一阶核的充分条件

对稠密的 $\xi\in\mathcal W$、任意 $S>0$，若有
$$
  \sum_{j\ge1}
    \left(2^{-j}\sup_{2^{-j-1}\le |t|\le 2^{-j}}
                \int_{-S}^S\|\sqrt a\,T_t(v)\xi\|^2\,dv\right)^{1/2}
                    <\infty,                                       \tag{7}
$$
则 $T_t(s)$ 在 $t\to0$ 时从两侧强收敛到同一个保真空酉群 $T(s)$，局部一致于实 $s$。它保持楔代数并与推进对易。事实上对相邻二幂段以及正负两侧，令 (5) 中 $\eta=\xi$，两向量差的范数平方为左边实部的 $-2$ 倍。用 Cauchy 不等式，范数由 (7) 中相应的相邻两项之和乘常数控制。逐段相加得 Cauchy 性，正负 $s$ 同时收敛得酉群，(1) 和 (2) 取极限即得所述性质。这里 (7) 仅需法向能量有严格慢于 $|t|^{-1}$ 的幂增长即可，由 (6) 也可检验推进期望差。

若另有实 $s$ 紧集上 $T_t(s)$ 在 $\mathcal W$ 图范数的一致有界性，则 (7) 自动成立。此时极限保 $\mathcal W$，由闭图弱紧性可在 (3) 的弱演化式中令 $t\to0$，给 $T(s)$ 在该域的一阶生成型为 $B-D$。又按 [radial (2)](radial.md)，
$$
       e^{-icQ}(B-D)e^{icQ}=B-D-cQ.
$$
配合 $T(s)$ 在 $\mathcal W$ 的相应图连续性可恢复 $Q$ 的仿射作用。这里只把图控制作为更强的充分前提。现有二阶型公式本身尚未推出 (7)。
