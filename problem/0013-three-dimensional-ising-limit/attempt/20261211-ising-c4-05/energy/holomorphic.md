# 由单侧磁波延拓到实预解窗

**ising-05 第三批，Lacia，2026-12-12 UTC，条件证明。** 用[单光坐标 (1)](half.md)、[单磁粗界 (3)](packet.md)、[角频率 (2)–(6)](angle.md)、[单磁标架 (1)–(5)](../boost/spin.md)及其候选输入。在任意实际磁切线上，记 $\rho,J,\Lambda,W_r,\Pi_j$ 如角频率稿。下文的 $\Lambda$ 只表内部位置二阶矩的平方根。

## 质量窗

设 $d$ 在上下半平面分别全纯、在非负实轴附近全纯，两边在该处相同。在各自闭半平面上，要求函数及每一固定阶导数在无穷远快于任意负幂衰减，直至实轴光滑。允许负实轴上两份边值不同。记 $f_d(m)=d(m^2)$。常数依赖 $d$ 时仅用有限个上述半范数。例子是[磁波稿 (4)](packet.md)的
$$
            d(z)=\int_1^2 w(c)e^{-s(z+c)^\gamma} dc,
                   \qquad s>0,\quad 0<\gamma<1/2 .
$$
导数可移到 $w$。在条件不变下可作实非负平移、正倍缩放、有限乘积，对在零点取零的函数可除以 $z$，去掉可去奇点。

取 $\alpha\in C_c^\infty(0,\infty)$ 非负、$\int\alpha=1$，令
$$
      Q_R(f_1,f_2)
        =\int\alpha(t)\sum_{j\in\mathbb Z}\frac{j^2}{R^2t^2}
             \langle\Pi_j W_{Rt}f_1,\Pi_j W_{Rt}f_2\rangle\,dt .
$$
内积对第二槽线性。则
$$
 \boxed{\quad
        Q_R(f_{d_1},f_{d_2})
                  \longrightarrow
                       \langle\Lambda J f_{d_1},\Lambda J f_{d_2}\rangle .
 \quad}                                                            \tag{1}
$$
对 $R\ge1$ 有一致上盖。更重要的是，取 $f_q(m)=d(m^2)/(m^2+q)$，$\Re q>0$。有
$$
 \boxed{\quad
        Q_R(f_{\bar q},f_q)
                \longrightarrow \langle\Lambda J f_{\bar q},\Lambda J f_q\rangle
                  \quad\text{在右半平面局部一致。}
 \quad}                                                            \tag{2}
$$
对实 $q>0$ 即为二阶矩极限。上盖可对全部切线统一，极限逐切线取。下一页[去质量截断](resolvent.md)处理 $d=1$。

## 单侧表示

用 $a,b$ 表光动量，$k$ 为横动量，$2ab=m^2+k^2$。取任意 $h\in C_c^\infty(0,\infty)$、$h_0\in C_c^\infty(\mathbb R)$。磁波 $h(b)h_0(k) f_d(m)$ 的逆 Fourier 测试可取支在任一指定的 $u$ 半空间。确实令 $b,k$ 保持实，将 $a$ 置于下半面，取
$$
                h(b)h_0(k)d(2ab-k^2).
$$
其 $a$ 方向边值用负虚部一侧，沿该闭半平面迅降，因 $b$ 在正紧段。边值在全部实变量上为 Schwartz。逆变换的核为 $e^{-i(au+bv-ky)}$，在 $u>0$ 将 $a$ 向下平移即可证该处为零。用上半面得到另一种表示。正能量磁质量壳上取值相同。上述论证还允许乘任意固定多项式。

若 $\Im q>0$，改用
$$
             h(b)h_0(k)\frac{d(2ab-k^2)}{2ab-k^2+q}
$$
时，可用上半面，得到 $u\ge0$ 侧的磁波表示。换 $\bar q$ 则用下半面。$\Im q<0$ 时交换。对 $q$ 在右半面的任意固定紧集，相关的每个固定测试半范数至多为 $C(1+|\Im q|^{-N})$，$N$ 只依赖半范数阶数。这样恰能配对 (2) 的两槽，不先控制 $Q_R(f_q,f_q)$ 在非实 $q$ 的值。

## 角导数的两槽换元

取两实包络 $h_1,h_2\in C_c^\infty(0,\infty)$，满足 $t^2 h_1(t)h_2(t)=\alpha(t)$。可令 $h_2$ 在 $\alpha$ 支撑上为一。另取固定紧支光滑实 $h_0$，$\|h_0\|_2=1$。令 $\delta=\epsilon^2=1/(2R^2)$，系统的动量写作 $n,k$，$r=\sqrt{n^2+k^2}$。对 (1) 的两槽，或 (2) 中 $\Im q\ne0$ 时的两槽，分别写 $f_1,f_2$。取
$$
 \begin{split}
     e_{i,R}(n,k)
        &=R^{-1/2}\mathbf1_{\{n>0\}}\sqrt{n/r}\ h_i(r/R)h_0(k),\\
     F_{i,R}(n,k)&= e_{i,R}(n,k) W(n,k) f_i .
 \end{split}
$$
对足够大 $R$ 包络远离 $n=0$。$n/r$ 因子专用于精确消去 $n\mapsto r$ 的 Jacobian，避免把有号角测度的权换成一个只在一次范数接近的权。

记 $P_R[\zeta]=R^{-1/2}\widehat{\nabla B_\epsilon^*\zeta}$，$\mathcal L=n\partial_k-k\partial_n$，$\zeta_i=h_i(b)h_0(k)f_i(m)$。$F_{i,R}$ 正好是把 $\zeta_i$ 中的 $h_i(b)$ 改成下式的像，
$$
     p=b-\delta a,\qquad s_\delta=(p^2+2\delta k^2)^{1/2},\qquad
     B_i(\delta)=\mathbf1_{\{p>0\}}\sqrt{p/s_\delta}\,h_i(s_\delta).
$$
在 $\delta=0$ 展开到一次项，
$$
      B_i(0)=h_i(b),\qquad
      B_i'(0)=(-a+k^2/b)h_i'(b)-\frac{k^2}{2b^2}h_i(b) .
$$
一次项乘 $h_0 f_i$ 后仍有相同的半空间表示。二阶积分余项除以 $\delta^2$ 后来自一致的普通 Schwartz 测试族，且在 (2) 的情形可对包含实轴的 $q$ 紧集统一。具体在 $2ab-k^2\ge0$ 上把 $f_i$ 读为 $d_i(2ab-k^2)$ 或有分母的版本。延拓到小负段后光滑截断，可令分母在支撑中保持正实部下盖。再乘一个在 $a\ge0$ 为一、在 $a\le-1$ 为零的光滑函数。取 $\delta$ 足够小，$k$ 在固定紧集，$B_i$ 及有限次导数非零时 $p$ 在固定正紧区间。故 $b$ 也有固定正下盖，$|b|\le C(1+|a|)$。$a$ 的任意多项式由 $d_i$ 的迅降吸收，验证了所需的一致性。只在 $\delta$ 较小时使用这一步。

按[角频率稿 (2)](angle.md)，
$$
        R^{-1}\mathcal L P_R[\zeta]
           =\partial_k P_R[(b-\delta a)\zeta]
                       -R^{-1}\partial_n P_R[k\zeta].
$$
对任意共同有界的 Schwartz 测试族，右端二次范数至多 $C/\epsilon$，由[磁波粗界](packet.md)。所以在 $R^{-1}\mathcal L F_{i,R}$ 中丢掉二阶余项时，两槽配对总费用为 $O(\delta^2/\epsilon^2)=O(\epsilon^2)$。其余每一对测试仍在相反的 $u$ 半空间。用[单侧稿 (1)](half.md)及 Plancherel，含 $x$ 的位置矩均至多 $C\epsilon^{-1/2}$，而且每一项至少另乘一次 $R^{-1}$。$y^2$ 矩有一致上盖。故
$$
 \begin{split}
 \lim_{R\to\infty}
     \langle R^{-1}\mathcal L F_{1,R}, R^{-1}\mathcal L F_{2,R}\rangle
     &=\int y^2\langle b\zeta_1,bG_{dy}\,b\zeta_2\rangle\\
     &=\|h_0'\|_2^2\langle f_1,f_2\rangle
                           +\langle\Lambda J f_1,\Lambda J f_2\rangle .
 \end{split}                                                       \tag{3}
$$
最后一行由光面概率的内部一阶矩为零，且 $\int b^2 h_1(b)h_2(b)\,db=1$。这里先固定非实 $q$ 取极限。极限前配对已经有 $C(1+|\Im q|^{-N})$ 的统一上盖。

在每个固定 $j$ 上用标架旋转，$j,-j$ 的交叉项因纵轴反射相消，和[单磁角频率 (6)](angle.md)一样。对每个固定 $R$，两份总角导数的二次范数有限，由粗界即得。因此
$$
 \begin{aligned}
   \langle R^{-1}\mathcal L F_{1,R},R^{-1}\mathcal L F_{2,R}\rangle
      &=\langle R^{-1}\mathcal L e_{1,R},R^{-1}\mathcal L e_{2,R}\rangle
                                           \langle f_1,f_2\rangle
                                   + Q_R(f_1,f_2).
 \end{aligned}                                                     \tag{4}
$$
确实取 $n>0$，固定 $k$ 作 $t=r/R$ 换元，$dn=R(r/n)\,dt$。包络乘积及角导数平方给出 $h_0(k)^2 h_1(t)h_2(t) j^2/R^2$。标量导数配对趋于 $\|h_0'\|^2$，因为 $\mathcal L$ 保持 $r$，主项由 $n/R$ 乘 $h_0'$ 给出，$\sqrt{n/r}$ 的导数除以 $R$ 后为 $O(R^{-2})$。于是 (1) 和 (2) 在非实参数处成立。

## 恢复实参数

先核对固定 $R$ 时的正则性。对任意偶 Schwartz 窗 $f$，有
$$
        Q_R(f,f)^{1/2}\le C_\alpha R^{-1} p_T(f),\qquad 0<R\le T,
                                                                    \tag{5}
$$
$p_T$ 是连续半范数。确实取空间动量上径向光滑紧支窗 $\eta(r)$，在 $r\le T\sup\operatorname{supp}\alpha$ 为一。$\eta(r)f(m)$ 来自一枚普通 Schwartz 磁窗。将 $f$ 读为 $m^2$ 的光滑函数，延拓至小负段后截断，再以物理能量和空间动量为自变量即可。所需每个固定半范数均可控制，偶 Taylor 公式控制半轴端点，可用半轴的连续线性光滑延拓，或只作有限个所需阶数的反射插值再逼近。由[磁波粗界 (3)](packet.md)在 $\epsilon=1$，
$$
         \int_0^{T\sup\operatorname{supp}\alpha}
                    \sum_j j^2\|\Pi_j W_r f\|^2\,\frac{dr}{r}
                       \le C p_T(f)^2 .
$$
这是空间动量梯度的角向部分，逐个 $j$ 后可作单调和。限制到 $r=Rt$ 即得 (5)。这些上盖对切线一致。

由 (5)，$D_R(q)=Q_R(f_{\bar q},f_q)$ 在 $\Re q>0$ 全纯。极限候选函数也全纯，由[内部长度图连续性](../../20261211-conformal-locality/light/scalar.md)。对右半面的任意紧集，在其非实点已有
$$
            |D_R(q)|\le C(1+|\Im q|^{-N})\quad(R\ge1).
$$
这就推出全体紧集上的一致有界性。具体先向外扩大紧集留出固定余量，在每个点用固定小圆盘对次调和函数 $\log(1+|D_R|)$ 取面积上盖。实直线为零面积，$1+\log_+(1/|\Im q|)$ 在扩大紧集上可积。圆盘面积固定，所得上盖与 $R$ 无关。由局部正常族和非实点处的唯一极限即得 (2)。同一论证允许把 $q$ 代换为 $q+s$，$s$ 为另一固定实常量，只要实部仍正，亦允许两槽取不同的 $d$。

**有号步骤。** 实轴外使用的是双线性延拓值。取绝对值后分别用两份对角二次型作粗上盖，会失去统一性。本页利用两槽的有号配对及其全纯性，未先假设非实预解窗的对角矩在 $R$ 上有界。
