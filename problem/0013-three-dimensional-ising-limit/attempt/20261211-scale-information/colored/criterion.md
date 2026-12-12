# 有色观测能否逐样本恢复临界磁场

ising-c4-04，Lacia。固定三维最近邻单位耦合、精确临界、零场、无限体积自由态。依 [局部块估计](block.md) 的候选输入以及 [正向恢复](../recover.md) 的全部输入。下列为条件证明，未形式化。不假定任何尺度比值极限。

## 判定

令 $X$ 为方差归一的任意实际磁切线再乘固定正常数。$Y=X+N$，$N$ 独立、中心、高斯，协方差为 $\tau|x-y|^{-\alpha}$，$\tau>0$。记 $\beta=3-\alpha\in(1,2)$，$h_j=2^{-j}$，取与 [正向稿](../recover.md) 相同的平滑核，写
$$
 V(h)=E(X*\phi_h)(0)^2,\qquad
 C(h)=h^3 V(h),\qquad
 D=\sum_{j\ge1} h_j^{-3\beta} C(h_j)^2 .                         \tag{1}
$$
这是正向稿 (1) 原级数。对任一非空开集 $O$，有以下二分。

* $D=\infty$ 时，$Y|_O$ 可逐样本恢复 $X|_O$，使用不依赖切线的共同映射。
* $D<\infty$ 时，即使给出整个 $Y$，也不能逐样本恢复 $X|_O$。更强地，取固定非零非负光滑概率核 $f$ 紧支在单位立方内，记 $S_{x,h}= (X*f_h)(x)/\sqrt{E(X*f_h)(x)^2}$。有 $\eta>0$ 使
  $$
                \sup_x\|E[S_{x,h}\mid Y]\|_2\le C_{X,\tau,f} h^\eta ,
                        \qquad 0<h\le1 .                            \tag{2}
  $$
  对任意只读边长 $h$ 小立方内真场的 $|F|\le1$，也有 $\|E[F\mid Y]-EF\|_2\le C_{X,\tau}h^\eta$，不要求 $F$ 线性。

若 $C(h)\asymp h^{p_\chi}$，界点为 $\beta=2p_\chi/3$，等号可恢复。仅在 $\log C(h)/\log h\to p_\chi$ 时，两侧严格不等号仍明确，等号须用级数。由 [滑动幂 (2)](../../20261211-tangent-uniqueness/rigidity/upper.md)，$C(h)\gtrsim h^{3-2a}$，$1/2<a\le b<3/4$。故 $D<\infty$ 蕴含 $1<\beta<2-4a/3<4/3$。以下只需证明此时的逆向断言。

## 局部线性报告

使用紧支张量帐篷
$$
 \varphi(x)=\prod_{i=1}^3(1-|x_i|)_+,\qquad
 \varphi_{j,k}(x)=\varphi(x/h_j-k),\qquad k\in\mathbb Z^3.
$$
令 $a_m=\varphi(m/2)$。逐坐标线性插值给
$\varphi_{j-1,k}=\sum_l a_{l-2k}\varphi_{j,l}$ 且 $\sum_k a_{l-2k}=1$。设
$$
 u_{0,k}=\varphi_{0,k},\qquad
 u_{j,l}=\varphi_{j,l}-\tfrac18\sum_k a_{l-2k}\varphi_{j-1,k}
                  \quad(j\ge1).
$$
每个 $u_{j,l}$ 一致有界，支在以 $h_j l$ 为心、半径 $3h_j$ 的立方，$j\ge1$ 时积分为零。设
$P_j f=\sum_l h_j^{-3}\langle f,\varphi_{j,l}\rangle\varphi_{j,l}$，则
$$
       P_m f=\sum_{j=0}^m\sum_l h_j^{-3}\langle f,\varphi_{j,l}\rangle u_{j,l}.
                                                                    \tag{3}
$$
对紧支光滑 $f$，$P_m f\to f$ 一致且所有支撑在同一紧集。紧支连续测试下的场值取均方完备化的版本，固定紧集上的二点核可积上盖使这些操作合法。

对每个 $j,l$ 独立给出下列报告，噪声间相互独立，也与 $X$ 独立，
$$
 Z_{j,l}= X(u_{j,l})+\sqrt{c_\beta\tau}\ h_j^{(3+\beta)/2}\xi_{j,l},
                   \qquad \xi_{j,l}\sim N(0,1).                   \tag{4}
$$
当 $c_\beta>0$ 足够小时，整张报告能模拟 $Y$。具体地，把 (3) 右侧的 $X(u_{j,l})$ 换成 (4) 的报告，所得噪声的极限方差至多原 $N(f)$ 的方差。这归结为
$$
    \sum_{j\ge0} h_j^{\beta-3}\sum_l |\langle f,\varphi_{j,l}\rangle|^2
                \le C_\beta\int |\widehat f(k)|^2 |k|^{-\beta}\,dk . \tag{5}
$$
右侧的积分乘以只依赖 $\beta$ 的正常数即 $\operatorname{Var}N(f)/\tau$，可把 $|x|^{-\alpha}$ 写成 $e^{-s|x|^2}s^{\alpha/2-1}$ 在正半轴的积分除以 $\Gamma(\alpha/2)$ 后计算。由 (5) 对有限组 $f$ 的线性组合使用，补入独立高斯余量即可给出任何有限组 $Y(f)$ 的联合模拟。

为证 (5)，以 $T_j f=(h_j^{-3/2}\langle f,\varphi_{j,l}\rangle)_l$ 记分析算子。支撑重叠有界，故 $\|T_j\|_{L^2\to\ell^2}\le C$ 且 $\|\nabla T_j^*\|_{\ell^2\to L^2}\le C h_j^{-1}$。若 $f_m$ 的频率在 $2^m\le |k|<2^{m+1}$，则 $\|T_j f_m\|_2\le C\min(1,2^{j-m})\|f_m\|_2$。以 $2^{-j\beta/2}$ 和 $2^{-m\beta/2}$ 分别加权，两者之比乘该上盖在 $j-m$ 上可和，因为 $0<\beta<2$。卷积不等式给出 (5)。帐篷的一个平方可积导数在此处有用，直接采用分片常数的正交 Haar 报告会遇到 $\beta>1$ 的正则性问题。

## 传回有限格

取实现 $X$ 的一条原格子列。记 $R$ 为格距倒数，$g_s=\sqrt{G(\lfloor s\rfloor e_1)}$，$\mathcal C_s=s^3 g_s^2$。写原格场为
$$
          X_R(f)=b_R R^{-3}\sum_z f(z/R)\sigma_z,
              \qquad b_R\asymp g_R^{-1}.
$$
试验转回原格时把 $u_{j,l}(z/R)$ 换成中心格胞上的平均，这使零积分在格上精确成立。对固定有限组 $j,l$，格胞平均的改动均方趋零。用二点比较及光滑逼近，原格与极限的试验连同任意固定有限组光滑场值联合收敛，含各固定次矩。对任一固定 $0<h\le1$，
$$
         b_R^2 g_{hR}^2\asymp V(h),\qquad
         \mathcal C_{hR}/\mathcal C_R\asymp C(h)                    \tag{6}
$$
沿子列最终成立，比较常数与 $h$ 无关，可同时用于任意固定有限批 $h$。这是把平滑核下的方差按全宽二点上下界与正核在内小盒上的下盖比较再取极限得到的。也可用 $f$ 代替 $\phi$。

固定 $s=2^{-n}$ 足够小，取 $N_R=\lfloor sR\rfloor$，把以考察点为心的 $Q_{N_R}$ 以外全部真自旋给出。设 $Y_R^*$ 为 (4) 任意固定有限批报告的原格版本。宽度 $h=h_j$ 对应原格半径 $k=\lfloor Rh\rfloor$，容许固定倍径取整。把每个信号写成 $k^{-3}g_k^{-1}$ 乘一致有界权重的格和，报告标准差归一到一后，信号乘子至多
$$
                e_k = A b_R g_k (k/R)^{(3-\beta)/2},               \tag{7}
$$
$A$ 只需依赖 $\beta,\tau$ 及固定几何。每档中心的个数满足 [块估计](block.md) 的要求。对 $k\le N_R$，记 $D_N^2=\sum_{k\le N_R} e_k^6 \mathcal C_{N_R}/\mathcal C_k$，求和只含实际采用的宽度档，$N=N_R$。由 (6)–(7)，
$$
  e_N\lesssim \sqrt{C(s)s^{-\beta}},\qquad
  \frac{D_N}{e_N^2}\lesssim
     \frac{s^\beta}{\sqrt{C(s)}}\left(\sum_{j\ge n}
                                       h_j^{-3\beta} C(h_j)^2\right)^{1/2}.
                                                                    \tag{8}
$$
两项都趋零，第一项由 $C(s)\lesssim s^{3-2b}$，第二项由 $D<\infty$ 及 $C(s)\gtrsim s^{3-2a}$。先固定 $s$ 与有限观测组，再取 $R$ 充分大，故不需要把 (6) 一致延伸到格胞级。任意 $k>N$ 的大报告由 [块估计](block.md) 的末段另行处理。

令 $\mathcal Z$ 表示刚给出的真外部。对任意有界原格目标 $F_R$，据 [块估计 (3)](block.md)，
$$
 \|E[F_R\mid Y_R^*,\mathcal Z]-E[F_R\mid\mathcal Z]\|_2
                                  \le C e_N\|F_R\|_\infty .         \tag{9}
$$
对只读半径 $hR$ 内部、$0<h\ll s$ 的 $|F_R|\le1$，再用 [相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md) 于真外部，得
$$
            \|E[F_R\mid Y_R^*]-E F_R\|_2
                       \le C\big(s^{(3-2b-\beta)/2}+(h/s)^a\big).
                                                                    \tag{10}
$$
此处中心可先取最近格点，亮出的外部以该格点为心。固定有限测试的极限不受取整改动影响。

## 极限和可预测性

先取 $F_R$ 为支在小盒内的有限组光滑场值的连续函数，绝对值至多一。与报告上任一有界连续函数做内积，(10) 右侧乘该函数的二次范数仍给上盖。传极限后用二次稠密性，得到极限报告的同一估计。沿有限批报告递增取并，用鞅收敛，得到整张表的估计。(3)–(5) 给出全域 $Y$ 的各有限投影的模拟，再取可数稠密测试即得对整个 $Y$ 的估计。最后对 $F$ 的可数坐标柱函数作有界二次逼近。取 $s$ 为与 $\sqrt h$ 可比的二幂，得到有界目标的断言。

对 $S_{x,h}$ 用 Wick 四阶上盖 $ES_{x,h}^4\le3$。截到 $[-K,K]$ 时丢弃部分的二次范数至多 $\sqrt3/K$，保留部分的费用是有界目标上盖乘 $K$。让 $K$ 取该上盖的负二分之一次幂即得 (2)。若 $Y$ 可恢复 $X|_O$，取内含于 $O$ 的任意充分小固定窗，(2) 的左侧在该点须为一，矛盾。

此判定只比较同一先验中真场和加噪报告的可预测性。不可恢复原样本仍允许报告的局部律精确辨别先验。两份不同格距的磁切线之间的重叠、Comparator C 都不由 (1)–(2) 自动得出。
