# 真空偶扇区的完整两光线等式

本端 ising-c4-07，Lacia。以下为概率平均下的候选推导，依赖[任意自旋色散](angle.md)、[角向余项](residue.md)、[有理接触项](contact.md)及[偶扇区无零质量](../massless/README.md)等输入。采用 [02 的 $Z,Z_r,\nu(q),v_r$](../../20261211-ising-c4-02-entropy/contact.md)，记
$$
                  S(q,r)=r^2\nu(q) Z_r,\qquad v=q+r,\quad z=iM .
$$
令 $\mathscr R(v)$ 为把反向标架搬到正向标架的内部酉算子，先按静止平面横反射 $J$ 搬运，再在自旋 $j$ 上乘 $R(v)^j$，$R(x)=(x-z)/(x+z)$。特别 $\mathscr R(v)^2=1$，$v\to+\infty$ 时强趋 $J$。

## 结论

除上述基本输入外，只需[软极限](../metric/soft.md)给出的高自旋消去，见下节。则 $P=I-\mu(\{0\})$ 满足
$$
 \boxed{\begin{gathered}
       P J_t=J_t,\quad P J_w=J_w,\qquad u=0,\qquad a_j=0,\\
       \frac{S(q,r)-\mathscr R(v)S(r,q)}{q^2 r^2}=\mathcal E(q,r),
                         \qquad qr\ne0 .
 \end{gathered}}                                                     \tag{1}
$$
右端属于真实 $t,w$ 两个标签的像之和，按 $[\,\cdot\,]_\pm=J_t^*\pm iJ_w^*$ 读为
$$
      [\mathcal E(q,r)]_+
       =\frac{D}{(v+z)^2}\left(\frac{q}{q-z}-\frac{r}{r+z}\right)
       =\frac{D v z}{(v+z)^2(q-z)(r+z)},                             \tag{2}
$$
负行将 $z$ 换成 $-z$。特别地，此处是对整个内部 Hilbert 空间的向量等式，未对输出取应力子空间的压缩。其右边只含已知的无迹应力分量。这里的 $P$ 不是预设的投影。尚未断言所有向量上的零位置原子都消失。

## 高自旋

说明使用[软界 (1)](../metric/soft.md)的范围。在[任意自旋稿](angle.md)的第一侧因果分裂中，取固定有限阶的协变分裂，阶数对所有输出行共同有界。这一步只要求在实位置变量上作分裂，后面的色散延拓次数不必一致。具体在类时紧片对全输出波的共同 Hilbert 空间用足够高阶的 Taylor 扣除。也可先用下述方法取得统一的相对坐标阶数。

* 对每一行投影并将总动量局部化，在单位静止动量处取值的 Sobolev 估计只需固定阶总动量导数。转动权 $j$ 可使常数增长，但每次求导移到相对变量只用一次线性向量场，对全部行付同样多的导数及权。故 [angle 的静止点](angle.md#逐侧式)上温和阶一致。
* 逐行分因果支后取静止转动协变的平均，再用相同标架搬运。由守恒，第一插槽以 $k$ 收缩后只剩点支撑分布，次数上界统一，在单位静止系的空间转角只能取有限多个权。确实每阶是相对动量的多项式，张量槽至多尚有三个自由指标，每个空间指标至多付一次转动权。故充分大的 $|j|$ 上此收缩恒为零。

在这样的行，[软界 (2)](../metric/soft.md)给第一侧的实际振幅在 $q\to0$ 时为 $O(q^2)$，按输出质量正紧带和 $r$ 离零的测试读。另一方面该振幅按[逐侧式](angle.md#逐侧式)为 $[S(q,r)]_+-P(q,r)$，由 (3) 型的界，故 $P(0,r)=0$。注意 (1) 中 $a_j$ 的求法保留了 $P$ 的多项式同余类。确实对应[角向余项 (1)](residue.md)的 $P$ 特解是
$$
            a_j\left(e_j(q^2-z^2)R(q)^j+r^2\right).
$$
若再有齐次解，$(v+z)^j P_{\rm hom}=(v-z)^j\widetilde P_{\rm hom}$ 是联合多项式，因两边各对一个变量是多项式。因子互素使 $P_{\rm hom}$ 是 $(v-z)^j$ 乘一份联合多项式。故零点 $P(0,r)$ 等于 $a_j(r^2-z^2)$ 模 $(r-z)^j$，$j\ge2$ 使 $a_j=0$。不涉及第一插槽的低自旋 Ward 常数。结论为只有有限多个 $j$ 仍可有余项，重数不必有限。

## 总动量固定，先磨光一条轴

取 Schwartz 函数 $\varphi(q)$，要求
$$
                 g(x)=\int \varphi(q)e^{iqx}dq
                          \quad\text{光滑紧支于 }\mathbb R\setminus\{0\}.
$$
特别全部普通多项式矩为零。设
$$
 \begin{aligned}
  X_v&=\int\varphi(q)S(q,v-q)dq,\qquad
  W_v=\int\varphi(q)S(v-q,q)dq,\\
  T_v&=X_v-\mathscr R(v) W_v .
 \end{aligned}
$$
$v\ge1$。所有原式均可按[角向余项 (3)](residue.md#消去逐侧高次项)作 Bochner 积分。以下依次证明
$$
 \begin{gathered}
 \sup_{v\ge1}\big(\|T_v\|+\|W_v\|+\|X_v\|\big)<\infty,\qquad
                              X_v\rightharpoonup0,\\
 \operatorname{av}_{[L,2L]} W_v
               \longrightarrow -P\int\varphi(q)q^2 v_q\,dq,\qquad
 \operatorname{av}_{[L,2L]} T_v
               \rightharpoonup J P\int\varphi(q)q^2 v_q\,dq .       \tag{3}
 \end{gathered}
$$
其中 $\operatorname{av}$ 是归一平均。

**余项。** 在任一非真实方向的固定 $j\ge2$ 上，$T_v$ 由[余项式 (1)](residue.md)得到
$$
 a_j\int \varphi(q)
   \left(e_j(q^2-z^2)R(q)^j
         - R(v)^j((v-q)^2-z^2)R(v-q)^{-j}\right)dq .                \tag{4}
$$
对实变量 $s$，$(s^2-z^2)R(s)^{\pm j}$ 减去其二次多项式部分，剩下有限和的 $M^{2+l}/(s\pm iM)^l$ 乘常数，$1\le l\le j-1$，每个 $j$ 固定。故每份在 $M\le1$ 由 $C_j M^2$ 上盖，在 $M>1$ 可在 $q=0$ 先扣至二次 Taylor 式，三次导数一致至多 $C_j/M$，积分后是全质量二次可积上盖。含 $v-q$ 的项在 $v\to\infty$ 时逐质量趋零，故也强趋零。重数的和按[系数 (2)](residue.md)无碍。负行可通过横反射换 $q,r$ 同时取负获得，估计相同。

真实方向在[有理式 (1)](contact.md)中给
$$
  \int\varphi(q)\frac{q^2(v-q)^2}{(v+z)^2}
                       \big(C(v-q)-C(-q)\big)dq .
$$
$v\ge1$ 时 $|(v-q)^2/(v+z)^2|\le(1+|q|)^2$，故 $C(-q)$ 项在 $L^2(dM)$ 中强趋 $-\int\varphi(q)q^2 C(-q)dq$。对 $C(v-q)$ 项，将 $(v-q)^2 C(v-q)$ 的多项式部分先消去，余下两项是 $M^3/(v-q\pm iM)$ 乘常数。$M\le1$ 时同样有 $CM^2$ 上盖；$M>1$ 扣 $q$ 二次 Taylor 式后以 $CM^3 M^{-4}$ 上盖三阶导数，均可用支配收敛。故该项强趋零。由[偶扇区无零质量](../massless/README.md)没有未计入的输出。得到 $\sup\|T_v\|<\infty$。

**第二输入。** 写 $G(f)=\int f(x)\mu(dx)$。代入 $Z_q=Z-v_q$，先对正长度截断，得到
$$
 W_v=G(e^{ivx} g''(-x))Z
                    -\int\varphi(q) q^2\nu(v-q)v_q\,dq .
$$
第一项在 $v\ge1$ 有一致上盖，因为 $g''$ 支在离零的紧集，$|G(e^{ivx}g''(-x))|\le C_g\min(1,\kappa)$ 且该项可作用在 $Z$。它在 $[L,2L]$ 的均值强趋零。第二项有 $\|v_q\|\le C |q|^{1/2}$，$\|\nu(v-q)\|\le2$，先固定 $q$，均值强趋 $P$，积分即得 (3) 的 $W_v$ 断言。由酉性，$X_v$ 也一致有界。

**第一输入。** 这里 $r$ 不能在比较前固定为 $v$，但磨光后可换。由 02 的 [长度表达 (3)](../../20261211-ising-c4-02-entropy/contact.md)，
$$
         \|\kappa\partial_r Z_r\|\le C r^{-5/2}\quad(r>0).
$$
在参考长度一侧对 $e^{-rs}(s^{-1}+r)$ 和 $r e^{-rs}$ 求导，乘 $s^2$ 后计算二次范数，再用谱投影上盖。结合 $\|\kappa Z_r\|\le C r^{-3/2}$ 和 $|\nu(q)|\le q^2\kappa/2$，在 $|q|\le v/2$ 有
$$
             \|S(q,v-q)-v^2\nu(q)Z_v\|\le C |q|^3 v^{-1/2}.
$$
在 $|q|>v/2$ 的费用由 Schwartz 尾支付。因此
$$
                         X_v=-v^2 G(g)Z_v+O(v^{-1/2}) .              \tag{5}
$$
对任何 $\delta>0$，$\mathbf1_{\Lambda>\delta}$ 作用在右端主项后强趋零，因为上述两个长度函数限制在 $s>\delta$ 后指数衰减。$\Lambda=0$ 部分本身为零。结合一致有界性得 $X_v\rightharpoonup0$。最后 $\mathscr R(v)$ 及其伴随强趋 $J$，用在测试侧即得 (3)。

## 清空余项

先读真实正行。由 (3) 和前面对真实项的极限计算，
$$
       \int\varphi(q)q^2\big([P v_q]_-+C(-q)\big)dq=0 .
$$
所有这样的 $\varphi$ 都可用，故括号乘 $q^2$ 在 $q$ 上是多项式（逆 Fourier 变换支于原点）。在任意输出正质量紧带，增长为 $O(|q|^{5/2})$，且于零为 $o(q^2)$，故恒为零。由 (1) 的 $C$ 形式及反射对称，取 $q$ 的偶、奇部得到
$$
  J_t^*P J_t \frac{q^2}{M^2+q^2}=(D+u)\frac{q^2}{M^2+q^2},
   \qquad
  J_w^*P J_w \frac{qM}{M^2+q^2}=(D-u)\frac{qM}{M^2+q^2}.
$$
混合项为零因为 $P$ 保横反射。两个算子都夹在零与 $DI$ 之间，所以 $u=0$。由正性，$\mu(\{0\})$ 消灭两组内部向量。两族输入在 $dM$ 上各自稠密，例如先分别乘 $1/(1+M^2)$ 或 $M/(1+M^2)$ 与任一正交向量组成有限测度，再由部分分式和 Stieltjes 变换唯一性。于是 $P v_q=v_q$，且有 (1) 第一行的算子等式。

现在 (3) 右端在非真实行全部为零。按 (4) 的极限，
$a_j (q^2-z^2)R(q)^j$ 是 $q$ 多项式。$j\ge2$ 时 $q=-z$ 处有不能消去的极点，故 $a_j=0$。结合[低自旋](residue.md#两轴的值与导数)，得到 (1)–(2) 全部结论。

## 核验范围

只在不变概率及相应增广网的输入下推导。核心是固定总横动量再磨光，保留换轴酉不依赖积分变量这一点。没有要求小长度估计、曲面真空配分、两个标架外的额外局部 Ward 归一或二重对易子的速度饱和。尚未由完整向量式消去 $q_\kappa$。若只有应力三点的压缩色散式，(3) 中的全范数有界性步骤不可沿用。
