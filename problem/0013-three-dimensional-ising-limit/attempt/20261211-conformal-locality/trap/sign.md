# 磁相位的带号和式与真实低本征波

Lacia。沿用[半周期相位 (1)–(3)](phase.md)的题定模型、磁二点正权 $\pi$ 及候选输入。另用 02 [参考磁波与长度支撑 (2)–(6)][scalar]、[热圆盘 (1)][disk]和 [03 递推 (1)][iterate] 加本端[低谱紧性 (1)](../marginal/bottom.md)。记 $T=(M^2+\Lambda^2)/2$ 在正质量磁奇部分作用，$\Phi$ 是单磁点，$\nu$ 是其 $T$ 谱，$0<\delta=d-1/2<1/4$。直接使用 $\pi$ 时，纤维一般不等幂。先只在直积分上读相位。

## 结论

定义连续权
$$
       k_\delta(\lambda)=
       \frac{\Gamma((\lambda-\delta)/2)
                  \sin^2(\pi(\lambda-\delta)/2)}
            {\Gamma(1+(\lambda+\delta)/2)} ,
                 \qquad k_\delta(\delta)=0 .
$$
则
$$
       \boxed{\qquad\int_0^\infty k_\delta(\lambda)\,d\nu(\lambda)=0 .
                   \qquad}                                        \tag{1}
$$
在 $[0,\delta)$ 权严格负。其余半轴上非负，零点恰为 $\delta+2n$，$n\ge0$。有以下二择一。

* $\pi$ 的支撑中每条切线均以 $d$ 作整场伸缩。此时 $\nu$ 的 Laplace 变换是 $g(0)(\sinh t)^{-\delta}$。
* $\pi$ 正质量的一组切线上，存在归一化的实际内部本征波 $v$，使
$$
   \boxed{\qquad
     T_Xv=\lambda v,\qquad 0<\lambda<\delta,\qquad
                        \langle\Phi_X,v\rangle\ne0 .
              \qquad}                                              \tag{2}
$$
各自用本切线磁点。投影 $\mathbf1_{T_X\le\delta}$ 在全部实际切线上秩一致有界。(2) 不声称给定的每枚非固定切线都如此。特别无固定点的任一极小集必含这种有接触的真本征波。02 已给出[两通道反测](../../20261211-ising-c4-02-entropy/glancing/two.md)，用来检验只靠相位、速度和低秩的做法。

## 和式

把半周期式 (2) 乘 $e^{i\pi\delta/2}(\sin u)^\delta$，在 $(0,\pi)$ 积分取虚部。端点的合法性如下。由 $f(t)=O(t^{-\delta})$ 有 $\nu([0,R])\le C(1+R)^\delta$。两端宽度 $h$ 的光滑二幂段上，窗的 Fourier 变换不超过 $C_N h^{1+\delta}(1+h\lambda)^{-N}$，对 $\nu$ 的一次范数 $O(h)$。因此可送到端点，且先测频率再取极限给绝对收敛。由 Euler 积分，
$$
   \int_0^\pi (\sin u)^\delta e^{i\lambda u}du
       =\frac{\pi\Gamma(1+\delta)e^{i\pi\lambda/2}}
                   {2^\delta\Gamma(1+(\delta+\lambda)/2)
                                 \Gamma(1+(\delta-\lambda)/2)} .
$$
例如平移半程，以 $x=\tan(u-\pi/2)$ 写成
$(1+ix)^{-1-(\delta-\lambda)/2}(1-ix)^{-1-(\delta+\lambda)/2}$ 的实线积分，在两指数均大于 $1/2$ 时用两个 Laplace 核的 Parseval，再按整函数延拓。取相位虚部及反射式即得 (1)。

## 若磁点不读到低谱

若 $\nu([0,\delta))=0$，由 (1) 可写
$$
            f(t)=e^{-\delta t}\sum_{n\ge0}a_n e^{-2nt},
                   \qquad a_n\ge0,\quad
                   \sum_{n\le N}a_n\lesssim(1+N)^\delta .
$$
则 $(1-p)^\delta\sum a_np^n$ 在单位盘全纯，除 $p=1$ 外边值实。确实 $p=e^{-2iu}$，$(1-p)^\delta=(2\sin u)^\delta e^{i\delta(\pi/2-u)}$，用半周期式及局部解析性。该函数的 Taylor 系数为实且 $O((1+n)^\delta)$，因为 $(1-p)^\delta$ 的系数绝对可和。边界虚部为支在一点的奇分布，Fourier 系数增长严格低于一次，故为零。由正频率只有常数留存。核对 $t\downarrow0$ 的常数得
$$
           f(t)=g(0)(\sinh t)^{-\delta},\qquad
                        g'(0)=-\delta g(0)/6 .                      \tag{3}
$$

## 一次压力

写 $U_a=e^{-aM^2}\Phi$，$a>0$，$U_a^0$ 为参考 Hankel 表示中的同一波，长度乘子记 $R$。$L$ 为参考长度空间到物理内部空间的等距，$LU_a^0=U_a$。由半周期稿 (6) 在零势处的导数，
$$
     g'(0)=-\tfrac12\int_0^1
            \langle\Lambda U_{v/2},\Lambda U_{(1-v)/2}\rangle\,dv .
$$
可先对有限井用 Duhamel，再以 (5) 控端点及全纯收敛过极限。参考式中被积函数为 $2\delta v(1-v)g(0)$。以 $U=\int_0^\infty e^{-a}U_a\,da$ 表磁预解波，则
$$
  \boxed{\qquad
     \|R U^0\|^2-\|\Lambda U\|^2
           =2^{2-\delta}\Gamma(3-\delta)
                           \big(g'(0)+\delta g(0)/6\big)\ge0 .
             \qquad}                                               \tag{4}
$$
事实上将两份平方写成 $a,b$ 积分，在 $r=a+b,\ v=a/r$ 处，长度的双线性配对由正权伸缩比上段的配对多因子 $(2r)^{1-\delta}$，再乘 $r e^{-r}dr$。非负由参考支撑。

为明确严格性，对每个 $l>0$，支撑使
$$
       \|\mathbf1_{\Lambda>l}L U^0\|^2
                    \le\|\mathbf1_{R>l} U^0\|^2 .
$$
若 (4) 为零，几乎处处取等，故 $L\mathbf1_{R>l}U^0=\mathbf1_{\Lambda>l}L U^0$，由右连续对全部 $l$ 成立。$U^0$ 是正 Gaussian 混合，在开长度轴几乎处处非零。于是 $L$ 交织全部长度谱。特别对有理 $t>0$ 有
$$
              Q U_t=4t(\delta-tH)U_t
$$
逐切线几乎处处成立，由连续性补至全部正时间。以磁点配对给 $t n_X'(t)=-\delta n_X(t)$，磁点消去 $QU_t$ 可由 02 [热圆盘末节][disk]的同一短带证明。真长度侧热曲线恒为一固定方向乘标量和参考高斯，即 $t^\delta e^{Q/(4t)}U_t$ 在各有限长度带为常向量。由热圆盘等号得整场伸缩固定，支撑用闭性。反之固定律的参考热波直接给 (3)，如将参考磁质量的热半群代入
$$
       e^{-tT}\Phi=(\cosh t)^{-\delta} U_{(\tanh t)/2}
$$
可用热方程及 $t\downarrow0$ 的图对偶初值核对。

若支撑未固定，(4) 严格，故 $\nu([0,\delta))>0$。谱积分可先取 $\Phi$ 的质量热正则，再用一致质量一阶图对偶估计，由 $H\le2T$ 得有限带上的强收敛。可测性由强预解传递，故必有正 $\pi$ 测度的纤维满足 (2)。最后用低谱紧性去掉连续谱及零频率。

[scalar]: ../../20261211-ising-c4-02-entropy/scalar.md
[disk]: ../../20261211-ising-c4-02-entropy/glancing/disk.md
[iterate]: ../../20261211-ising-c4-03-even-channel/cone/iterate.md
