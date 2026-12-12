# 角算子与一阶联络强对易时的精确和式

采用[联络型 (1)、(7)](../ward/connection.md)的符号，特别这里 $A$ 已包含对数坐标的 $1/4$。$\lambda=\sqrt\kappa$。若有 $\lambda=0$ 谱，要求它与两个无迹标签的像正交。假设联络型 $C$ 来自自伴算子，且与 $A$ 强对易。仍不要求 $A$ 的谱约化整个内部质量。还使用 [02 和式 (1)](../../20261211-ising-c4-02-entropy/sum.md) 的 $\|\sqrt\kappa Z_1\|^2=\pi D/4$。本页取联合谱坐标
$$
                     c=C,\qquad \eta=\sqrt{A-C^2}.
$$
这里 $A\ge C^2$ 由[联络型 (1)](../ward/connection.md)中的每个有理参数的非负性和联合谱演算成立。

**结论。** 取 $j=2,1$ 对应 $J_t,J_w$。有联合谱上的两份有限正测度 $\tau_j$，集中于 $0\le\eta<1$，满足
$$
 \boxed{\begin{aligned}
    \tau_2(1)&=D-\|d\|^2,\qquad \tau_1(1)=D,\qquad d=u_t(1),\\
    \int(\eta^2-1/4)d\tau_j&=3\int c^2d\tau_j,\\
                 \|d\|^2&=\sum_{j=1,2}\int c^2 d\tau_j .
 \end{aligned}}                                                      \tag{1}
$$
所以 $Cd=0$ 在这一情形自动成立，但整体 $C$ 未必为零。若再假设 $C$ 的谱投影也约化内部质量，或只要求其正、负谱投影在两个标签上分别有恒定的边界范数，则 $d=0$。上游尚未得到此处的强对易条件。

## 移位递推

在 $A,C$ 同时有界的联合谱窗上，[联络型 (7)](../ward/connection.md) 成为
$$
      \big((s+1/2-ic)^2-\eta^2\big)u_j(s)
           =\big((s+1/2)^2-(j-1/2)^2\big)u_j(s+2).                 \tag{2}
$$
定义 $g_1(s)=1,\ g_2(s)=(s-1)/s$。存在一枚向量 $b_j$ 使在任一有界联合谱窗、$\Re s$ 充分大时，
$$
  u_j(s)= g_j(s) F_{\eta,c}(s) b_j,\qquad
  F_{\eta,c}(s)=
       \frac{\Gamma((s+1/2-ic-\eta)/2)\Gamma((s+1/2-ic+\eta)/2)}
                 {\Gamma(s/2)\Gamma((s+1)/2)} .                     \tag{3}
$$
等式按谱乘子理解。确实 Gamma 递推给 (2)。作反向迭代，令 $E$ 是当前窗，$n^{-iC}E u_j(s+2n)$ 的相邻差范数为 $O_E(n^{-2})$，因为 (2) 的正向倍率是 $1+ic/n+O_E(n^{-2})$。极限不依赖 $s$，按全纯有界性给出的导数上盖。用 $F_{\eta,c}(s+2n)=n^{-ic}(1+O_E(1/n))$ 即得 (3)，各谱窗相容且极限有统一范数上盖。所用 Gamma 极限也由 Stirling 公式对有界参数平移给出。

若 $\eta>1$，潜在极点 $s_*=\eta-1/2+ic$ 在开半平面 $\Re s>1/2$ 内。除 $j=2,\ \eta=3/2,\ c=0$ 外，$g_j$ 在此点非零。故所有其余这样的谱都消失。与[无联络稿](radial.md)的实根略有不同，这里用面积积分。取一个小闭谱窗，使各 $s_*$ 均在一枚紧含于右半平面的开圆盘内，圆盘上无其它 Gamma 极点且 $g_j$ 非零，例外点单独避开。将 (3) 先乘 $s-s_*$，由全纯延拓到圆盘。右端的谱乘子模有严格正下界，故对 $\|Eu_j(s)\|^2$ 作面积积分的下界含每点的 $\int |s-s_*|^{-2}d^2s$，每个内积分发散。由 Tonelli 及有界性得 $E b_j=0$。可数覆盖即证。例外点上 $g_2F_{3/2,0}=1$。由 $s=1$ 时的 (2)，$d$ 恰是这份常向量。

## 边界核

去掉例外点后，令 $\sigma_j$ 是 $b_j$ 的联合谱测度，$D_2=D-\|d\|^2,\ D_1=D$。由[径向边界 (3)](radial.md)和 Gamma 反射式，
$$
       D_j\operatorname{sech}(\pi\xi)=
          \int \frac{d\sigma_j(\eta,c)}
                  {\cosh(\pi(\xi-c))+\cos(\pi\eta)}
                    \qquad\text{几乎处处 }\xi .                    \tag{4}
$$
在 $\eta=1$ 要处理可能的边界极点。对每个频率，除去 $c=\xi,\eta=1$ 的集合，在有限窗内再切离这些点，(3) 直接取边值。$c$ 的原子最多可数，故几乎每个频率的截断穷尽整个谱测度。边界向量的范数因此用 (4) 恢复。按 $\xi$ 积分，$\eta=1$ 时的每个内积分局部发散，故 $\sigma_j$ 不含它。

对 $0\le h<1$ 写
$$
           L_h(x)=\frac1{\cosh(\pi x)+\cos(\pi h)} .
$$
有
$$
      \int L_h(x)dx=\frac{2h}{\sin(\pi h)},\qquad
    \frac{\int x^2 L_h(x)dx}{\int L_h(x)dx}=\frac{1-h^2}{3} .        \tag{5}
$$
在 $h=0$ 按极限。直接以 $y=e^{\pi x}$ 换元，对 $1/(y^2+2y\cos(\pi h)+1)$ 作部分分式并用 Beta 积分，得 Fourier 变换 $2\sinh(ht)/(\sin(\pi h)\sinh t)$，在 $t=0$ 求两阶即得 (5)。部分分式可先在两个单项均收敛的复指数开带中算，再取实频率。

设
$$
                    d\tau_j=\frac{2\eta}{\sin(\pi\eta)}d\sigma_j .
$$
(4) 的总积分给 $\tau_j(1)=D_j$，二阶矩给
$$
            D_j/4=\int\big(c^2+(1-\eta^2)/3\big)d\tau_j ,
$$
即 (1) 的前两行。

## 中线与尾系数

取 $s=3/2+i\xi$。按[径向表示 (3)](../radial.md)，两个无迹标签的二阶矩符号分别为 $2p=|s|^2\|u_t(s)\|^2,\ 2q=|s-1|^2\|u_w(s)\|^2$。由 (3) 及 Gamma 递推、反射，去掉 $d$ 后二者都给同一核，即
$$
 \begin{aligned}
        2p(\xi)&=(9/4+\xi^2)\|d\|^2+
                  \int K_{\eta,c}(\xi)d\sigma_2,\qquad
        2q(\xi)=\int K_{\eta,c}(\xi)d\sigma_1,\\
       K_{\eta,c}(\xi)&=\frac{((\xi-c)^2+\eta^2)\cosh(\pi\xi)}
                             {\cosh(\pi(\xi-c))-\cos(\pi\eta)} .
 \end{aligned}                                                       \tag{6}
$$
对 $\eta=0,\ \xi=c$ 取连续值。用 (5) 于 $h=1-\eta$ 得
$$
  \int \frac{K_{\eta,c}(\xi)}{\cosh(\pi\xi)}\,d\xi
        =\frac{2\eta}{\sin(\pi\eta)}
                       \cdot\frac23(1-\eta^2).
$$
$\eta=0$ 由支配收敛单独取极限。另一方面，[卷积稿 (5)](convolution.md)给 $\int (2p+2q)\operatorname{sech}(\pi\xi)d\xi=D$。故
$$
 D=\tfrac52\|d\|^2+\sum_{j=1,2}\int\tfrac23(1-\eta^2)d\tau_j
     =D+2\|d\|^2-2\sum_{j=1,2}\int c^2d\tau_j .
$$
即得 (1)。

如果 $C$ 的正、负谱投影也约化 $\mathsf M$，则 $J^* \mathbf1_{C>0} J$ 同时与输入质量和伸缩对易，是常数，负谱同理。因此 (4) 可分别用这两个谱片。取一次矩时左侧为零，右侧是 $\int c\,d\tau_j$ 在该片的积分，因定号只能无质量。这一步也适用于直接假设相应两份传递边界范数恒定的情况。于是 $d=0$。

**与无联络稿的关系。** 此处的 $A$ 是[联络稿](../ward/connection.md)中的算子。在 $C=0$ 时，相当于[无联络稿](radial.md)中的 $A$ 加 $1/4$。有联络时，不能仅因内部微分式与 $C$ 对易，就推断零点边界条件也保持 $C$ 的谱片。
