# 沿尺度流搬回的高频中心以总变差收敛

Lacia，ising-c4-07。取[本端轨道归约](../orbit/average.md)允许的伸缩不变正 Radon 测度 $\pi$，$0<\int B\,d\pi<\infty$，总量可无穷。只用[迹列中心](../orbit/center.md)、[整锥标准部分](../orbit/entropy.md)、[高频稿 (1)–(8)](../metric/front.md)及其候选前提。本文先证单迹列。全篇允许 $K_*=\infty$，也允许迹列在整未来锥的标准投影 $E$ 上投影为零。坐标、标架、相位均按高频稿，内积右线性。

## 结论

令 $A_0=(\pi_{\rm c}/6)\int B\,d\pi$。把 $J_\ell$ 和 $u_\ell$ 都除以 $\sqrt{A_0}$，记归一化质量标签为 $v$、长度传递为 $u$，$\|v\|=1$，$m(z)=u(1/2-iz)$。长度表示的角空间记为 $\mathcal N$，质量表示的静止标签空间记为 $\mathcal V$。记 $A,C$ 为[角联络稿 (1)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)的角能量及联络型，$\mathcal V_A=\operatorname{Dom}\sqrt A$。中心为实际切线紧空间 $\mathcal K$，对流 $\sigma_t$ 令 $f_t=f\circ\sigma_t$。物理中心乘法 $B_f$ 在质量和正长度表示分别为
$$
       B_f(M)=\alpha(f_{\log M}),\qquad
       B_f(\lambda)=\beta(f_{-\log\lambda}).
$$
$\alpha$、$\beta$ 为两标签空间上的谱表示。$E$ 及 $L=D_+-D_{\rm g}$ 按[标准部分](../orbit/entropy.md#整锥内的标准部分)在静止标签上读，$L$ 只定义在 $E\mathcal V$ 上。$h(z)=z^{iL}Ev$，取辐角在 $[0,\pi_{\rm c}]$ 内。

对任意 $z,w$ 在开上半平面，
$$
 \boxed{\begin{aligned}
   \lim_{N\to\infty}\ \sup_{\|f\|_\infty\le1}
       \big|\,\langle m(Nz),\beta(f_{-\log N})m(Nw)\rangle
                   -\langle h(z),\alpha(f)h(w)\rangle\,\big|&=0,\\
            \|\sqrt A\,m(Nz)\|^2 &=o(N).
 \end{aligned}}                                                     \tag{1}
$$
上确界取任意有界 Borel 函数，以普通上确界计。收敛对参数在开半平面的紧集上一致。特别在 $z=w=i$ 时，沿 $\sigma_{-\log N}$ 搬回的真实角中心测度趋向 $e^{-\pi_{\rm c} L/2}Ev$ 的中心测度。若 $Ev=0$，这个极限就是零。

由同一计算还得到联络型的极限。对沿流光滑的 $f\in C(\mathcal K)$，令 $B_N=\beta(f_{-\log N})$，则
$$
 \boxed{\qquad
      C(B_N^*m(Nz),m(Nw))
                \longrightarrow -\langle h(z),\alpha(f)Lh(w)\rangle .
       \qquad}                                                       \tag{2}
$$
这种收敛只在型配对中使用，无需假设 $C$ 有自伴实现。

## 中心与标准部分

质量表示中 $B_f$ 与平移、Lorentz 群对易，在适配标架上只依赖 $M$。几何伸缩将 $M$ 换成 $e^t M$，并将 $B_f$ 共轭为 $B_{f_t}$，正长度则换成 $e^{-t}\lambda$。对 $\alpha$ 与 $\beta$ 可按[角中心的构造](../orbit/center.md#中心在角空间上的作用)选一份代表，先取可数稠密连续测试，再按谱测度延拓。$E$ 约化 $\alpha$。在 $E\mathcal V$ 上，令 $W_t=e^{itL}$，则
$$
      W_t^*\alpha(f) W_t=\alpha(f_t).                              \tag{3}
$$
这由[标准部分 (6)](../orbit/entropy.md#整锥内的标准部分)按质量取出，先取每个固定 $t$ 和连续 $f$，把质量变量的平移吸收到测试。上述代表约定对 $\pi$ 奇异的角测度也可使用。

说明高频稿的概率前提。若 $\pi$ 无限，改用[无穷测度截锥稿](../../20261211-ising-c4-02-entropy/balance/cone.md#无穷质量的直积分)的标准实空间和可测有向并。此处只用类时谱、锥图和单迹波。$E$ 是未来锥图第一块的开区间谱投影，$N=1-E$ 对应的多值部分按实空间证明约化平移、Lorentz 群、中心及几何伸缩。锥图中有一切未来锥支撑的实迹窗和其真空波，先乘有限中心截断再去掉，所需平方范数由 $A_0<\infty$ 和 $dM$ 下的多项式谱权给出。因而[高频稿 (4)](../metric/front.md#标准部分上的指数矩)的单插入几何伸缩延拓、标准部分投影和闭图论证仍适用。特别
$$
   \|e^{-\pi_{\rm c}L}Ev\|=\|Ev\|,\qquad
          J_+e^{-\pi_{\rm c}L}Ev=-Ev                               \tag{4}
$$
用实迹标签的整体相位。这里 $J_+$ 由模共轭按实外波取出。其余[高频稿 (5)–(8)](../metric/front.md#截锥酉的参数平均)只用图的有界函数演算、内部几何及 $J_\ell$ 这一份有界列。没有把常值真空或无迹应力列当作整体平方可积向量。

## 先保留中心测量，再取窄长度窗

先令 $f$ 在连续函数单位球中任取，另有共同上盖 $\|\dot f\|_\infty\le C_0$。记 $X_N(\gamma,F)$ 为[高频稿](../metric/front.md#截锥酉的参数平均)取 $v$ 的内部波，
$$
 X_N(\gamma,F)=e^{-i\gamma\Lambda^2/N}\,
       v\,e^{-iN M^2/(4\gamma)}(2\gamma)^{-1/2}F(M/(2\gamma)).
$$
对 $F,G$ 为固定光滑正紧段长度窗，在正象限按任意固定 $L^1$ 测试有
$$
 \begin{split}
 &\langle X_N(\gamma,F),B_f X_N(\delta,G)\rangle\\
 &\qquad-\int_0^\infty\overline{F(r)}G(r)
          \langle Ev,\alpha(f_{\log(2\gamma r)})
                               W_{\log(\delta/\gamma)}Ev\rangle\,dr
                   \ \longrightarrow\ 0                            \tag{5}
 \end{split}
$$
且误差对 $f$ 一致。确实在[高频稿 (5)](../metric/front.md#截锥酉的参数平均)中先对第二槽固定外波用强收敛，第一槽乘以 $B_f^*$ 的代价至多一。$B_f$ 与质量、真长度及推进对易，故积分左侧得到所写中心乘子，右侧在第一槽的质量为 $2\gamma r$。外变量 $b=2\gamma$、$e^t=\delta/\gamma$，横向高斯因子与 $f$ 无关，在每个紧参数段按原稿除去即可。紧矩形内先用外波张量测试，再用两边关于 $f$ 的统一上盖得 $L^1$ 稠密延拓。此步不用 $E$ 与真长度对易。

另一边在两独立参数上分别涂抹，应用[高频稿 (7)–(8)](../metric/front.md#两次去掉二次相位)。因 $U_N^{-1}B_f U_N=B_{f_{-\log N}}$，(5) 左侧首项可换成
$$
  \int_0^\infty\overline{F(r)}G(r)
    \langle m(2Nr^2\gamma),
          \beta(f_{-\log(Nr)}) m(2Nr^2\delta)\rangle\,dr .           \tag{6}
$$
在固定 $L^1$ 测试下误差仍对 $f$ 一致。先用分离测试，此时两槽各自的向量误差按 $B_f$ 的算子范数控制，零长度部分趋零。再用有界性去掉分离条件。

取 $\|F\|_2=1$，$G=F$，支在 $|r-1|<\epsilon$。两中心测试中的 $r$ 换为一，费用 $O(C_0\epsilon)$。在 (6) 以 $r^2\gamma,r^2\delta$ 作新变量，固定参数测试和 Jacobian 的 $L^1$ 变化为 $o(1)$ 于 $\epsilon\downarrow0$，一致于 $N,f$，因平移伸缩在一次范数上连续。先送 $N\to\infty$ 再送 $\epsilon\downarrow0$，改记 $x=2\gamma,y=2\delta$，用 (3) 即得
$$
   \langle m(Nx),\beta(f_{-\log N})m(Ny)\rangle
                  -\langle h(x),\alpha(f)h(y)\rangle
                   \ \longrightarrow\ 0
$$
在正象限弱星，且对所述 $f$ 一致。缩窗只让长度坐标接近一，两个实频率仍独立。

对任意随 $N$ 变化的这一类 $f$，上式在全轴的两变量都是有界反全纯、全纯核的边界，第二项用 (4) 即可。任取全轴弱星聚点，泊松积分保持反全纯、全纯性。聚点在正象限为零，先对一变量取正半轴测试，再用两次单变量有界全纯唯一性，知聚点处处为零。对内点用两份泊松核即得 (1) 第一行，暂限上述 $f$。紧集一致性由有界性和 Cauchy 估计得出。


## 角能量的小量

记 $a_N(z)=m(Nz)$，$t=1-iNz$。由[迹列递推 (1)](../orbit/center.md#命题)，
$$
 \begin{aligned}
    (A/t+2iC)a_N(z)&=b_N(z),\\
     b_N(z)&=t\big(a_N(z)-a_N(z+2i/N)\big)
                       +\frac{9}{4t}a_N(z+2i/N)\\
                 &=-2z\,a_N'(z)+O(N^{-1})
                                      \quad\text{于 }\mathcal N.    \tag{7}
 \end{aligned}
$$
首行在 $\mathcal V_A^*$ 中读。末行由有界全纯性，固定在上半平面任意紧集。与 $a_N(z)$ 配对取实部，$2iC$ 项消失，故
$$
     \operatorname{Re}(1/t)\|\sqrt A\,a_N(z)\|^2
        =-2\operatorname{Re}\langle a_N(z),z a_N'(z)\rangle+O(N^{-1})
                   \longrightarrow
              -2\operatorname{Re}\langle h(z),iLh(z)\rangle=0 .
$$
微分极限只用无中心测试 $f=1$ 的两变量高频核以及 Cauchy 公式。$h(z)\in\operatorname{Dom}L$ 由 (4) 和开带内的谱指数阻尼。$\operatorname{Re}(1/t)$ 在任意上述紧集可比于 $N^{-1}$，得 (1) 第二行。上盖 $O(N)$ 已足够下一节的总变差收敛，小量还会在 (2) 使用。

## 去掉中心光滑度

设 $f$ 沿流光滑，先取实。由[中心型关系 (5)](../orbit/center.md#中心在角空间上的作用)，写 $B=\beta(f)$、$D=\beta(\dot f)$，则
$$
   [C,B]=-iD,\qquad \tfrac12[B,[A,B]]=D^2 .
$$
两式在 $\mathcal V_A$ 上成立。因此
$$
         \|\sqrt A\,B a\|
           \le C_1\big(\|f\|_\infty\|\sqrt A\,a\|
                               +\|\dot f\|_\infty\|a\|\big).          \tag{8}
$$
确实由二重交换子可得
$\|\sqrt A\,B a\|^2=\operatorname{Re} A(a,B^2a)+\|Da\|^2$。
对非零 $f$ 再加上测试 $(4\|f\|_\infty^2-f^2)^{1/2}$ 的相同等式，两平方乘子之和为常数，两导数的上盖均由 $\|\dot f\|_\infty$ 控制。复测试分两份使用 (8)。

将 (7) 以 $z=w$ 代入并在左槽用 $B^*a_N(z)$ 配对，得
$$
  |C(B^*a_N(z),a_N(w))|
           \le C_2\big(\|f\|_\infty
                                +N^{-1/2}\|\dot f\|_\infty\big)
$$
由 (8) 和两角能量上盖即可。以共轭交换两槽得 $C(a_N(z),B a_N(w))$ 的同一上盖。相减用 $[C,B]=-iD$，得
$$
  |\langle a_N(z),\beta(\dot f)a_N(w)\rangle|
           \le C_3\big(\|f\|_\infty
                                +N^{-1/2}\|\dot f\|_\infty\big).     \tag{9}
$$
常数在固定的 $z,w$ 紧集一致。上式没有把 $C$ 当作作用在角空间底范数中的算子。

以 $\int_0^h f_t\,dt$ 代入 (9)，得
$$
    |\langle a_N(z),\beta(f_h-f)a_N(w)\rangle|
              \le C_3\big(|h|+2N^{-1/2}\big)\|f\|_\infty .         \tag{10}
$$
沿流光滑函数在 $C(\mathcal K)$ 一致稠密，故 (10) 对连续 $f$ 成立，可同时将 $f$ 换为 $f_{-\log N}$。另一侧由 (3)，同样的差至多 $C_4|h|\|f\|_\infty$，因 $h(z)$ 和 $h(w)$ 在 $L$ 的算子域中。这里的 $h$ 作实位移时与带复参数的向量函数 $h(z)$ 分读。

用支在 $(-\epsilon,\epsilon)$ 的固定光滑概率核沿流卷积 $f$，新函数的导数有共同上盖 $C/\epsilon$。由 (10) 和另一侧的差估计，先令 $N\to\infty$，再令 $\epsilon\downarrow0$，即得 (1) 第一行对整个连续函数单位球的一致性。两端是紧度量空间上的有限复测度，它们之差的总变差范数可用连续函数单位球取得上确界，故也给 Borel 函数的结论。

最后在 (7) 对 $w$ 使用左槽 $B_N^* a_N(z)$。由 (1) 第二行和 (8)，除以 $1-iNw$ 后的 $A$ 项为 $o(1)$，另一边按 (1) 第一行作 Cauchy 微分，得到 $-2\langle h(z),\alpha(f)iLh(w)\rangle$。除以 $2i$ 即得 (2)。这里对 $f$ 的导数只须有固定上盖。

## 范围

(1) 第一行控制中心测度，尚未证明任何实边界对角值逐点收敛，也没有给 $\|Ev\|=1$。在 $z=w=i$，极限质量为 $\|e^{-\pi_{\rm c}L/2}Ev\|^2$，与 $\|Ev\|^2$ 之间仍有模剩余谱的贡献。上面的紧集估计常数可随距实边界的距离发散。
