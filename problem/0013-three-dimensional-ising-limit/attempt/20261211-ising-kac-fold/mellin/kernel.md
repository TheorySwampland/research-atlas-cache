# 全质量 Mellin 对照的零自旋核

固定原题实际磁切线的紧伸缩不变集 $K$。采用 t16w [对照算子 (1)–(2)][column] 和其全部输入，特别是正质量、正长度的表示、08 [正长度联络 (1)–(2)][connection]、02 [中心变换 (1)][center]，以及本端[点源 (1)–(4)](source.md)、08 [偶投影 (5)][even] 和[磁偶极 (1)][dipole]的候选结论。使用本端[最小磁权 (1)](weight.md)的 $d_*=1/2+\delta$ 和 $\pi$。令 $\gamma>0$ 为磁偶极余幂。只在本页写 $\mathsf S(z)$ 表 Mellin 对照，避免与静止自旋混淆。

## 输出

以 $x=\log M$、$y=\log\Lambda$ 为全质量和全长度的 Lebesgue 坐标，值域为 $\mathcal E,\mathcal N$。在几何伸缩平凡化中，静止自旋、翻号与内部实结构在质量侧都是常值，$\mathcal E_0$ 表静止自旋零子空间。设
$$
      z=t+i\sigma,\qquad
                 0<\sigma<\min(1/2,\delta+\gamma),
             \qquad \lambda=\sigma-\delta-it .
$$
对 $v\in\mathcal E_0$，记 $w_v(x)=e^{-izx}v$。则有
$$
 \boxed{\quad
  \mathsf S(z)v=0\quad\Longleftrightarrow\quad
   \begin{cases}
    w_v=c(X)\Phi_X\quad\text{在内部直积分的质量反对偶中},\\
    c\in L^2(\pi),\quad c(\sigma_s X)=e^{\lambda s}c(X)
                         \quad\text{对每个固定 }s,\ \pi\text{ 几乎处处}.
   \end{cases}
   \quad}                                                           \tag{1}
$$
$\Phi_X=J_X1$ 使用磁质量规范 $2\pi\int e^{-rm}d\rho_X(m)=rK_X(r)$。若选[极端最小磁权](weight.md#中心方向)，得到
$$
 \boxed{\begin{aligned}
     \dim(\ker\mathsf S(z)\cap\mathcal E_0)&\le1,\\
     \ker\mathsf S(z)\cap\mathcal E_0&=0
                                     &&(0<\sigma<\delta),\\
     \ker\mathsf S(i\delta)\cap\mathcal E_0&=\mathbb C\mathbf e .
 \end{aligned}}                                                     \tag{2}
$$
$\mathbf e$ 为共同磁方向。在翻号偶部分的零自旋上，整个 $0<\sigma<1/2$ 无核。最后一项及以下论证不是关于 $\mathsf S(z)^*$ 的结论，尚未排除非闭值域。

## 从对照到正长度带

在质量侧 $w_v\in(\operatorname{Dom}M)^*$，且
$$
             \|\mathbf1_{M\le L}w_v\|^2
                             =L^{2\sigma}\|v\|^2/(2\sigma).
                                                                    \tag{3}
$$
任取 $\chi\in C_c^\infty(\mathbb R)$ 与 $n\in\mathcal V=\operatorname{Dom}\sqrt A$，$A$ 为角能量算子，取 $a_\Lambda(y)=\chi(y)n$。用 t16w [对照算子 (1) 的伴随公式][column]及 $\widehat f(t)=\int e^{-itx}f(x)dx$，
$$
  \langle a,w_v\rangle
       =\langle\widehat a_M(-\bar z),v\rangle
       =\overline{\widehat\chi(\bar z)}
                          \langle n,\mathsf S(z)v\rangle .           \tag{4}
$$
所有 $a$ 都在内部质量图中。

这些张量在正长度紧带支撑的 $\operatorname{Dom}M$ 向量中图稠密，允许略宽的带。说明为什么即使有未必为算子的联络也成立。先在固定开带内用几何伸缩的小光滑卷积。伸缩对质量精确换元，故图中逼近，长度支撑只略扩张。将卷积所得函数乘 $e^{-y}$ 换到 08 联络稿的能量坐标。它有普通 $L^2$ 一阶导数。由该稿
$\|\sqrt A h\|\le\sqrt{P(t)[h]}+|t|\|h\|$，它还在 $L^2(dy;\mathcal V)$。反过来这两份图控制联络能量。用 $\mathbf1_{A\le n_0}$ 后再作角 Hilbert 空间的有限维投影（在这一谱带内），由上述两份范数收敛即可。固定带内换回长度坐标保留收敛。因而 (4) 给
$$
             \mathsf S(z)v=0\quad\Longleftrightarrow\quad
       w_v\text{ 消去所有正长度紧带内的质量型域向量}.                  \tag{5}
$$
此步不要求自旋为零。

## 两种翻号

假定左边成立且 $v\in\mathcal E_0$。可按内部实结构取实、虚部，再分翻号。两种操作都保持 (5)，质量增长仍以 (3) 上盖。下文以 $w$ 表其中一份实向量。由[点源 (1)](source.md)，任何支在半径 $r$ 菱形内的实涂抹 $W(f)=\widehat f(a,b,k)w$ 都逐纤维属于 $V_{16r}$。令 $f$ 是半径一内关于空间第一轴反射为偶的实光滑概率窗，$f_r(p)=r^{-3} f(p/r)$。于是
$$
 \begin{split}
       \|W(f_r)\|&\le C r^{-1/2-\sigma},\\
       \|\partial_v W(f_r)\|&\le C r^{-3/2-\sigma}.
 \end{split}                                                        \tag{6}
$$
此处范数是直积分范数，$\partial_v$ 对源点求导，真空波乘 $ib$。在固定质量 $M$ 时，$b,k$ 两变量换元到 $rb,rk$，无导数时对 $\widehat f$ 的平方积分至多 $C_N r^{-1}(1+rM)^{-N}$，乘 $ib$ 多付 $r^{-2}$。第一项可在 $rM\to0$ 一致使用，因为指数衰减上盖中的横向积分宽度至多为常数乘 $\sqrt{rb}$。按 (3) 求和即可。

若翻号偶，$W(f_r)$ 在正质量空间，逐纤维与真空正交。用 [08 偶投影 (5)][even] 得某 $p>1$ 使
$$
             \|e^{-D}W(f_r)\|\le C r^p\|W(f_r)\|\to0.
$$
但左端波强趋 $e^{-D}w$，故 $w=0$。这只用了 $\sigma<1/2$。

若翻号奇，令 $P_-$ 是空间 $x$ 反射奇投影。取 $z_r=P_-\partial_v W(f_r)$，保留 $V_{16r}$。由 [08 磁偶极 (1)][dipole]，$e^{-D}z_r$ 到逐纤维实直线 $\mathbb R\,e^{-D}\partial_x\Phi_X$ 的距离在直积分上至多
$$
      C_\epsilon r^{1+\gamma+d_*-\epsilon}
                    r^{-3/2-\sigma}
         =C_\epsilon r^{\gamma+\delta-\epsilon-\sigma}\to0.           \tag{7}
$$
这里才用[最小磁权 (1)](weight.md)的逐条下盖，取 $0<\epsilon<\gamma+\delta-\sigma$。可以用最佳实投影，因此系数可测。由普通谱支配左端强趋 $P_-e^{-D}(ibw)$，逐纤维直线的实直积分是闭的。

按 [08 两光轴分离 (4)][record]，在固定 $M,k$ 处，第一轴反射交换 $a,b$，作用一个不依赖 $b$ 的内部酉矩阵 $\mathcal T$。两侧撤去阻尼后有 $b w-a\mathcal T w=c'(X)(b-a)\Phi_X$，其中固定的 $\sqrt2$ 已计入系数。因 $a=(M^2+k^2)/(2b)$，在任一正 $b$ 段两个系数独立，逐个质量带即得 $w=c'(X)\Phi_X$。合并实、虚部且恢复 $w_v$。$c\in L^2(\pi)$ 来自 (3) 和固定充分大 $L_0$ 下 $\|\mathbf1_{M\le L_0}\Phi_X\|\gtrsim1$ 一致于切线。最后的下盖也可直接积分磁谱的 $e^{-M}$，其总量固定正且大端一致快降。

## 确定中心因子

按 02 [中心变换 (1)][center]，在磁腿中 $X=\sigma_xY$，$d\pi\,d\rho_X$ 对应 $c_\delta e^{2\delta x}dx\,d\omega(Y)$。在 $dx$ 的平凡化下，$c(X)\Phi_X$ 为
$\sqrt{c_\delta}e^{\delta x} c(\sigma_xY)$。和 $e^{-izx}v$ 比较，$c(\sigma_xY)$ 必为 $e^{\lambda x}$ 乘一份 $Y$ 函数。将 $x$ 平移任意固定 $s$ 后作比对，再回到联合测度。因几乎处处纤维磁质量测度非零，得到 (1) 中的 $\pi$ 几乎处处等式。反向若 $w_v=c(X)\Phi_X$，则用[磁长度支撑 (2)][length]的余弦窗 $H(lM)\Phi_X$，$H(0)=1$，$H$ 为紧支实偶光滑函数的 Fourier 变换。这些列支在 $\Lambda\le C l$，乘 $c(X)$ 后按质量反对偶收敛到 $w_v$，由 (5) 即得所需零点。最后用[中心方向 (2)](weight.md#中心方向)，常数标签的确给出 $\mathbf e$，证明 (2)。

**剩余问题。** 压缩到静止自旋零的输入上，所证是核的维数。全一系数在 t16w [对照算子 (4)–(6)][column]要求的是相应列落在值域闭包中。仍需处理非零静止自旋、近核向量与伴随值域。

[column]: ../../20261211-conformal-locality/midpoint/column.md
[connection]: ../../20261211-ising-c4-08-even-spectrum/ward/connection.md
[center]: ../../20261211-ising-c4-02-entropy/front/boundary.md
[even]: ../../20261211-ising-c4-08-even-spectrum/screen.md
[dipole]: ../../20261211-ising-c4-08-even-spectrum/screen/dipole.md
[record]: ../../20261211-ising-c4-08-even-spectrum/screen/record.md
[length]: ../../20261211-conformal-locality/light/scalar.md
