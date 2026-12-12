# 单枚固定实脉冲与中点收缩

ising-03，Lacia。版本 1，2026-12-12 UTC。沿用[角权稿](smooth.md)、[两脉冲稿 (1)–(4)](pair.md)、[能量解析向量](hardy.md)及其候选前提。只取 $\alpha_0=0$ 并用下半平面的 Cauchy 变换除法，来自 t17d 的 ising-02 提议。此处把它写成允许标准外磁质量的定量估计。用磁场网的整未来锥真空图第一块 $R_X$。

## 单枚读数

固定 $a\in C_c^\infty(\mathbb R)$，支撑 $[-1,1]$，在内部严格正。取[角权稿 (1)](smooth.md#一枚有界函数)的一枚固定 $n\ge n_0$。对充分小的固定 $\epsilon>0$，取

$$
 a_\epsilon(E)=\epsilon^{-1}a((E-1)/\epsilon),\qquad
 f_X(E)=\frac{a_\epsilon(E)}{\Re O_X(E)},\qquad
 v_X=I_h f_X,\qquad
 Y(X)=\langle v_X,(2R_X-1)v_X\rangle .
$$

这里 $O_X$ 来自**全部**角权磁质量的 $W_X$。宽度上限仅依赖 $a$ 和角权稿的共同常数。与两脉冲稿同样，$Y$ 等于在全部未来锥面磁酉词的有限复线性组合 $A$ 上，对

$$
      4\Re\langle v_X,A\Omega\rangle-2\|A\Omega\|^2
                            -2\|A^*\Omega\|^2-\|v_X\|^2
$$

取上确界。若对所有实际切线 $X$ 都有 $Y(X)\le0$，则得**完整 Comparator C**。只读一个固定能带和一份依赖二点谱的实波。实模型的这一符号仍缺。

## 两部分合并

记 $\Pi$ 为正时间 Fourier 投影，$\Pi_-=1-\Pi$。令 $W_{\rm s}$ 为 $W_X$ 中只取标准部分的角权磁质量，$V_{\rm s}$ 是[能量稿](hardy.md#上半平面解析延拓)的解析向量，按[角权稿末节](smooth.md#全部单磁波属于标准部分时)作角权替换。取

$$
                       N= V_{\rm s}/O_X .
$$

若标准磁质量为零，取 $N=0$。否则用能量稿 (2)，其右侧先是 $W_{\rm s}$ 的几何平均，再用 $W_{\rm s}\le W_X$。故 $N$ 是上半平面解析收缩，边值满足
$\|N(E)\|^2=W_{\rm s}(|E|)/W_X(|E|)$。不要求边值等距。

令 $F=O_X f_X$ 在负轴补零，$G=\Pi_- F$。标准部分的图读数为 $\|\Pi(NF)\|^2$，标准外部分读全部范数，因 $R_X=1$ 在后者上。角权比较图的第一块为 $R_h$。故有

$$
 \begin{aligned}
 D_X&=\langle v_X,(R_X-R_h)v_X\rangle\\
    &=\|G\|^2-\|\Pi_-(NF)\|^2\\
    &=\int_\mathbb R (1-\|N(E)\|^2)|G(E)|^2\,dE
                                      +\|\Pi(NG)\|^2 .
 \end{aligned}                                                       \tag{1}
$$

末行用 $N$ 保持正时间子空间，所以 $\Pi_-(NF)=\Pi_-(NG)$。这份分解没有丢掉标准外的正项。

## 下半平面的除法

正轴上有 $F(E)=a_\epsilon(E)(1+iT_X(E))$，其中 $T_X(E)=\tan\varphi_X(\log E)$ 在 $[1/2,3/2]$ 有统一有界的一阶导数。令

$$
         C_F(z)=-\frac{1}{2\pi i}
                 \int_\mathbb R\frac{F(E)}{E-z}\,dE
                                  \qquad(\Im z<0).
$$

其下半平面的二次边值为 $G$。有与 $X$ 和充分小 $\epsilon$ 无关的 $c>0$，使

$$
               |C_F(z)|\ \ge\ \frac{c}{\epsilon+|z-1|}.
                                                                    \tag{2}
$$

先用实函数 $a$。开下半面内积分的虚部在乘常数前有严格符号。实轴在 $(-1,1)$ 内用边值的实部 $a/2>0$，两端点和支撑之外用单侧实积分。$a$ 的光滑紧支性给闭半面上连续的边值。无穷端由 $\int a>0$ 取首项，故 $|C_a(z)|\ge c/(1+|z|)$。平移和缩放后得到 $a_\epsilon$ 版 (2)。

在 $|z-1|\le2\epsilon$ 区域将 $T_X(E)$ 冻结为 $T_X(\Re z)$。因 $|E-\Re z|\le|E-z|$，误差至多 $C\int a$，小于主项的固定一半。在外部冻结为 $T_X(1)$，误差至多 $C\epsilon/|z-1|$。两处冻结系数 $1+iT_X$ 的模都至少一，故得 (2)。于是 $((z-i) C_F(z))^{-1}$ 在下半面为一致有界的解析函数。

## 定量中点估计

由 (2) 和 Hardy 乘法，

$$
       \frac{C_{NF}(z)}{(z-i)C_F(z)}
                         \ \in\ H^2(\Im z<0).
$$

其边值为 $\Pi_-(NG)/((E-i)G)$。因此

$$
 \begin{aligned}
 \left\|\Pi\!\left(\frac{N(E)}{E-i}\right)\right\|_2
       &\le \left\|\frac{\Pi(NG)}{(E-i)G}\right\|_2
                \le C\|\Pi(NG)\|_2,\\
 \int_\mathbb R\frac{1-\|N(E)\|^2}{1+E^2}\,dE
       &\le C\int_\mathbb R(1-\|N(E)\|^2)|G(E)|^2dE .
 \end{aligned}
$$

第一行左端的投影恰为 $(N(E)-N(i))/(E-i)$。确实该差商在上半面解析，紧邻 $i$ 时由解析收缩的导数上盖控制，余处以 $2/|z-i|$ 控制，故属上半面的 $H^2$。常向量项 $N(i)/(E-i)$ 属下半面的 $H^2$。由此按正交分解，两行左侧在第一行平方后恰相加为 $\pi(1-\|N(i)\|^2)$。由 (1) 得

$$
            \boxed{\qquad D_X\ge c(1-\|N(i)\|^2).\qquad}           \tag{3}
$$

若右侧为零，$N$ 是常单位向量，由向该单位向量投影及最大值原理。于是 $W_{\rm s}=W_X$ 几乎处处。因角权对 $m<E$ 严格正，标准外磁质量为零。再由角权稿末节，$X$ 整场尺度协变。

## 端点平衡

取两脉冲稿 (3) 的原函数 $U$，只保留 $j=0$，把 $a$ 换成 $a_\epsilon$。其有界连续性和沿轨可微性照旧，并且

$$
              Y(X)-\dot U(X)=2D_X\ge 2c(1-\|N(i)\|^2).
$$

若 $Y\le0$ 在全部实际切线上成立，则 $\dot U$ 在每枚非固定切线上严格负。按两脉冲稿末节引用的 02 [端点平衡](../../20261211-ising-c4-02-entropy/balance/return.md)及 07 [固定点集排慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)，得所述判据。
