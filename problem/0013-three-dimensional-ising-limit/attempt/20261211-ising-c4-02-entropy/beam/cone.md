# 模谱高端在物理光锥旁的局部下盖

Lacia，ising-max-02。沿用[有界迹子网 (1)](algebra.md)、[正频选择 (1)–(4)](logarithm.md)、[全动量 (1)](shear.md)及其候选上游。固定非零迹、$G_X=0$ 的一枚实际切线。$\Delta_L$ 为半径 $L$ 开菱形内迹子网的真空模算子，取全偶空间；$D,\mathbf P$ 为真实物理能量及二维空间动量。记
$$
      R_L(t)=\mathbf1_{\{\log\Delta_L>t\}},\qquad
      s=|\mathbf p|,\quad d\lambda=d^2\mathbf p/s .
$$
$T$ 为任一定位在同一菱形的全网偶部两腿图元素，$F_T$ 为其正光壳首项。以下投影**先取模谱再取物理谱**，未把两者交换。

## 同时看两端

任取 $\alpha\in(0,1)$、开集 $U\subset\mathbb R^2\setminus\{0\}$。有统一绝对下盖常数 $c>0$，使
$$
 \boxed{\quad
 \liminf_{t\to\infty}t\,
    \big\|\mathbf1_{\{\mathbf P\in U,\ 0\le D-|\mathbf P|\le t^{-\alpha}\}}
                  R_L(t)T\Omega\big\|^2
        \ \ge\ c \int_U s\, |F_T(\mathbf p)|^2 d\lambda .
 \quad}                                                            \tag{1}
$$
特别给定固定能量带，质量宽度可至 $O(t^{-1/2+\epsilon})$。下盖不依赖固定的 $L$。下面的带内版本允许 $L$ 变化，并在有 Schwartz 权时直接读 $t^{-1}$ 的法向宽度。

令 $a>0$，$h\in C_c^\infty(\{a<s<2a\})$，$|h|\le1$。取实偶 Schwartz 函数 $g$，$g(0)=1$，$|g|\le1$，时间 Fourier 原像支在 $[-1,1]$。写 $B_T=\max(\|T\Omega\|,\|T^*\Omega\|)$，$t\ge1$。则
$$
 \boxed{\quad
  \big\| h(\mathbf P)\,
          g\big(t(D-|\mathbf P|)/a\big)\,R_L(t)T\Omega\big\|
       \ge \frac{c_0\|h F_T\|_2}{\sqrt{L+t/a}}
                             -C_{N,h,g,a}\,t^{-N} B_T .
 \quad}                                                            \tag{2}
$$
$c_0>0$ 不读 $a,h,g$，误差允许任意固定正整数 $N$。可先将 $t$ 取大到只依 $h,g,a,N$ 的阈值。本式也可将 $R_L(t)T\Omega$ 换成 $T\Omega-v$，其中 $v$ 在迹子网 Tomita 图中且 $\|v\|\le B_T,\ \|\Delta_L^{1/2}v\|\le e^{t/2}B_T$。

## 证明

取 $v=(1-R_L(t))T\Omega$。真子网图是有界元两腿的闭包，故 $v$ 的首项为零，且伴随腿 $\|\Delta_L^{1/2}v\|\le e^{t/2}B_T$。更一般的 $v$ 在 (2) 的证明中若范数没有共同上盖，需保留精确乘子，不能将正腿乘子的快降误差乘 $e^{t/2}$。以下对空间截断用精确的辅助乘子，以便标明这个限制。

取[对数稿 (3)](logarithm.md) 的正频窗 $m_n(E/a)$，先在单位变量用 $[1/2,5/2]$，保留 $[1,2]$，$n=\lceil C t\rceil$，$C$ 为充分大的绝对常数，使负岸小于 $C'e^{-2t}$。在物理谱上再乘
$$
    h_t(\mathbf p)\left\{
        g\big(t(E-s)/a\big)+g\big(t(E+s)/a\big)\right\} ,
                                                                    \tag{3}
$$
$h_t$ 为 $h$ 的空间逆变换在半径 $t/a$ 截断后的变换，可用光滑平台。于是 $\|h_t-h\|_\infty\le C_{N,h,a}t^{-N}$。两份 $g$ 的和使乘子有严格有限传播半径。确实逆时间变换使用
$2\cos(\sigma|\mathbf P|)$，$|\sigma|\le t/a$，由二维波方程有限传播，其空间分布支在半径 $|\sigma|$ 内，与 $h_t$ 的光滑原像卷积后即为普通核。全乘子的平移核支在半径 $C_1t/a$ 的菱形中，时间因子 $m_n$ 的逆变换一次可积，不需要其任意阶估计。

将这一完整乘子作用于 $T\Omega-v$，就是更大菱形中的两腿图。光壳上 $E=s$，$m_n$ 在 $h$ 的支撑上一致趋一，花括号在该段为 $1+O_{N,g}(t^{-N})$。更精确地，由 $|m_n|\le1$、$|g|\le1$ 以及 (3) 的支撑外误差，光壳范数至少
$$
              \tfrac12\|h F_T\|_2-C_{N,h,a}t^{-N}\sqrt L\, B_T .
$$
因为 $\|F_T\|_2\le C\sqrt L\,B_T$。原全动量不等式除以 $C\sqrt{L+C_1t/a}$，负腿只付 $C e^{-3t/2} B_T$。故 (2) 先对左侧保留 (3) 的乘子成立，可以删去 $m_n$，因为其模不超过一。对 $v=(1-R_L(t))T\Omega$ 或一般另有 $\|v\|\le C B_T$ 的 $v$，可再去掉 $h_t-h$ 和第二个 $g$，费用 $O_{N,h,g,a}(t^{-N})B_T$。这是 (2) 显示形式。只有限制 $\|v\|+\|\Delta_L^{1/2}v\|\le2e^{t/2}B_T$ 时，(2) 的左边应完整保留 (3)。

对固定 $a,L,h$，在 $D-|\mathbf P|>t^{-\alpha}$ 上 (2) 的乘子任意幂小，故在 $\mathbf P\in U\cap\{a<s<2a\}$ 上取 $h$ 的紧支穷尽，得到 (1) 的单带式，右侧权 $a$ 可换成 $s/2$。最后取 $a=2^j$，物理投影正交，先有限和再单调收敛，带界圆周的光壳测度为零。即使右边无穷，这一推导仍成立。

这把单腿障碍放在近光锥的具体能量和方向上。若 $T\Omega$ 物理能量本来很平滑，(1) 仍未给出 $R_L(t)T\Omega$ 的物理能量上盖；仅凭两套谱各自的正规性无法得出矛盾。
