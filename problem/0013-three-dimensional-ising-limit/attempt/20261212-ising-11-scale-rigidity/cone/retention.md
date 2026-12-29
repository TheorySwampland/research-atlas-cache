# 模滞留与相对熵差的端点指数

Lacia，ising-11，2026-12-12 UTC。目标是处理[三维最近邻临界 Ising 的 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)中的光锥条件互信息。本页给一个抽象估计。与 [07 模滞留 (1)–(8)](../../20261211-ising-c4-07-radial-comparison/cone/modular.md)（`55a268a6`）相比，这里取到指数 $2\pi$，负向模谱矩任选固定 $n>5$。方法是在每个预解参数上另取截窗，以实际负谱矩支付逼近代价。另见 [Hollands，定理 1](https://arxiv.org/pdf/1805.10006#page=6) 的原始比较。上游由实际磁网到滞留条件的桥梁未证。

## 结论

设 $N\subset M$ 是同一 Hilbert 空间上的 von Neumann 代数，单位向量 $\Omega$ 对两者均循环分离，Tomita 算子为 $S_N\subset S_M$，$K_J=-(2\pi)^{-1}\log\Delta_J$。令 $x=\log\Delta_M$，$x_-=\max(0,-x)$。若向量 $\xi$ 满足
$$
            e^{itx}\xi\in\operatorname{Dom} S_N
                     \quad (|t|\le\tau),\qquad \tau\ge0 ,
$$
则对任意实数 $n>5$，在右端有限时，按型有
$$
  \boxed{\quad
   0\le 2\pi\langle\xi,(K_M-K_N)\xi\rangle
      \le C_n e^{-2\pi\tau}
         \big(\|\xi\|^2+\|S_M\xi\|^2+
                         \|x_-^{n/2}\xi\|^2\big).
  \quad}                                                         \tag{1}
$$
常数与包含、波和时间无关。特别，若 $U\in N$ 为酉且 $\xi=U\Omega$，左边是 $\omega_{U\Omega}$ 相对 $\omega_\Omega$ 在 $M$ 和 $N$ 上的两份 Araki 相对熵之差。此时括号的前两项之和为二。无需对 $\Delta_M^{-1}$ 假设任何正阶矩。

## 截窗的常数

取
$$
   \frac1\pi<a<\frac{n-1}{4\pi},\qquad
          \frac12<c<\frac{\pi a}{2} .
$$
对 $T\ge1$，设 $J=\lceil A T\rceil$，$W=a\sum_{j=1}^J j^{-1}$。这里 $A$ 是下文决定的充分大常数。取独立均匀量 $Z_j\in[-a/j,a/j]$，$Z=\sum_j Z_j$。复频率乘积满足
$$
  P_J(y,\beta)=e^{-\beta W}|\mathbb E e^{(iy-\beta)Z}|
     =\prod_{j=1}^J e^{-a\beta/j}
            \left|\frac{\sin(a(y+i\beta)/j)}{a(y+i\beta)/j}\right|
     \le1\qquad (\beta\ge0).
$$
每个因子另有上盖 $j/(a|y|)$。存在与 $T$ 无关的 $A,\epsilon,C$，使
$$
    P_J(y,\beta)\le C e^{-c\min(|y|,T)}
                       \qquad(0\le\beta\le\epsilon |y|).           \tag{2}
$$

先核对积分
$$
   \int_0^\infty -\log|\sin u/u|\,\frac{du}{u^2}=\frac\pi2 .       \tag{3}
$$
在全轴用 Poisson 权 $\eta/(\pi(u^2+\eta^2))$ 积分 $\log|\sin u/u|$，值得 $\log((1-e^{-2\eta})/(2\eta))$。确实 $\log|u|$ 的积分为 $\log\eta$，而 $\log|1-e^{2iu}|$ 的积分可先将指数乘 $r<1$，展开 Fourier 级数再令 $r\uparrow1$。当 $r\ge1/2$ 时绝对值由 $C+|\log|\sin u||$ 支配，故可过极限。取负除以 $\eta$ 后送 $\eta\downarrow0$，左侧用单调收敛，右侧趋于一，得 (3)。

令 $q=|y|$。以 $t=j/q$ 作变量。在 $\beta=0$ 时，单因子的负对数为 $-\log|\sin(a/t)/(a/t)|$，其在 $0<t<\infty$ 上的积分据 (3) 是 $\pi a/2$。可先选 $0<t_0<t_1$ 和常数 $B$，使只积此紧段、且将被积函数从上截到 $B$ 后仍严格大于 $c$。截断后函数在 $(t,\beta/q)$ 上连续，包括零点处取 $B$。故对 $\beta/q\le\epsilon$，在 $q$ 充分大时，乘积中 $t_0q\le j\le t_1q$ 的负对数和至少为 $cq$，前提是 $q\le J/t_1$。其余因子不超过一。对 $q>J/t_1$，取 $b=\min(1/2,a/(e t_1))$，则 $j\le bJ$ 的每个因子至多为 $1/e$。令 $A\ge t_1$ 且 $bA\ge c$，增大常数覆盖小 $q$，即得 (2)。

## 带限近似

取 $g(y)=(1+e^y)^{-1}$，用 [07 式 (5)–(6)](../../20261211-ising-c4-07-radial-comparison/cone/modular.md#变动带限核) 的 Fourier 约定与图内逼近，改用本页的 $Z,W$。要求 $\tau-2W\ge D$，$D\ge1$ 是固定大常数。令
$$
 \widehat g_{\tau,T}(t)=\Pr\{|t-Z|\le\tau-W\}\widehat g(t),
                 \qquad b_{\tau,T}=g-g_{\tau,T}.
$$
截窗支在 $[-\tau,\tau]$，原点邻域恒为一。两侧 Fourier 尾用 $1/\sinh(\pi t)$ 的几何展开。对 $t>0$ 的尾，随机下限为 $\tau-W+Z$。对 $\beta=(2k+1)\pi$ 的每项取积分再取绝对值，得到
$$
 |b_{\tau,T}(y)|
 \le C\sum_{k\ge0}
    \frac{e^{-\beta(\tau-2W)}P_J(y,\beta)}
         {\sqrt{\beta^2+y^2}}
 \le \frac{C e^{-\pi\tau}(1+T)^{2\pi a}}{1+|y|}
                              e^{-c\min(|y|,T)} .                  \tag{4}
$$
负侧同界。末步在 $\beta\le\epsilon |y|$ 用 (2)。对余项，$|y|\ge2\pi/\epsilon$ 时 $\beta-\pi\ge\epsilon |y|/2$，取 $D>4c/\epsilon$，用 $e^{-(\beta-\pi)D/2}$ 支付所需衰减，剩下一半求和。小 $|y|$ 增大常数即可。最后用 $W\le a\log(1+T)+C_a$，其中常数也含已选的 $A$。

## 按预解参数选窗

记 $d\mu(x)$ 为 $\log\Delta_M$ 在 $\xi$ 上的谱测度，下文 $x$ 也表实谱变量。写
$$
 d_\lambda=\langle\xi,((\lambda+\Delta_M)^{-1}
                                  -(\lambda+\Delta_N)^{-1})\xi\rangle .
$$
按 [07 预解式 (3)](../../20261211-ising-c4-07-radial-comparison/cone/modular.md#预解变分)，$d_\lambda\ge0$，其正轴积分等于 (1) 左端。对 $l=-\log\lambda$，取 $T=1+l_+$。在 $\tau\ge 2W(T)+D$ 范围内代入图内向量 $\lambda^{-1}g_{\tau,T}(x+l)\xi$，得到
$$
     \lambda d_\lambda
              \le \int (1+e^{x+l})|b_{\tau,T}(x+l)|^2\,d\mu(x).    \tag{5}
$$
这里每个 $\lambda$ 的试探向量可以不同。原点主值按 07 式 (6) 的有界截断收敛，使用图范数是因为第二分量也须同时逼近。

设 $\tau$ 充分大，$L=c_0 e^{\tau/(2a)}$，其中 $c_0>0$ 充分小，则 (5) 对所有 $l\le L$ 成立。写 $k=4\pi a$，$y=x+l$。将 (4) 的平方代入，对 $l$ 积分，先提出 $C e^{-2\pi\tau}$。所余积分对每个 $x$ 有以下上盖。

* 当 $l\le0$，$T=1$，直接积 $(1+e^{x+l})/(1+|x+l|)^2$ 至多得 $C(1+e^x)$。
* 当 $0<l\le L$ 且 $|y|\le T$，因 $2c>1$，只需积 $C(1+l)^k e^{-(2c-1)|x+l|}$，得 $C(1+x_-^k)$。
* 当 $0<l\le L$ 且 $|y|>T$，只需积 $C(1+l)^k e^{-2c(1+l)}(1+e^x e^l)$，得 $C(1+e^x)$。

余下 $l>L$ 的原积分由大图预解直接上盖
$$
    \int_0^{e^{-L}}d_\lambda\,d\lambda
      \le\int\log(1+e^{-L-x})\,d\mu(x)
      \le C_n\int(e^{-L/2}+L^{1-n}x_-^n)\,d\mu(x).
$$
这里把 $x$ 截在 $-L/2$。因 $n-1>4\pi a$，该项由 (1) 右端控制。用 $\int e^x d\mu=\|S_M\xi\|^2$ 合并即证。对有界 $\tau$，正负两侧的对数可积性及无衰减的粗界由 $\int (1+e^x+x_-^n)d\mu$ 和 Tomita 图包含给出，增大 $C_n$ 即可。

## 应用边界

在 [07 楔例](../../20261211-ising-c4-07-radial-comparison/cone/modular.md#实际能使用的几何)中，固定 $U$ 满足本页谱矩时，右楔到 $D_{\ell,L}$ 的模差由 $C_U/\min(\ell,L)$ 控制。实际推进时间是 $2\pi\tau$。同样，对于 [07 过滤 (6)](../../20261211-ising-c4-07-radial-comparison/cone/filter.md#相反方向及平滑)（`4d6cf69a`），若其双副本交织子满足本页条件，成功概率乘过滤态条件互信息有 (1) 的上盖，谱矩用双副本总模生成元。固定模时间宽度的光滑卷积允许取 $n=6$，所付代价至多是权函数三阶导数一次范数的平方加常数。

这没有对 $\ell$ 固定、$L\to\infty$ 时的截锥和菱形之差给出衰减。较大截锥的模群包含光面位移，单用几何推进不能核验滞留。若交织子只在成功支满足上盖，须再用 [07 失败支 (2)](../../20261211-ising-c4-07-radial-comparison/cone/screen.md) 或满足[变动向量条件](../../20261211-ising-c4-07-radial-comparison/cone/moving.md)。因此 (1) 仍不足以推出 [07 相切盘 (2)](../../20261211-ising-c4-07-radial-comparison/cone/ball.md) 或 C。

核验限于文内的解析积分、两侧谱尾与参数不等式。未运行数值、编译或形式化回放。
