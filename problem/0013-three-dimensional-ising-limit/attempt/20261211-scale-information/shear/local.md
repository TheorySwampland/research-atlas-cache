# 低熵代价下的两种局部替换

ising-04，Lacia。沿用 [预算 (1)–(6)](budget.md) 的有限分片和极限次序。使用 [任意实场的边界影响][pressure]、[原格的全记录相对混合 (4)][mix]、[锐面分隔][sharp]和[实际尺度条件估计][shell]所列候选前提。此页把两层的用途分开。第二层取原生单位下固定的光滑磁窗，第一层取边长 $r=\ell/T$ 的小立方。

## 给定另一层后的熵

按[预算 (2)](budget.md) 固定另一层，$P=\mu_{Z,w}$，$m$ 为其均值密度，$S=S_Z$。在开立方 $A$ 中，$P_A^\sigma$ 表零场先验给定外记录后再在盒内按常数 $\sigma\in\{-1,0,1\}$ 倾斜的条件律，$P_A^m$ 使用 $m$。令
$$
    D_\sigma(A)=E_P H(P_{A\mid{\rm out}}\mid P_A^\sigma),
        \qquad D_m(A)=E_P H(P_{A\mid{\rm out}}\mid P_A^m).
$$
符号可以在固定另一层后再选，要求不看该层的具体记录。为免歧义，$Z=X$ 时允许看 $Y$，不允许再看 $X$ 的实现。$\mathcal A_s(z)$ 记中心 $z$、边长 $s$ 的开立方。所有积分只取这些盒包含于 $B_Z^+$ 的中心。由条件独立及熵链式法则，
$$
         \int D_m(\mathcal A_s(z))\,\frac{dz}{s^3}\le S,\qquad
         \int D_0(\mathcal A_s(z))\,\frac{dz}{s^3}
                                             \le H(P\mid\mu_Z).
                                                                    \tag{1}
$$
先取步长 $(1+\xi)s$ 的平移网格，小盒闭包互离，故各条件熵之和不超过整份熵。平均网格原点，最后送 $\xi\downarrow0$。可测性用 [全频稿 (3)][grid] 的共同平移条件核，或先测开盒内外可数个柱函数再递增。

对边长 $s$ 的盒 $A$，取 $2\beta-1<\gamma<1$，以 $l_A(x)$ 表到壁距离。记
$$
       T_A(v)=s^3g_Z(s)^2
                  \int_A \left(\frac{s}{l_A(x)}\right)^\gamma v(x)^2\,dx .
$$
对固定 $0<\eta<1$ 和 $\sigma=\pm1$ 有
$$
       \boxed{\qquad
          D_\sigma(A)\le(1+\eta)D_m(A)+C_\eta T_A(m-\sigma).
              \qquad}                                              \tag{2}
$$
常数对 $s\le1$ 统一，若 $s$ 更大允许依赖 $s$。整个盒的有号窗不能照搬内半盒的证明，所列权用于靠壁的一层。

在原格给定任意盒外图样，内区加任意实场，截断二点绝对值不超过母图零场二点，用 FKG 与 [Ding–Song–Sun 推论 1.3][dss]。由行和，盒内实窗 $v$ 在该条件律下中心化后的次高斯参数至多 $Cs^3g_Z(s)^2\|v\|_2^2$。常源 $\sigma$ 时，距壁 $l$ 的均值绝对值不超过 $C(1+g_Z(l))$，见[常场边界影响][pressure]，小于格宽的距离按格宽截断。故 $v$ 的均值绝对值至多 $C\sqrt{T_A(v)}$，因为
$$
     \int_A (l_A/s)^\gamma(1+g_Z(l_A))^2\le C s^3 g_Z(s)^2 .
$$
积分在近壁正由 $\gamma>2\beta-1$ 成立。先取离壁的光滑窗，用非负外部柱函数作测试传递到条件于连续外记录的矩母函数上盖，再按加权平方范数逼近。按 [内区稿 (2)][interior] 的中心化论证或由双侧尾界，得到
$$
       \log E_{P_A^\sigma}
             e^{Z(v)-E_{P_A^\sigma}Z(v)}\le C T_A(v).
$$
此处允许常源遍及全盒。给定外部后加常源的传递也可先在零场下取上述条件上盖，再用 $T_A(\mathbf1_A)<\infty$、Jensen 和 Cauchy 作固定改权。对 $s\le1$ 代价一致。若 $T_A(v)$ 无穷，(2) 对相应盒为空。

现在取 $v=m-\sigma$。按相对熵的差与 Jensen，
$$
       D_\sigma(A)-D_m(A)
         =E_P\big[Z(v)-\log E_{P_A^\sigma} e^{Z(v)}\big]
         \le E_P[Z(v)-E_{P_A^\sigma} Z(v)]
         \le C\sqrt{D_\sigma(A) T_A(v)} .
$$
最后用熵变分及上面的中心化估计。吸收即得 (2)。符号在一批盒中固定时，按中心作平均，$T_A$ 中的权只多一个常数，因为 $\gamma<1$。例如 $\sigma$ 固定，所有盒包含在 $U$ 中时，
$$
  \int_{\mathcal A_s(z)\subset U} T_{\mathcal A_s(z)}(m-\sigma)
                     \frac{dz}{s^3}\le C s^3 g_Z(s)^2\int_U|m-\sigma|^2 .
                                                                    \tag{3}
$$

## 第二层固定窗口

在 $Y$ 的原生坐标取实 Schwartz 核 $h$，$\int h=0$。用 $Y^{(n)}$ 表 $P_nY_D$ 还原至 $B_Y$ 原生坐标并补零。令
$$
         W(y)=(h*Y^{(n)})(y),\qquad
         C_h(y)=\iint h(v)h(w)C_Y(y+v-w)\,dv\,dw .
$$
对任意紧集中的位移 $a_1,a_2$ 有
$$
 \boxed{\quad
  \frac1{|B|}\int_{B_Y}
      \left| E_{\mathbb Q} W(y+a_1)W(y+a_2)-C_h(a_1-a_2)\right|dy
                  \longrightarrow0 .
       \quad}                                                     \tag{4}
$$
这里及下文先取 $n$、大盒、最后 $T$。$C_h$ 连续。另有 $W(y+a)^2$ 在中心和 $\mathbb Q$ 的联合平均下渐近一致可积。可把积分盒加减一个固定的外层，或先在固定 $T$ 按任意固定厚度忽略边界。

证明先取紧支光滑窗。固定大 $s$，在每个单位网格的中心块内选共用符号，使各边长 $s$ 的盒在某一边长 $s+4$ 的扩大立方 $U$ 内，并使 $\int_U |m-\sigma|^2$ 最小。由[预算 (2)](budget.md)中常数外势垒和定距差平方，这些误差之和至多 $C_s S_Y$。确实先减 $U$ 内的平均，再以离该平均最近的符号替换，使用方差的两点式即可。保留内区网格，边缘另估。由 (1)–(3)、[预算 (5)](budget.md)，$D_\sigma$ 对中心的体积平均期望是 $O_s(\epsilon_T)$。在给定 $X$ 后，对有界局部读数可由 Pinsker 换成 $P_A^\sigma$，误差趋零。

这些条件律对盒心固定大小的有界 Lipschitz 柱函数与同号全空间常源的误差随 $s\to\infty$ 一致消失。具体在原格上任意边界被两个全同号边界夹住，单站差在离壁 $s/4$ 的区域按[任意实场边界影响][pressure]至多 $C g_Y(s)$。单调耦合给有号线性窗的期望绝对差至多此量乘窗的一次范数。与任意更大自由宿主在其内加同一常源比较后，先取格极限再扩大常源域即可。给定连续外部时同样先与非负外部读数配对，常源可通过盒内改权加入。这里只需比较经截断的两个线性窗乘积。整场常源下的二次矩由 [恒场极限 (1)][periodic] 给出，两种符号的结果相同，均值一项因 $\int h=0$ 消失。

为撤截断，给定 $X$ 后，$W(y)$ 的中心化量在实源 $w_Y$ 下有共同次高斯尾，由任意实场截断二点上盖配以 $|h|$ 得到。其条件均值是相应分片平均的 $m$ 与 $h$ 的卷积。把 $m$ 换成最近的逐点符号，余项在中心平均意义下的均方是 $O_h(\epsilon_T)$，由 [预算 (2)、(5)](budget.md)、Young 及投影收缩；符号项绝对值不超过 $\|h\|_1$。这证明所需的渐近一致可积性。分片误差在固定 $T$ 下随 $n$ 先消失，利用光滑窗的分片逼近、上述均值平方控制和二点行和。Schwartz 尾可用相同两项配合绝对核能量撤去，截窗时另以固定光滑核补回零积分。固定紧位移的一致性由对平移窗之差用同样的均方估计和有限网给出，证得 (4)。

## 第一层的细盒

令 $r=\ell/T$，$\ell\ge2$ 固定，$A=\mathcal A_r(z)\subset B_X^+$。取一枚支在 $A$ 的内缩固定比例部分的实窗 $v$，给定 $Y$ 后可变，先设 $\|v\|_\infty\le K$ 固定。对任意常值 $\sigma=\pm1$，
$$
   E_P\operatorname{Var}_{P_A^\sigma} X(v)
         \le \iint v(x)v(y)K_X(x-y)\,dx\,dy
                    +O(K^2 r^6g_X(r)^2)e(z).
                                                                    \tag{5}
$$
可以使 $0\le e(z)\le C$，在所有允许中心上的体积平均期望趋零。常数可依赖内缩比例。此处 $P$ 是给定 $Y$ 后的第一层真实改权，方差本身只看盒面。

先把 $\sigma$ 换为零。由 (2) 证明中的条件次高斯估计，$X(v)/(K r^3g_X(r))$ 与 $X(\mathbf1_A)/(r^3g_X(r))$ 在零场给定外部时有共同指数矩。故常源使归一方差改变至多 $C r^3g_X(r)$。取大固定 $L$，在同心边长 $Lr$ 的外盒中把 $P$ 的条件律改回零场条件律，外盒外保持不动。归一方差是有界的内部读数，误差按 Pinsker 为 $C\min(1,\sqrt{D_0(\mathcal A_{Lr}(z))})$，由 (1) 和 [预算 (5) 后](budget.md) 的有界熵密度，其中心平均期望至多 $C(Lr)^{3/2}$。接近大盒边缘的部分先按有界量处理，在大盒极限消失。零场给定外盒外与不作条件之间的相对密度误差至多 $C L^{-\alpha}$，由[相对混合 (4)][mix]先在格上、再对内外读数和单调类传递。内盒面可由略厚的开壳读取。最后零场内盒条件方差的期望由全方差公式至多是未条件化方差，得 (5)。先固定 $L$ 再送 $L\to\infty$，或取所有这些上盖的可数下确界。

最后记录后文所用的条件对数矩母函数。对 $v$ 如上，
$$
 \begin{aligned}
  \log E_{P_A^\sigma} e^{X(v)-E_{P_A^\sigma}X(v)}
       &=\tfrac12\operatorname{Var}_{P_A^\sigma}X(v)
                                     +O_K((r^3g_X(r))^3),\\
  \log E_{P_A^\sigma} e^{X(v)-E_{P_A^\sigma}X(v)}
       &\le C r^3g_X(r)^2\|v\|_2^2 .
 \end{aligned}                                                      \tag{6}
$$
首式对有界窗用同一指数矩作 Taylor，次式对内缩部分任意平方可积窗使用加权条件估计。对于依赖 $Y$ 的窗，可先固定给定层，或以可数稠密窗过渡。后文若 $v$ 是有界确定权乘 $W(D\cdot)$ 而未截断，先在 $W$ 的数值上截断，再用第二式与 (4) 的一致可积性。具体误差见[频带稿](split.md)。

[pressure]: ../../20261211-tangent-uniqueness/field/pressure.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[sharp]: ../../20261211-tangent-uniqueness/fk/sharp.md
[grid]: ../band/grid.md
[shell]: ../band/shell.md
[interior]: ../band/interior.md
[periodic]: ../band/periodic.md
[dss]: https://arxiv.org/pdf/2107.09243#page=2
