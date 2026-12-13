# 单一纵动量纤维上的径向检验

Lacia。固定一枚三维最近邻、单位耦合、精确临界、零场、无限体积自由态的实际磁切线 $X$。用[一次实位移 (1)–(3)、(7)](rigid.md)、[磁点与长度支撑 (1)–(3)](../light/scalar.md)、02 [内部二次型 (3)][internal]及[单条固定](../light/selection.md)的候选条件。以下只在**一枚指定的纵动量纤维**上看位移，直接比较两枚热波。此处不需用无自旋限制的短长度主项。结论是判据，未证实际磁投影满足所需径向性。

## 读数

取 $b_0,c>0$，记 $s=1/(2b_0)$ 及 $\lambda=c b_0$。保持 $b$ 的坐标为 $k$、内部空间，$a=(M^2+k^2)/(2b)$。$\Phi=J1$ 是磁点，$H=M^2,\ Q=\Lambda^2$。取任意不恒为零的实 $\rho\in C_c^\infty((-2,-1))$，$\chi(a)=\int e^{iua}\rho(u)\,du$。定义
$$
    G(k,m)=
      J^*\exp\!\left(i\lambda(-\partial_k^2+Q)\right)
                          J[\chi(s(k^2+m^2))].
$$
这里 $J$ 只作用在内部空间，$m$ 是磁质量，指数在 $L^2(dk)$ 与内部的张量积上取。输入有普通范数，故固定纤维的定义无需给直积分波取点值。

在上述前提下，
$$
 \boxed{\quad
    X\text{ 的全场律伸缩固定}
    \quad\Longleftrightarrow\quad
       G(k,m)=p(k^2+m^2)\quad dk\,d\rho_X(m)\text{ 几乎处处}
   \quad}                                                          \tag{1}
$$
右侧仅要求存在可测函数 $p$。更弱地，对每个 $D>0$ 只要能选正测度的一段总变量 $w>D^2$，使 $G(\sqrt{w-m^2},m)$ 在 $m\le D$ 上与 $m$ 无关即可。这里的集合按一维 Lebesgue 测度取，允许随 $D$ 变。由[一次实位移 (7)](rigid.md)知固定时 (1) 成立，也可直接用下文的参考热变换。

## 消去横动量

记
$$
   f_t(m)=e^{-tm^2},\quad n(t)=\int f_t\,d\rho_X,\qquad
   U=J^*e^{i\lambda Q}J,\quad
   F(t)=\frac{t}{1-4i\lambda t}.
$$
则 (1) 的右侧推出
$$
                 U f_t=C(t) f_{F(t)}\qquad (t>0).                 \tag{2}
$$
证明如下。固定 $D$ 使 $m\le D$ 有正谱量。在这段的二次空间里对常数取正交补投影 $P_D^\circ$。按[实位移的相位反演 (2)–(3)](rigid.md)，用 $a=sw$，
$$
   G(\sqrt{w-m^2},m)
     =\int e^{i\alpha(u)sw}\frac{\rho(u)}{\sqrt{1-2cu}}\,
        \left[
          e^{-i\alpha(z)sm^2}U f_{-izs}
        \right]_{z=u+i0}du,\qquad
   \alpha(z)=\frac{z}{1-2cz}.
$$
这是 $w$ 的整函数，等式在 $w>D^2$ 以几乎处处的值成立。确实按 $e^{-\epsilon s(k^2+m^2)}$ 正则化后可固定 $s$ 直接计算，去正则时输入在 $dk\,d\rho_X$ 二次趋近，右端在 $w$ 的内紧段按向量分布收敛，代换在该开半轴保持零测集。由 (1) 的弱读数，$P_D^\circ$ 作用后该整函数为零。用 $\alpha$ 的单调性和 Fourier 反演，方括号的 $P_D^\circ$ 投影在 $\rho\ne0$ 的一段边界开区间为零。其法向增长至多 $C_{s,D}(\Im z)^{-\delta_+/2}$，$\delta_+<1/4$。故原函数有连续边值，减常数反射，得到上半面内的零。代 $z=it/s$，再穷尽 $D$，各常数在交叠段相容，正是 (2)。

## 一个复分式平移迫使磁谱为纯幂

$Q$ 对楔实结构为实，磁列在该结构下的共轭是普通共轭。因此 $U$ 对**双线性**积分配对对称，虽未假定它是酉。由 (2)，对 $t,r>0$，
$$
      C(t)n(r+F(t))=C(r)n(t+F(r)).                                  \tag{3}
$$
由长度支撑的热核分片有 $\|QJ f_t\|\lesssim t^{1-\delta_+/2}$ 于 $t\downarrow0$，故 $\|U f_t-f_t\|\to0$。配任一正紧质量窗给 $C(t)\to1$。$C$ 在每一正点实解析，由 (2) 在正紧段取常数即可。

取 $t,r$ 同时充分小。下文所用 $n$ 值均不为零。确实对 $x>0$，
$|n(x+iy)-n(x)|\le C|y|n(x/2)/x$，滑动幂与磁质量累计给 $n(x/2)\lesssim n(x)$，而两自变量均满足 $|y|/x=O(t+r)$。置 $D_1=(\log n)''$，对 (3) 取对数的混合导数，
$$
         D_1(r+F(t))F'(t)=D_1(t+F(r))F'(r).
$$
先令 $r\downarrow0$，又先对 $r$ 求导再令 $r\downarrow0$，分别得
$$
 \begin{aligned}
    D_1(F(t))F'(t)&=D_1(t),\\
    D_1'(F(t))F'(t)&=D_1'(t)+8i\lambda D_1(t).
 \end{aligned}                                                       \tag{4}
$$
再对首式求 $t$ 导数，用次式消去 $D_1'(F(t))$，即
$$
 (1-F'(t))D_1'(t)=
          \left(8i\lambda F'(t)+F''(t)/F'(t)\right)D_1(t).
$$
因 $\lambda\ne0$，化为 $tD_1'(t)=-2D_1(t)$。全正轴按实解析延拓，故 $n(t)=C_* t^{-\delta} e^{\tau t}$。磁谱的两端滑动幂给 $\tau=0,\ \delta_-\le\delta\le\delta_+$。Laplace 唯一性于是给 $d\rho_X=C' m^{2\delta-1}dm$。回到 (3)，送 $r\downarrow0$ 得
$$
               C(t)=(1-4i\lambda t)^{-\delta}.                      \tag{5}
$$
支取在 $t=0$ 为一的连续支。

## 用质量二次型区分同相位的长度

对 $f_t$，由 (2)、(5) 及 $\Re F(t)=t/|1-4i\lambda t|^2$，
$$
       \|U f_t\|^2=|1-4i\lambda t|^{-2\delta}
                                   n(2\Re F(t))=n(2t).
$$
投影不损范数，故 $e^{i\lambda Q}J f_t=J U f_t$。同样由实结构取共轭得到负参数等式。用 02 [内部二次型 (3)][internal]，
$$
  \|M e^{i\lambda Q}v\|^2+\|M e^{-i\lambda Q}v\|^2-2\|Mv\|^2
                                 =8\lambda^2\|\Lambda v\|^2
                 \qquad(v\in\operatorname{Dom}M\cap\operatorname{Dom}\Lambda).
                                                                    \tag{6}
$$
对 $v=J f_t$，两份变换后的质量平方范数都等于
$|1-4i\lambda t|^2\|m f_t\|^2$，由此给 $\|\Lambda J f_t\|^2=4t^2\|m f_t\|^2$。对有限热波的实线性组合也成立相应的型等号。具体对 $t,r>0$ 取正相位的两波，质量内积为
$$
   \frac{\delta n(t+r)}{t+r}(1+4i\lambda t)(1-4i\lambda r),
$$
因为 $\overline{F(t)}+F(r)=(t+r)/[(1+4i\lambda t)(1-4i\lambda r)]$。负相位的值为其共轭。(6) 的极化给
$$
    \langle\Lambda J f_t,\Lambda J f_r\rangle
        =4tr\int m^2 e^{-(t+r)m^2}d\rho_X(m)
        =\int f_t'f_r'\,d\rho_X .                                   \tag{7}
$$
这一步只用一个非零参数及其共轭，避免了从单个酉的谱直接取对数。纯幂与 (7) 接[全场固定的第一步](../light/selection.md)或[单条线段 (1)](../light/single.md)即得结论。

[internal]: ../../20261211-ising-c4-02-entropy/review/internal.md
