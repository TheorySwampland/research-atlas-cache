# 一枚缩窄长度窗控制快速振荡

ising-c4-02，Lacia。本页为 Hilbert 空间引理。只用 [磁标量稿 (5)–(6)](../scalar.md#支撑)，不要求 $K_*<\infty$，也不要求实际场的单条尺度律。

## 引理

写 $S_s F(R)=s^{-1/2}F(R/s)$，源空间取 $L^2((0,\infty),dR)$。在目标 Hilbert 空间 $\mathcal K$ 中设 $\Lambda\ge0$ 自伴，$V_s$ 是强连续伸缩酉群，$L$ 是源到目标的等距嵌入，满足
$$
  \mathbf1_{(s,\infty)}(\Lambda)L\mathbf1_{(0,s]}=0,\qquad
  V_s L=L S_s,\qquad V_s\Lambda V_s^{-1}=\Lambda/s .
$$
定义单位输入及损失
$$
  v_N(R)=\sqrt{2N}\,\mathbf1_{R>1} R^{-1/2-N},\qquad
  \ell_N=\|\mathbf1_{[0,1]}(\Lambda)Lv_N\|,\qquad N>0 .
$$
则对每个 $N$ 有一个收缩算子 $T_N$ 同时交织长度和伸缩，且
$$
\begin{gathered}
 \chi(\Lambda)T_N=T_N\chi(R),\qquad V_s T_N=T_N S_s,\qquad
 T_N^*T_N=(1-\ell_N^2)I,\\
                 \|(L-T_N)v_N\|=\ell_N .                           \tag{1}
\end{gathered}
$$
这里 $\chi$ 为任意有界 Borel 函数。

若 $N\to\infty$ 沿任意一列满足 $\ell_N\to0$，则对任意 $f_N\to f$ 于源空间，任意实数 $c_N$ 满足 $0<c_-\le |c_N|\le c_+<\infty$，均有
$$
       \boxed{\displaystyle
       \|(L-T_N)[e^{i c_N N R^2} f_N(R)]\|\to0.}                    \tag{2}
$$
同一个 $T_N$ 可用于所有这样的振荡和所有伸缩参数。

## 由右端指数尾构造交织算子

记 $P_a=\mathbf1_{(a,\infty)}(\Lambda)$，$\eta=P_1 L v_N$。当 $a\ge1$ 时，
$$
       P_a\eta=P_aLv_N
            =a^{-N} P_a L S_a v_N=a^{-N}V_a\eta .                  \tag{3}
$$
第二步因为 $v_N-a^{-N}S_a v_N$ 支在 $(0,a]$。所以 $\eta$ 的长度谱测度恰为
$(1-\ell_N^2)|v_N(R)|^2dR$。在源的 $(1,\infty)$ 子空间上令
$T_N(\chi v_N)=\chi(\Lambda)\eta$，由该谱测度等式延拓。按 (3)，对所有 $a\ge1$ 该算子与 $S_a,V_a$ 交织，先在 $\chi v_N$ 上检查再稠密即可。若 $f$ 支在 $(r,\infty)$，取 $a>1/r$，定义 $T_N f=V_a^{-1}T_N S_a f$。两个允许的 $a$ 可按比值比较，故定义一致。再稠密延拓至全空间得 (1)。这包括 $\Lambda$ 有零点原子的情形。

## 共同载波的比较

用 $x=\log R$ 和 $f(R)\mapsto e^{x/2} f(e^x)$，取 Fourier 核 $e^{-i\xi x}$。$S_s$ 变成对数平移。由 (1) 第一行和 $L$ 的伸缩交织，对任意源向量 $u$，
$$
      \|(L-T_N)u\|\le
       \left\|\frac{\widehat u}{\widehat v_N}\right\|_\infty\ell_N,
      \qquad \widehat v_N(\xi)=\frac{\sqrt{2N}}{N+i\xi}.              \tag{4}
$$
若比值无界不作断言。对有界比值，这是直接对源、目标两边的伸缩酉群作同一个有界谱函数演算。也可用 $(L-T_N)^*(L-T_N)$ 在此坐标中为非负 Fourier 乘法。

先取 $f$ 光滑紧支于正半轴。令 $u=e^{ic_N N R^2}f(R)$。变换后
$$
     \widehat u(\xi)=
       \int_{\mathbb R} e^{i(c_N N e^{2x}-\xi x)} e^{x/2} f(e^x)\,dx.
$$
在振幅的一个固定紧支区间内，相位二阶导数绝对值至少是 $N$ 的固定正倍数且符号不变。故一阶导数绝对值小于 $\sqrt N$ 的部分长 $O_f(N^{-1/2})$，余下至多两个区间分部积分一次，利用相位一阶导数的单调性，仍为 $O_f(N^{-1/2})$。若 $|\xi|>C_f N$，一阶导数绝对值至少 $|\xi|/2$，一次分部积分改给 $O_f(1/|\xi|)$。这些上盖使 (4) 的比值对 $N\ge1$ 一致有界。最后用 $2$ 的算子范数上界先换 $f_N$ 为 $f$，再用光滑紧支逼近即得 (2)。
