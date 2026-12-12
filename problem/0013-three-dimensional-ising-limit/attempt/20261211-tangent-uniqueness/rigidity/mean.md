# 移去共同磁化坐标中的白噪声

沿用[相对压强方程](conjugate.md)的有界开盒 $D$，再假定二点已选定为 $K(x,y)=A|x-y|^{-p}$，$1<p<3/2$。在 $L^2(D)$ 上取范数 $\|f\|_V=K(f,f)^{1/2}$ 后完备化得 $V$。其对偶 $V^*$ 等距于 $K^{1/2} L^2(D)$，对偶范数为 $\|K^{-1/2}m\|_2$，配对写作 $\langle m,h\rangle$。本页允许任意指定的 $m\in V^*$，只用有号四阶矩。采用[次高斯上界](subgaussian.md)后，[解析对偶](dual.md)进一步给出无噪声的可逆 Hessian 和局部迹方程。

对切线 $X$ 及 $\epsilon\ge0$，设
$$
 \Gamma_\epsilon(m)
   =\sup_{h\in L^2(D)}
        \left(\langle m,h\rangle-P_X(h)-\tfrac{\epsilon}2\|h\|_2^2\right).
$$
则 $\Gamma_0(m)$ 有限，$\Gamma_\epsilon(m)\uparrow\Gamma_0(m)$ 于 $\epsilon\downarrow0$。最优磁源 $h_\epsilon$（$\epsilon>0$）在 $V$ 中强收敛到唯一的 $h_0$，并且
$$
   P_X(h_0)=\log E e^{X(h_0)}<\infty,\qquad
   \Gamma_0(m)=\langle m,h_0\rangle-P_X(h_0),\qquad
   D\Gamma_0(m)=h_0.                                                 \tag{1}
$$
这里 $D\Gamma_0$ 是 $V^*$ 上的 Fréchet 导数且局部 Lipschitz。对 $\epsilon=0$ 的最优源容许 $V$ 中的极限，不主张它属于 $L^2(D)$。

用密度 $F_\epsilon=e^{X(h_\epsilon)-P_X(h_\epsilon)}$ 倾斜，含 $\epsilon=0$，有
$$
 \begin{aligned}
 &F_\epsilon\to F_0 \quad\text{于 }L\log L,\\
 &E_{F_0} X(g)=\langle m,g\rangle\quad (g\in L^2(D)),\\
 &C_X(h_\epsilon)\longrightarrow C_X(h_0)
                  \quad\text{于 Hilbert–Schmidt 范数}.               \tag{2}
 \end{aligned}
$$
最末的核为真实截断二点。两枚实际切线在相同的 $m$ 上各自做此构造，记
$\delta h_\epsilon=h_{X,\epsilon}-h_{Y,\epsilon}$，则
$$
 \epsilon\|\delta h_\epsilon\|_2^2\to0,\qquad
 \lim_{\epsilon\downarrow0}\operatorname{Tr}
        b\big(C_X(h_{X,\epsilon})-C_Y(h_{Y,\epsilon})\big)=0           \tag{3}
$$
对每个有界乘子 $b$ 成立。无噪声时，二点之差的局部磨光对角也为零。无噪声的两个算子都可能有无界逆，本页没有将它们当作全空间有界可逆算子。

## 没有有界支撑的线性磁读数

由[有号矩估计](signed-moment.md)，$X:V\to L^4$ 有界，插值给
$$
                    E|X(g)|\ge c\|g\|_V .                             \tag{4}
$$
更进一步，每个非零 $g\in V$ 的读数在正负两端都无界。

先考虑非负非零的光滑紧支 $f$。取其严格正的平台，在平台内放入至少 $c_f a^{-3}$ 枚互不相交的同形小光滑窗，具体取 $\lambda b((\cdot-y)/a)$，$b\ge0$ 是支撑在单位球内的固定非零光滑函数，$\lambda>0$ 充分小，使所有小窗的和不超过 $f$。取 $t=a^{-(3-p/2)}$，则 $t X(\lambda b((\cdot-y)/a))$ 的方差独立于 $a,y$ 且非零。正场的 GKS 超可加性、单调性和单窗的二阶矩下界给
$$
               P_X(tf)\ge c a^{-3},\qquad P_X(tf)/t\to\infty .
$$
这里仅二点作精确幂缩放。由凸性，$E_{tf} X(f)\to\infty$。

若 $g$ 是有正值的实光滑紧支函数，取上述 $f$ 使 $g\ge f$ 于 $\operatorname{supp} f$ 且 $g$ 的负部离此支撑有正距。$E_{tf} X(g_-)$ 对 $t>0$ 一致有界。事实上在原格上，每个负部测点外有一枚固定物理半径的无场立方，任意外图样的中心均值不超过全正边界中心均值。按[接线臂上盖](../core/wired.md)和[全尺度泡界](../higher/bootstrap.md)，这至多是该物理半径对应的二点平方根的常数倍，归一后在固定紧集上一致有界。固定 $t$ 后传极限即可。于是 $E_{tf}X(g)\to\infty$，排除零场下的本质有界性。零场翻号给另一端。

最后，$V$ 中的 $g$ 延拓至全空间后是支撑在 $\overline D$ 的分布，因为其范数就是[有号矩稿](signed-moment.md)所用的齐次负阶 Sobolev 范数之常数倍。若 $|X(g)|\le M$，由平移不变性其每个平移都满足同一界。取紧支光滑概率核作卷积，在全空间协方差范数内用平移的凸组合逼近，$L^2$ 收敛使卷积读数也至多为 $M$。非零 $g$ 有一枚非零的这种磨光，由上一段即得矛盾。

## 统一强制性与极值

在 $V$ 上允许 $P_X$ 取 $+\infty$，用 $X(g)$ 的 $L^2$ 延拓定义。Fatou 给强下半连续性，凸性再给弱下半连续性。对任意固定 $m\in V^*$，在它的某个范数邻域内一致有
$$
       P_X(g)-\langle m',g\rangle\ge c_m\|g\|_V-C_m.                 \tag{5}
$$
否则可取 $\|g_j\|_V=t_j\to\infty$，使左边在 $m'=m$ 处除以 $t_j$ 后下极限非正。取子列 $v_j=g_j/t_j\rightharpoonup v$，且沿该列实现上述下极限。若 $v\ne0$，对任意固定 $a>0$ 由凸性
$$
 \liminf P_X(g_j)/t_j\ge P_X(a v)/a .
$$
令 $a\to\infty$，右侧由无界支撑趋于无穷。若 $v=0$，由翻号及 (4) 有 $P_X(g_j)\ge c t_j-\log2$，而 $\langle m,v_j\rangle\to0$，也矛盾。故在 $m$ 处有严格正的渐近线性下界，取充分小邻域便得 (5)。

在 $L^2(D)$ 内对任一 $h,u$ 有
$$
 C_X(h)(u,u)\ge
 \frac{E[X(u)^2/\cosh X(h)]}{E e^{X(h)}}
 \ge c^2 e^{-2P_X(h)}\|u\|_V^2 .                                    \tag{6}
$$
第一步将零场样本与其全翻号配成一组，取组内的倾斜条件方差，第二步用 Cauchy 和 (4)。因此在任意有界压强下水平集内，$P_X$ 对 $V$ 范数一致强凸。即使两个端点为有限压强的粗糙 $V$ 源，同样的强凸中点估计仍成立。在开线段内部有足够小的双向指数矩，可沿该线用 (6) 并积分，端点由凸性和下半连续性得到。

(5) 使 $\Gamma_0$ 有限。由固定测试比较，$\Gamma_\epsilon\uparrow\Gamma_0$。$h_\epsilon$ 是无噪声问题的最大化序列，且 $\epsilon\|h_\epsilon\|_2^2\to0$，因为
$$
       0\le \tfrac\epsilon2\|h_\epsilon\|_2^2\le
                                 \Gamma_0(m)-\Gamma_\epsilon(m).
$$
(5) 给出 $\|h_\epsilon\|_V$ 和 $P_X(h_\epsilon)$ 的一致上界，(6) 作用于任意两项的中点给出 $V$ 中的 Cauchy 性。记极限为 $h_0$。有 $P_X(h_0)\le\lim P_X(h_\epsilon)$。反向不需预先假定 $L^2(D)$ 是这个扩展压强的函数核。给定 $0<\lambda<1$，由有界指数矩和依概率收敛有 $P_X(\lambda h_\epsilon)\to P_X(\lambda h_0)$。故 $\Gamma_0(m)\ge\lambda\langle m,h_0\rangle-P_X(\lambda h_0)$，令 $\lambda\uparrow1$ 即给 (1) 的极值等式。相同的中点估计给最大化序列极限的唯一性。

在 (5) 中取到的邻域内，所有 $h_\epsilon(m')$ 的压强有共同上界。以 (6) 积分两端的梯度差，得到
$$
     \|h_\epsilon(m')-h_\epsilon(m'')\|_V
                               \le C_m\|m'-m''\|_{V^*}.
$$
因此极限也有该界。将 $h_0(m')$ 和 $h_0(m'')$ 的各自最大化序列代入对方上确界，得到两个支撑超平面不等式，连同局部 Lipschitz 性给出 (1) 的导数结论。

## 倾斜律及对角

先由依概率收敛与 (1) 得 $e^{X(h_\epsilon)}\to e^{X(h_0)}$ 于 $L^1$，负号也由翻号对称成立。对每个 $g\in L^2(D)$，在 $F_\epsilon$ 下 $X(g)$ 的均值为 $\langle m-\epsilon h_\epsilon,g\rangle$，并由[任意场压强 Hessian 上盖](conjugate.md)在去均值后具有统一次高斯界。故 $E_{F_0}X(g)=\langle m,g\rangle$，所有固定测试的二阶矩也收敛。

下面核对熵没有在极限中丢失。写 $F=F_0$，Fatou 和
$$
       E F_\epsilon\log F_\epsilon
                =\langle m,h_\epsilon\rangle-\epsilon\|h_\epsilon\|_2^2
                                               -P_X(h_\epsilon)
$$
给出 $E F\log F<\infty$。又 $F|X(h_\epsilon)|\le F\log F-F+e^{|X(h_\epsilon)|}$，右侧一致可积。由上一段的均值等式对每个单独 $h_\epsilon$ 成立，得到
$$
     E F X(h_0)=\lim E F X(h_\epsilon)
                =\lim\langle m,h_\epsilon\rangle=\langle m,h_0\rangle.
$$
故熵收敛。由依概率收敛、非负函数 $r\log r-r+1$ 的积分收敛，得密度在 $L\log L$ 中收敛。明确地，对每个固定 $c>0$，$c|F_\epsilon-F|\log(1+c|F_\epsilon-F|)$ 一致可积且趋零于概率，因而积分趋零。

对任意实对称有限秩核 $B$，取由 $X$ 读出的二次型 $Q_B=X^\top B X-\operatorname{Tr}(BK)$，先用光滑函数作有限秩表示。由[有限图中心化二次界](square.md)取极限，对 $\|B\|_{\rm HS}\le1$ 有统一的小指数矩
$$
                    \sup E e^{c|Q_B|}<\infty .
$$
确实，原上界中用的是逐核绝对值，$\|K^{1/2}|B|K^{1/2}\|_{\rm HS}\le\|K\|_{\rm op}\||B|\|_{\rm HS}\le\|K\|_{\rm op}$。固定光滑的 $B$ 可在有限格上直接取样，先作矩极限即可。由 $L\log L$ 和指数矩的对偶，$\sup_B |E(F_\epsilon-F) Q_B|\to0$。例如将 $|F_\epsilon-F|$ 除以任意固定小数后用 Young 不等式，再取上极限并送小数至零。这给未截断二点之差的 Hilbert–Schmidt 范数趋零，均值在 $L^2(D)$ 强收敛，于是得 (2)。

(3) 现在由[相对方程 (1)](conjugate.md)和真实磁化的 $L^2$ 收敛直接得出。设 $e_{z,a}$ 为紧支概率核的磨光，$b$ 有界并紧支于 $D$ 内。无噪声时也有
$$
 \lim_{a\downarrow0}\int b(z)\big(K-C_X(h_0)\big)(e_{z,a},e_{z,a})\,dz
                      =\int b\,m^2 .                                 \tag{7}
$$
理由是[平方稿 (3)](square.md)给中心化磨光平方一致的小指数矩和 $L^2$ 消失。先以截断的 $F_0$ 测试，再用 $F_0\in L\log L$ 和同一 Young 估计消去尾部。对 $Y$ 取同一 $m$ 得同样右边。这里依次取两个极限都能消去局部迹项，未把 Hilbert–Schmidt 收敛误用成迹范数收敛。
