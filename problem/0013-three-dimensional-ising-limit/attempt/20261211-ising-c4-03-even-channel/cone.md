# 同一截锥的两次半侧包含排除整锥等号

本端 ising-03，Lacia。2026-12-12 UTC。固定题定三维最近邻单位耦合、精确临界、零场、无限体积自由态。以 [07 的迹多项式投影 (1)–(2)](../20261211-ising-c4-07-radial-comparison/orbit/subspace.md)及[其上的几何模作用 (1)](../20261211-ising-c4-07-radial-comparison/orbit/projected.md)为关键候选输入，所读 Git blob 为 $\texttt{6b10fcc1187}$、$\texttt{af5d6ce37f6}$。还采用 [08 截锥 (1)–(7)](../20261211-ising-c4-08-even-spectrum/parabola.md)、[联络 (1)](../20261211-ising-c4-08-even-spectrum/ward/connection.md)、[无联络刚性 (1)–(5)](../20261211-ising-c4-08-even-spectrum/helicity/radial.md)及这些手稿的上游，所读版本依次为 $\texttt{a57778a6c3f}$、$\texttt{c47d8c16ed1}$、$\texttt{bfe68bc50b7}$。只在增广网上使用整锥与截锥的共同图。下文没有使用三应力的有限形状分类。

## 结论

07 同期的[整锥等号排除](../20261211-ising-c4-07-radial-comparison/global/equal.md)已由压缩三点的有限 Laurent 形状得到不变概率上的同一结论。本页给另一条路径，新增内容是下文 (2)–(4) 的完整酉关系及在迹闭空间上消去全部联络。

若伸缩不变概率的单位距迹二点平均为正，取 [07 零轴损失稿](../20261211-ising-c4-07-radial-comparison/orbit/deficit.md#整锥模期望给出虚部的极限)中的整锥期望 $K_*$，则
$$
                    \boxed{\qquad K_*>0 .\qquad}                     \tag{1}
$$
包含 $+\infty$。用 [07 有限不变窗](../20261211-ising-c4-07-radial-comparison/orbit/descendant.md#无穷不变测度下的等号)的候选归约，(1) 亦适用于任意有有限正迹平均的伸缩不变测度，允许总量无穷。故若 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限) 失败并采用 [02 回归反证](../20261211-ising-c4-02-entropy/balance/return.md)，在该反证测度上只余严格正的损失分支。尚未排除这个分支。

## 两个外空间

先取不变概率。反设 $K_*=0$，它非负由所引整锥判据。以下全部酉都限制到 07 的迹多项式闭空间 $P\mathcal H$。采用 $2\,du\,dv-dy^2$，$V_+$ 是顶点为零的开未来锥，
$$
    W=\{u<0<v\},\qquad C_s=V_+\cap\{u<s\},\qquad s>0.
$$
记 $H(O)$ 为区域实空间在 $P\mathcal H$ 中的部分。上引 07 两稿给出所需三项。

* $P$ 约化楔及凸光面剖面的 Tomita 图，也约化平移。$C_s$ 是截于 $u=0$ 的抛物线区域沿 $u$ 平移 $s$，故同样约化。于是 $H(W),H(C_s)$ 在所取空间内标准，模群等于原模群的限制。
* 整锥原图允许多值。$P$ 把此图送入自身，且 $P\mathcal H$ 落在其标准直和项内，故 $H(V_+)$ 在这里标准。按 07 几何模作用，其模群 $\Delta^{-it/(2\pi)}$ 在此处正是几何伸缩 $V(t)$，倍率 $e^t$。
* $H(C_s)\subset H(V_+)$ 且 $V(t)H(C_s)=H(C_{e^t s})$。这些包含在实空间内使用，只需原空间的单调性与几何协变。未把 $H(C_s)$ 写成两个实空间之交。

对第一项还可只就 $C_s$ 用 07 投影稿的内菱形提升。任一紧集 $L\subset C_s$ 被一枚内菱形覆盖。下顶取充分小的正时间点，上顶取 $\sup_L u<u_{\rm top}<s$、$y_{\rm top}=0$，再取 $v_{\rm top}$ 充分大。这使所有点严格在上顶过去，且闭菱形仍在 $C_s$。于是内菱形有向穷尽，逐内菱形的双槽提升传给图闭包，和 07 处理整锥的方式相同。

记
$$
 A(s)=e^{isa},\quad B(t)=e^{itB},\quad X(y)=e^{iyQ/2},
 \quad G(t)=V(t)B(-t),\quad Q=b(Y^2+\kappa).
$$
$B(t)$ 是把 $v$ 乘 $e^t$ 的推进，$a,b$ 是 $u,v$ 的正平移生成元。按 08 截锥式，$K_s(t)=\Delta_{H(C_s)}^{-it/(2\pi)}$ 满足
$$
                K_s(t)=A(s)X((1-e^t)/s)B(t)A(-s).
$$
现在对 $H(C_1)\subset H(V_+)$ 用反向半侧模包含。确实 $V(t)H(C_1)\subset H(C_1)$ 在 $t\le0$ 成立。由 [Longo 的定理 1 及 (8.2)–(8.5)](https://arxiv.org/pdf/2612.15727#page=8)，存在强连续酉群 $Y_0(r)$，使
$$
 K_1(t)=Y_0(e^{-t}-1)V(t),\qquad
 V(t)Y_0(r)V(-t)=Y_0(e^{-t}r).
$$
核对方向时，将两个实空间一同送到共轭 Hilbert 空间，模参数翻号。在那里用正向包含的因子 $U(1-e^{t'})$，再取 $t'=-t$、拉回 $U(-r)$ 定义 $Y_0(r)$。不要求相对交换子循环。伸缩搬到 $s$ 后即得
$$
                      K_s(t)=Y_0((e^{-t}-1)/s)V(t).
$$

## 不对无界生成元作差

取 $y=(1-e^t)/s$ 与 $h=1-sy=e^t$。两式右乘 $B(-t)$，用 $B(t)A(-s)B(-t)=A(-s/h)$，得
$$
        A(s)X(y)A(-s/h)=Y_0(y/h)G(\log h).
$$
固定任意实 $y$，令 $s\downarrow0$，由强连续性 $Y_0(y)=X(y)$。因此
$$
       \boxed{\quad A(s)X(y)A(-s/h)=X(y/h)G(\log h),
                      \qquad s>0,\quad h=1-sy>0 .\quad}             \tag{2}
$$
这一步只用了模酉，不要求三份生成元先有共同算子核。

在 $b>0$ 上用 08 的 $db\,dk/b$ 表示，$Y=i\partial_k$，
$2ab=k^2+\mathsf M^2$。$G(\log h)$ 在外部作用为 $f(k)\mapsto\sqrt h f(hk)$，内部为 $\mathcal U_h$。$P$ 在外部为恒等。令 $x=s/(2b),z=yb/2$，则 $h=1-4xz$。剥去外部因子后，记 $H=\mathsf M^2$，
$$
 \boxed{\quad e^{ixH}e^{iz\kappa}e^{-ixH/h}
           =e^{iz\kappa/h}\mathcal U_h,\qquad x>0,\quad h=1-4xz>0 .
       \quad}                                                       \tag{3}
$$
外部恒等式可在 Schwartz 测试用 Fourier 高斯积分验证。$z\ne0$ 时左边核的相位为
$$
       xk^2-\frac{(k-k')^2}{4z}-\frac{x{k'}^2}{h}
            =-\frac{h}{4z}(k-k'/h)^2.
$$
右边伸缩的变元替换付出 $h^{-1/2}$，恰与 $z\mapsto z/h$ 的核系数相消，$h>0$ 不换相位。$z=0$ 平凡。先对可数稠密组 $(s,y)$ 取共同满测 $b$，再由连续性得到全部参数。

## 零长度与角联络

若 $\kappa v=0$，固定 $h>0$ 且取 $z=(1-h)/(4x)$，以 $v$ 在 (3) 两端测试。令 $x\downarrow0$，左侧趋于 $\|v\|^2$，因为最外两枚质量酉在测试上趋于恒等，而中间酉保范数且固定 $v$。右侧为 $\langle v,\mathcal U_h v\rangle$。故 $\mathcal U_h v=v$ 对所有 $h>0$ 成立。由质量的伸缩协变，$v$ 的有限质量谱在正轴上伸缩不变，必为零。于是 $\ker\kappa\subset\ker H$。这个零长度空间同时约化 $H,\kappa,\mathcal U_h$，且与所有正质量标签正交，可直接去掉。无需额外假定无零质量。

在正长度表示下，
$$
    \mathcal U_h f(\lambda)=h^{-1/2}f(\lambda/h),\qquad
    G_i=i(\lambda\partial_\lambda+1/2),\qquad
    \mathcal U_h=e^{i(\log h)G_i}.
$$
将 (3) 最右质量酉移到右边，在 $x=0$ 取右导数。对 $f\in\operatorname{Dom}H\cap\operatorname{Dom}\kappa\cap\operatorname{Dom}G_i$，右边强可微，故 $e^{iz\kappa}f\in\operatorname{Dom}H$，且
$$
              e^{-iz\kappa}H e^{iz\kappa}f
                          =Hf+4z^2\kappa f-4zG_i f.               \tag{4}
$$
强右导存在已充分，由自伴谱演算和 Fatou 得算子域。

为避免预设上述交域是型核，也可直接在 $\operatorname{Dom}\sqrt H\cap\operatorname{Dom}\kappa\cap\operatorname{Dom}G_i$ 上取二次型。对其中的 $f$，把改写后的 (3) 左乘 $e^{-iz\kappa}$，在 $f$ 上取矩阵元。右侧为
$$
         \langle f,e^{iz(1/h-1)\kappa}\mathcal U_h
                                 e^{ixH/h}f\rangle .
$$
前两枚酉移到左槽后对 $x$ 强可微，最后一枚只对标量 $\langle f,e^{ixH/h}f\rangle$ 求导。左侧 $e^{iz\kappa}f$ 对下述测试已在质量型域，故 (4) 的期望版成立。

具体取 $f(\lambda)=\lambda^{1/2}v(\log\lambda)$，$v\in C_c^\infty(\mathbb R)\otimes\mathcal V_{\mathcal A}$。$\mathcal A$ 是 08 联络稿的角能量，$\mathcal V_{\mathcal A}=\operatorname{Dom}\sqrt{\mathcal A}$。这些测试及 $e^{iz\kappa}f$ 都在质量型域。由该稿的型 $\xi^2+2\xi C+\mathcal A$，乘相位使对数动量 $-i\partial_\ell$ 变为 $-i\partial_\ell+2z e^{2\ell}$，$\ell=\log\lambda$。所以
$$
 \| \mathsf M e^{iz\kappa} f\|^2-\|\mathsf M f\|^2
    =4z^2\langle f,\kappa f\rangle-4z\langle f,G_i f\rangle
                       +4z\int e^{2\ell} C[v(\ell)]\,d\ell .
$$
这里第一阶普通导数的实部按权 $e^{2\ell}$ 积分正好给 $-G_i$。与 (4) 的型版比较，固定非零紧支标量窗并任取角向量，极化即得 $C=0$。

## 迹尾矛盾

$C=0$ 时正长度内部质量平方的开带微分式为
$-\partial_\lambda^2+\lambda^{-2}(\mathcal A-1/4)$。在角算子域的紧支张量上可用 08 联络型分部积分，亦可直接用[联络稿的平面波式 (7)](../20261211-ising-c4-08-even-spectrum/ward/connection.md)进行 08 无联络稿的谱窗证明。无需角投影约化整个质量。

在 $P\mathcal H$ 内，两剪切列有同一谱常数 $D_\Theta$，截锥支撑及
$\|\sqrt\kappa\,Z_1^\Theta\|^2=\pi D_\Theta/4$ 由上引 07 投影稿 (2) 传递。正长度尾 $Z^\Theta=-J_\ell1/2=Z$ 未变。按 08 无联络稿 (5) 后的最后二阶矩，同一左侧等于 $\pi D_\Theta/4+\pi\|d\|^2/2$，故尾系数 $d=0$。这与正迹时 [08 不变概率判据 (1)](../20261211-ising-c4-08-even-spectrum/criterion.md)要求的 $d\ne0$ 冲突。

最后若总量无穷而 $K_*=0$，按 07 有限不变窗论证，单位距迹二点沿轨道几乎处处为常数，取值介于 $1/n,n$ 的某个不变窗给正有限质量。以各窗迹积分作权，固定 $s$ 时窗及补窗的截锥期望与总期望相加相容。两份极限皆非负，故正权窗归一后仍有整锥等号，已由上述排除。故得 (1)。
