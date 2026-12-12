# 实预解窗的径向稳定性

**ising-05 第三批，Lacia，2026-12-12 UTC，条件证明。** 延续[单光坐标稿 (1)–(4)](half.md)、[全纯延拓 (1)–(5)](holomorphic.md)、[实预解窗 (1)–(4)](resolvent.md)及[单磁角频率 (7)–(8)](angle.md)。在任意实际切线上，$f_q(m)=1/(m^2+q)$，$q>0$，$I\Subset(0,\infty)$ 为紧区间。$W_r$ 为向单点梯度空间的等距嵌入，$\mathcal J=\sum j\Pi_j$。

## 结论

$r\mapsto W_r f_q$ 在正半轴上有局部一阶弱导数，而且
$$
 \boxed{\begin{aligned}
    &\lim_{R\to\infty}\int_I\|(\partial_r W_r f_q)|_{r=Rs}\|^2\,ds=0,\\
    &\lim_{R\to\infty}\sup_{|d|\le D}\int_I
       \left(\|W_{Rs+d} f_q-W_{Rs} f_q\|^2+
        \left\|\frac{\mathcal J}{Rs}(W_{Rs+d} f_q-W_{Rs} f_q)\right\|^2\right)ds
                         =0\quad(D<\infty).
 \end{aligned}}                                                      \tag{1}
$$
全部操作在固定 $q$ 下进行。上盖对 $q$ 的正紧段可统一。

## 单侧纵向二阶矩

在[单光坐标稿](half.md)的两槽中还可加强为
$$
          |N_\epsilon(x^2;\phi,\psi)|\le p(F_-)p(F_+),\qquad
           \lim_{\epsilon\downarrow0}N_\epsilon(x^2;\phi,\psi)=0 .  \tag{2}
$$
只需改进该稿 $K<L\le K/\epsilon$ 的 $x^2$ 硬切真空余波。其每枚纵窗 $\chi_*(x/L)$ 满足 $\chi_*(0)=\chi_*'(0)=0$。记 $\tau=Lw/\epsilon$，$s=Lk$，$F(w)$ 为沿图正半轴取值的纵窗 Fourier 系数。两次端点为零，第三次分部只留有限常数，故 $|wF(w)|\lesssim(1+|\tau|)^{-2}$。全窗一致。由 $|D|\lesssim|w|+\epsilon|k|$，乘横窗系数后真空波又有[扩张窗稿 (2)](wave.md)的
$$
                C_j\epsilon(1+|s|)^{-j}(1+|\tau|)^{-1}
$$
上盖。于是每档配对乘 $L^2$ 后为 $O_K(\epsilon L)$，且 $L\to\infty$、$\epsilon L$ 在正紧段时为 $o(1)$。硬切主项为零。其余两端和过渡段、真空乘法的处理与该稿的 $y^2$ 论证相同，有限截断窗在光面 $x=0$ 取零，证 (2)。

## 对有号配对直接取径向导数

沿用[全纯延拓稿](holomorphic.md)在 $\Re q>0$ 的正则窗
$$
       u_{2,q}(m)=d(m^2)/(m^2+q),\qquad
       u_{1,q}(m)=d(m^2)/(m^2+\bar q).
$$
以下也允许两槽同取不含分母的 $d(m^2)$。取 $h_i,h_0$ 均为实紧支光滑，$\operatorname{supp} h_i\Subset(0,\infty)$，$\|h_0\|_2=1$，$h_1=h_2=h$。采用该稿的 $F_{i,R}=e_R W(n,k)u_{i,q}$ 和相同的变量 $r=\sqrt{n^2+k^2}$。定义
$$
             \mathcal A=n\partial_n+k\partial_k=r\partial_r .
$$
它对梯度像有分布等式
$$
     R^{-1}\mathcal A P_R[\zeta]
         =\partial_n P_R[(b-\epsilon^2a)\zeta]
                 +R^{-1}\partial_k P_R[k\zeta]-2R^{-1}P_R[\zeta].
$$
对 $\Im q\ne0$ 以及无分母窗，仍可用全纯延拓稿的 $\epsilon^2$ 一次 Taylor 及粗界丢去二次余项。第一项与第一项的交叉配对趋零，由 (2)。第一和第二项相配，按单光坐标稿的 $xy$ 上盖至多为 $O(\epsilon^{1/2})$。第二项与第二项按 $y^2$ 上盖也趋零。为直接消去末项，改取 $\mathcal A+2$。于是
$$
        \left\langle R^{-1}(\mathcal A+2) F_{1,R},
                          R^{-1}(\mathcal A+2) F_{2,R}\right\rangle\to0 .     \tag{3}
$$
这里只用了前两项，含最后一项的非归一算子不需要另估计。

在 (3) 左侧按径向和包络求导。对固定 $R$，所用的径向弱导数均存在。确实按[全纯延拓稿 (5)](holomorphic.md)的同一证明，对任意偶 Schwartz 窗 $u$，取在所需圆盘上为一的空间频率截断，普通磁波的二次位置矩有限，故其梯度像在该盘上有一阶弱导数。沿射线去掉不依赖半径的酉旋转，得到 $W_r u$ 的弱导数。对 $0<R\le T$ 有
$$
          \int_I\|(\partial_r W_r u)|_{r=Rs}\|^2\,ds
                    \le C_{I,T} R^{-2}\,p_T(u)^2 ,                 \tag{4}
$$
由径向积分测度 $r\,dr$ 与原粗界。包络相同且实，所以 (3) 的两个交叉项之和含有 $\partial_r\langle W_r u_{1,q},W_r u_{2,q}\rangle=0$。标量项本身为 $O(R^{-2})$，因 $\mathcal A$ 作用于包络只需导 $h(r/R)$ 和 $h_0(k)$，$\sqrt{n/r}$ 齐次零次。因此精确按 $t=r/R$ 换元后，(3) 给
$$
     \int_0^\infty t^2 h(t)^2
           \left.\langle\partial_r W_r u_{1,q},
                         \partial_r W_r u_{2,q}\rangle\right|_{r=Rt}\,dt
                     \longrightarrow0 .                            \tag{5}
$$

## 延拓和求和

(4) 保证每个固定 $R$ 时 (5) 的左侧在 $\Re q>0$ 全纯。前面的所有先验上盖对 $q$ 的正实轴附近至多损失 $C(1+|\Im q|^{-N})$，与 $R$ 无关。于是与全纯延拓稿末节同样对 $\log(1+|\,\cdot\,|)$ 作面积上盖，在右半面的每个紧集得到一致上盖和局部一致收敛。取实 $q>0$ 和在 $I$ 上为一的 $h$，即得正则窗的 (1) 第一行。无分母窗的结果亦已同时证明，所需上盖只用固定半范数。

再用[实预解 (4)](resolvent.md)的二幂分解。其第 $L$ 档在 (1) 第一行左侧的平方根至多为
$$
          C_q L^{-7/2}g_X(1/L)\max(1,L/R).
$$
确实该稿 (3) 前的单点空间换元对弱导数恰多付 $1/L$，与原来的角权 $1/r$ 相同。若 $R/L\le1$，使用 (4)。这说明固定 $R$ 局部弱导数的合并和 $R\to\infty$ 的取限都合法，证得第一行。第二行按[角频率 (8)](angle.md)的证明，无权部分先用一维 Cauchy，带 $\mathcal J$ 时先用有限角权，再由实预解稿的角二阶矩一致可积性去掉上限。上盖对 $q$ 的正紧段可统一，本页极限只需固定 $q$。
