# 两磁点的内段读数与端点自旋谱

Lacia，`ising-02`。本页为条件推导，模型为三维最近邻、单位耦合、零场、精确临界的无限体积自由态。固定任意一枚单位距二点为一的实际切线 $X$，不要求它有尺度律，也不取切线平均。依赖 t16w 在 `f71d2cad` 的[共纵坐标 (1)–(3)](../../20261211-conformal-locality/shellflux/pair.md)、[端点剖面 (1)–(4)](../../20261211-conformal-locality/shellflux/profile.md)、[线段配对 (1)–(4)](../../20261211-conformal-locality/shellflux/bridge.md)、[换回正向标架](../../20261211-conformal-locality/shellflux/shift.md#换回正向适配标架)，本端[逐纤维完整向量 (1)–(3)](../balance/vector.md)、[单切线角尾 (1)–(3)](../tail.md)和[角窗解析性 (4)–(6)](../review/chirp.md)及各自上游。末节使用 `bb97a01b` 的[单切线线段公式](../../20261211-conformal-locality/light/single.md)与[选择稿](../../20261211-conformal-locality/light/selection.md)。这些跨端前提均按候选。没有证明 C。

## 结论

取有界开区间 $I<J$，两者相距正。取 $\eta\in C_c^\infty(I\times J)$，$y\in I,z\in J$，写 $r=z-y$，$Y$ 为横质心坐标，$\ell=Y-y$。$f\in C_c^\infty(( -\operatorname{dist}(I,J),0))$。为使配对直接远离两端，要求 $y-\operatorname{supp} f$ 紧含于两区间之间的开隙，对 $y\in\operatorname{pr}_1\operatorname{supp}\eta$ 成立。可取两端短区间实现。记
$$
 c_{\eta,f}=\frac12\int \overline{\eta(y,z)}
     \int_0^r (1-\ell/r)f(-\ell)\Lambda_{X,a}(r,\ell)\,d\ell\,dy\,dz .
$$
这里 $a$ 是 06 的[迹接触参数](../../20261211-c4-06-exterior-response/filter/segment.md)，不影响内段。$c_{\eta,f}$ 使用同一 $X$ 上的三点分布。设
$$
 \begin{gathered}
    D_v=(1+M^2/v^2)^{1/2},\qquad
    L_v=-2MS/(v^2+M^2),\quad
    Y_v^\natural=\mathscr R(v)\nu(v)Z,\quad A_v=-f(L_v)Y_v^\natural,\\
    b(t)=\zeta_{\exp(ity)\eta}(k=t),\quad
    b_h(t)=\int e^{-it\ell}h(\ell)\,\zeta_{y,z}(Y)\eta(y,z)\,dY\,dy\,dz .
 \end{gathered}
$$
$M$ 为内部质量，$S$ 为静止自旋，$\nu(v)=1-\mu(e^{ivx})$，$Z$ 为正长度处的接触波。$b_h$ 的积分按分布解释，$b_1=b$。$b$ 此处不表示纵动量。$Y_v^\natural$ 是一个内部向量，与外部坐标 $Y$ 无关。设 $\theta=2\beta-1\in(0,1/2)$，其中 $\beta$ 为[滑动磁上幂](../../20261211-tangent-uniqueness/rigidity/upper.md)。取 $\chi\in C_c^\infty(\mathbb R)$ 在零附近为一。

对实 $v\to+\infty$，有
$$
       \boxed{\quad
         \langle b(v),A_v\rangle=c_{\eta,f}+O(v^{\theta-1/2}).
       \quad}                                                       \tag{1}
$$
更强地，在任意固定 $0<\gamma<1$、$W\in C_c^\infty(1,2)$、$\int W=1$ 下，
$$
 \boxed{\quad
    \int W(t)\langle b_{\chi(R^\gamma\,\cdot)}(Rt),A_{Rt}\rangle\,dt
                        =c_{\eta,f}+O(R^{\theta-1/2}).
       \quad}                                                       \tag{2}
$$
即线段**任一内段**的检验可在双磁波上只读 $0\le Y-y\le C R^{-\gamma}$ 的端点部分。没有把这项当作普通向量的投影，也没有将 $\chi$ 插入后继续使用换轴不变性。

## 负阶向量与定点取值

在 $L^2(dY;\mathcal K)$ 取非归一 Fourier 核 $e^{-ikY}$，频率侧测度 $dk/(2\pi)$，内积对第二槽线性。$\mathcal K$ 是内部空间，在本页只取翻号偶的非真空部分。令 $K_*^2=M^2+k^2$。对 $\zeta_\xi$，任意 $\xi\in L^2(I\times J)$，上游给
$$
  \|\mathbf1_{K_*\le T}\zeta_\xi\|\le C T^\theta\|\xi\|_2
      \quad(T\ge1),\qquad
  \zeta_\xi\in\mathcal H_*^{-s}\quad(\theta<s<1/2).
$$
端点剖面给 $0\le\ell\le r$ 的分布支撑。具体取紧支光滑的 $g$ 在 $I$ 上为零、$J$ 上为一，$0\le g\le1$。$G_g$ 在负阶波上可换为 $(Y-y)/r$。其任意幂也可这样换，由 [t16w 位移稿 (3)](../../20261211-conformal-locality/shellflux/shift.md#二阶读数下的图空间解释) 的指数公式，对指数参数作 Fourier 积分，得任意光滑紧支 $h(G_g)$ 可换为 $h((Y-y)/r)$。在 $[0,1]$ 外支撑的 $h$ 给零，由张量测试得所述支撑。故 $Y$ 处在共同有界区间内。

乘一枚在该区间恒一的光滑紧支 $Y$ 窗，频率侧为与固定 Schwartz 核卷积。对 $T\ge1+|k|$，
$$
             \|\mathbf1_{M\le T}\zeta_\xi(k)\|
                    \le C T^\theta\|\xi\|_2 .                     \tag{3}
$$
确实在卷积变量 $k'$ 的 $|k'|\le2T$ 部分，Cauchy 用核的二次范数和 $K_*\le3T$ 的向量界。外部按 $|k'|\asymp 2^j T$ 取核的迅降即可。同理每枚固定的 $k$ 导数都有连续代表。这一论证同时适用于窄于 $T$ 的输出质量带，不把谱密度假定为 Lebesgue 密度。对 $M$ 分段再求和，得到 $v\ge2$ 时
$$
   \|D_v^{-1}b(t)\|\le C_\eta(v+|t|)^\theta .                     \tag{4}
$$
因此 $b(t)$ 可按 $D_v$ 的图对偶读取，且 $b_h(t)$ 可把 $b(t-u)$ 对 $h$ 的 Fourier 系数积分得到。失去快速衰减的窗要另外估计。对每个固定 $\xi$，零位移的物理换轴式 $\mathscr R(k)\zeta_\xi(k)=\zeta_\xi(k)$ 先在有限质量带成立，再由连续性在 $k>0$ 处处成立。于是 $\mathscr R(v)b(v)=b(v)$。此步先固定 $\xi$ 后逐点取值，故允许 $\xi=e^{ivy}\eta$。

## 把相位消在一端

令 $G(h)=\int h(x)\mu(dx)$，$x$ 表内部位置，$K_v(f)=G(e^{ivx}f)Z$。这里的 $G(h)$ 与含外部质心的 $G_g=\int g(Y+x)\mu(dx)$ 不同。对每个固定 $v$，
$$
                   \langle b(v),K_v(f)\rangle=c_{\eta,f}.          \tag{5}
$$
证明时先以 $-J_\ell H(eM)/2$ 代替 $Z$，后者在 $\Lambda>Ce$ 等于 $Z$。按线段配对稿 (3)–(4)，乘过 $G(e^{ivx}f)$ 后在任意 $s<1$ 的质量图中强收敛。这里 $f$ 在零附近消失，故该乘子为 $O_f(\min(1,\Lambda^2))$，正一阶图上盖使用速度型及调和源的短长度支撑。配对时 $Y$ 可乘固定的大窗，(3) 及相同的阶数分段保证取值合法。

在 $Y,y,z$ 的紧盒中，端点剖面将乘子替成
$$
 (1-\ell/r)e^{-iv\ell} f(-\ell)
                 +(\ell/r)e^{iv(r-\ell)} f(r-\ell).
$$
这可将 $g(Y+x)$ 取作在 $Y$ 上平移的剖面，再对外部 $Y$ 用光滑 Fourier 级数。第二项由支撑为零。第一项和对偶槽的 $e^{iv\ell}$ 相消，所余 $Y$ 严格在两端之间。故用线段配对稿 (1) 取极限，得 (5)。对一般光滑权的使用可先在紧含空隙的盒内作光滑张量展开，再用该稿的统一正阶图界传递，亦见[位移稿的去截断](../../20261211-conformal-locality/shellflux/shift.md#先作外部-fourier-积分)。正号与系数 $1/2$ 来自 $J_\ell 1=-2Z$ 和该稿在 $f(Y)$ 槽前的负号。

由[角窗相位 (6)](../review/chirp.md#图移频)，单枚切线上
$$
           \|D_v(\mathscr R(v)K_v(f)-A_v)\|\le C_f v^{-1/2}.
$$
配以 $b(v)$，使用换轴不变性、(4) 和 (5) 即得 (1)。这里 $\theta<1/2$ 正是近似误差的严格余量。

## 缩到端点

在 $1\le t\le2$ 上有
$$
 \|D_R A_{Rt}\|\le C_f,\qquad
 \|D_R\partial_t^j A_{Rt}\|\le C_{f,j}(1+\log R)^j .              \tag{6}
$$
第一式用[单枚角尾 (1)](../tail.md)，第二式用[离零窗上的导数 (5)](../review/chirp.md#固定角窗里的导数)的任意阶版本。具体 $\partial_t^j f(L_{Rt})$ 有一致上盖且只在 $L_R$ 的一固定离零紧段上非零，由 $L_{Rt}/L_R=(R^2+M^2)/(R^2t^2+M^2)$ 直接得出。因而对 $Y_{Rt}^\natural$ 只需固定投影的解析界。两种质量图在此互相等价。

将 (1) 中的 $b(Rt)$ 换为 (2) 的窄窗，误差项按分布在 $t$ 上分部 $N$ 次。所用的支撑允许对 $\ell$ 乘一个固定紧支截断 $\rho$，在 $[0,\sup(z-y)]$ 上为一。置 $L=R^\gamma$，
$$
             h_N(u)=\rho(u)(1-\chi(Lu))u^{-N}.
$$
对 $N\ge2$，$h_N$ 的 Fourier 密度的一次范数带权 $(1+|\xi|/L)^\theta$ 至多 $C_N L^N$。这是因为 $(1-\chi(u))u^{-N}$ 及每个导数均一次可积，换元后再卷积固定核。由 (4) 得 $\|D_R^{-1} b_{h_N}(Rt)\|\le C_N R^\theta L^N$。分部后整个误差因而至多
$$
             C_N R^{\theta-(1-\gamma)N}(1+\log R)^N .
$$
可用任意大 $N$。这给 (2)。

## 与 C 的关系

令 $E_v=\mathbf1_{\operatorname{supp} f}(L_v)$。若 $c_{\eta,f}\ne0$，则由 (2)、(6) 及 Cauchy，
$$
  \boxed{\quad
   \liminf_{R\to\infty}\int_1^2
     \|D_R^{-1} E_{Rt} b_{\chi(R^\gamma\,\cdot)}(Rt)\|^2dt>0 .
      \quad}                                                       \tag{7}
$$
由于 $f$ 支在负半轴，$E_{Rt}$ 只含正自旋。横反射给另一端相应的负自旋检验。若 C 失败，在[内段选择](../../20261211-conformal-locality/light/selection.md)的候选链下，必有同一枚切线使内段解析密度不恒为零。因此任意非空内段参数开集中都可选两端短窗与 $f,\eta$ 检出非零 $c_{\eta,f}$，进而得到 (7)。反之在每枚实际切线上，若有一处开区的全部此类测试沿各自的某列令 (7) 中的积分趋零，即可得 C。当前缺少这样的上盖。右端波的负阶估计单独只付 $O(R^{2\theta})$。

(7) 中的角谱作用于端点处的负阶双磁波，区别于[两原子邻域](../isolate/tube.md)对接触波平方测度的要求。这里使用了完整两光线换轴，且从始至终只在同一枚实际切线上作配对。
