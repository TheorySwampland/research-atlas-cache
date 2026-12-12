# 有限点数要求高质量端的一个共振带发散

**ising-05，Lacia，条件证明。** 使用[有限点数 (1)–(7)](finite.md)的物理前提，但不采用该稿 (1)–(2) 作为假设。另用 08 [位置重权 (3)](../../20261211-ising-c4-08-even-spectrum/crest/weight.md#相位微分消项)、02 [全右半平面图界 (1)](../../20261211-ising-c4-02-entropy/pencil/strip.md)。模型为应力尺度平均的正质量空间 $L^2(dm;\mathcal W)$，允许 02 的 $\sigma$ 有限回归测度。仍须保留从有限中心窗读取 07 向量链式的输入。

## 结论

设 $Z\ne0$，$Z$ 读到的位置概率的支撑点数有有限统一上盖。用 $Y_p=\mathscr R(p)N_p$、自旋 $S$、横反射 $\mathfrak r$ 及 $\Pi_j=\mathbf1_{S=j}$，记
$$
       K(m,j)=\frac{2m|j|}{1+m^2}.
$$
仅在本页另设存在一枚常向量 $e\in\mathcal W$ 满足
$$
             E(m)=(1+m^2)Y_1(m)-e\in L^2(dm;\mathcal W).
$$
这是 08 [质量单差稿](../../20261211-ising-c4-08-even-spectrum/residue/phase.md)的第三项条件。则对每个 $\epsilon>0$，
$$
  \boxed{\quad
    \sum_j\int_{\substack{m\ge2\\1\le K(m,j)\le(2/\pi+\epsilon)\log m}}
                  K(m,j)^2\,\|\Pi_j E(m)\|^2dm=\infty .
     \quad}                                                         \tag{1}
$$
因而若只在这里所示的带上有加权可积性，就能排除该分支。无需 $m\partial_m E$ 在全空间平方可积。阈值中的 $2/\pi$ 来自全右半平面的对数条带，此处没有端点等号的结论。

下面给出更窄的联合必要条件。令
$$
 \begin{gathered}
     x=\log m,\quad \theta(x)=2\arctan(e^x),\qquad
     b(x)=e^{x/2}\mathfrak r E(e^x),\\
     x_n=nd,\quad k_{nj}=j\operatorname{sech} x_n,\qquad
     b_{nj}(x)=e^{-(x-x_n)^2}\Pi_j b(x),
           \quad\widehat b_{nj}(\xi)=(2\pi)^{-1/2}
                       \int e^{-i\xi x}b_{nj}(x)\,dx .
 \end{gathered}
$$
$0<\eta<1/4$，$L>2/\pi$。对每个充分小的固定 $d>0$，有
$$
 \boxed{\quad
   \sum_{\substack{n\ge1,\ j\in\mathbb Z\\ |k_{nj}|>2}}
     k_{nj}^2
      \int_{\substack{|\xi-k_{nj}|\le\eta |k_{nj}|\\
                       |\xi|\le L(1+x_n)}}
                    \|\widehat b_{nj}(\xi)\|^2d\xi=\infty .
      \quad}                                                        \tag{2}
$$
这里 $\Pi_j$ 取在反射之后。改用反射前的第 $j$ 行，中心须改为 $-k_{nj}$。

## 一阶负 Sobolev 空间足够

定义 $\mathcal W$ 值函数
$$
       T(x)=e^{-iS\theta(x)}(\partial_x-1/2)b(x) .
$$
先在每个紧段按二次向量读取。若
$$
                        T\in H^{-1}(dx;\mathcal W),                 \tag{3}
$$
则对[有限点数稿](finite.md)用到的每枚 $g$ 有 $\mathcal L_g\in\mathcal H$。这里的负一阶只在对数质量的微分变量上，未使用物理质量的负一次幂代替。

具体沿用 08 的 $g(x)=\int e^{iax}\widehat g(a)da$ 规范，$k'=xg'-g$。写 $F_a(m)=(m^2+a^2)Y_a(m)/a^2$，则
$$
         \mathcal L_g=-i\int a^2\widehat g(a)\mathscr R(a)
                       \partial_a F_a\,da-\int a^2\widehat k(a)N_a\,da .
                                                                    \tag{4}
$$
末项在普通空间绝对收敛。首项 $a>0$ 时 $F_a(m)=e+E(m/a)$。乘 $e^{x/2}$、代 $m=e^x,\ a=e^s$，其正半轴部分恰为
$$
                         i\int e^{5s/2}\widehat g(e^s)
                                           T(x-s)\,ds .
$$
负半轴换成 $-i,e^s\mapsto-e^s$ 于 $\widehat g$ 的自变量，并把 $T$ 左乘 $\mathfrak r$。这是 $F_{-a}=\mathfrak r F_a,\ \mathscr R(-a)=\mathfrak r\mathscr R(a)\mathfrak r$ 所致。两份标量卷积核在 $s$ 上均为 Schwartz 函数。故 (3) 给两项均在 $L^2(dx)$。可先在有限自旋和紧正质量管内验证，再在对数轴用测试函数识别。更明确地，$T$ 于 (4) 已有物理质量负 $\delta$ 阶上盖，故截 $s$ 后的配对按该上盖去尾。在 (3) 下，同一截断卷积也在普通二次范数收敛，两种极限一致。由[有限点数稿](finite.md)，(3) 与本页所设支撑上盖不相容。

## 质量对数的 Fourier 截断

取固定 $0<\sigma<\pi/2$ 使 $\sigma L>1$。有
$$
   \sum_j\int e^{2\sigma|\xi|}\|\widehat b_{nj}(\xi)\|^2\,d\xi
                                     \le C_\sigma e^{2x_n}
                                           \qquad(n\ge1).           \tag{5}
$$
验证平移到虚轴的步骤。全右半平面图界给
$Y_{e^{-z}}$ 于 $|\Im z|<\pi/2$ 全纯，取 $z$ 实时等于 $Y_1(e^z m)$。把 $b(x+z)$ 用
$$
       e^{(x+z)/2}\mathfrak r
        \left((1+e^{2(x+z)})Y_{e^{-z}}(e^x)-e\right)
$$
定义，再乘 $e^{-(x+z-x_n)^2}$。在 $|\Re z|\le1,\ |\Im z|\le\sigma$，所得二次空间范数至多 $C_\sigma e^{x_n}$。确实 $dx=dm/m$，Gaussian 乘 $(1+m^2)^{1/2}$ 至多 $C_\sigma e^{x_n}$，余下一份 $(1+m^2)^{1/2}$ 用质量图，常向量项至多 $C_\sigma e^{x_n/2}$。在任意固定有界 Fourier 段上，实平移给系数 $e^{i\xi z}$，全纯唯一性给 $z=\pm i\sigma$ 的同式。穷尽 Fourier 段即得 (5)。从而
$$
 \sum_{n\ge1,j}
     \int_{|\xi|>L(1+x_n)}(1+\xi^2)
                      \|\widehat b_{nj}(\xi)\|^2\,d\xi<\infty .    \tag{6}
$$
在 $x\le1$ 的低质量部分，$(\partial_x-1/2)b$ 本身平方可积，因 08 公式给 $m\partial_m E$ 在物理质量负一阶空间。又由 $E\in L^2$ 和移位 Gaussian 平方和有界，
$$
                        \sum_{n\ge1,j}\|b_{nj}\|_2^2<\infty .       \tag{7}
$$

## 只留同号频率

取间距 $d$ 的光滑单位分割，单份 $\chi_n$ 支在 $|x-x_n|\le d$，各固定阶导数一致有界。固定 $d$ 足够小，保证
$$
      |j\theta'(x)-k_{nj}|\le\eta |k_{nj}|/8
                     \quad\text{在这一段}.
$$
这是因为 $\theta'=\operatorname{sech}x$ 的对数导数的模至多一。每份 $\chi_n\Pi_j T$ 除去由 (7) 直接控制的普通向量，等于
$$
        \partial_x\!\big(\chi_n e^{-ij\theta}\Pi_j b\big)
                 + i j\theta'\chi_n e^{-ij\theta}\Pi_j b .         \tag{8}
$$
第一项在 $H^{-1}$ 中由 (7) 平方可和。对 $|k_{nj}|\le2$，第二项按同一界控制。

处理 $k=|k_{nj}|>2$。写 $h_n(x)=e^{(x-x_n)^2}\chi_n(x)$，第二项去掉 $i$ 为
$$
                 j\theta' h_n e^{-ij\theta} b_{nj}.
$$
输出 Fourier 满足 $|\zeta|>\eta k/4$ 时，$H^{-1}$ 权至多 $C_\eta/k$，故代价至多 $C_\eta\|b_{nj}\|_2$。在剩下的 $|\zeta|\le\eta k/4$，输入 $|\xi-k_{nj}|>\eta k$ 时，核为固定常数乘
$$
       \int j\theta' h_n
                     \exp\!\big(i(\xi-\zeta)x-ij\theta(x)\big)\,dx .
$$
相位导数绝对值至少 $c_\eta(k+|\xi|)$，其余固定阶相位导数至多 $C_l k$。故分部 $l$ 次得上盖 $C_{\eta,l} k(k+|\xi|)^{-l}$。两变量的行列积分在 $l\ge3$ 时一致有界，给出至多 $C_\eta\|b_{nj}\|_2$ 的代价。上述估计在任意重数上成立。

最后只剩输入 $|\xi-k_{nj}|\le\eta k$。其中 $|\xi|>L(1+x_n)$ 时，$k\le|\xi|/(1-\eta)$，按普通二次范数和 (6) 可求平方和。其余用 $C k$ 乘所取输入的二次范数，平方和正由 (2) 左侧控制。故若 (2) 左侧有限，(8) 给所有小段的 $H^{-1}$ 范数平方和有限。它们可以合回全轴。具体在对偶的 $H^1$ 测试上，给每段再乘一枚在该段为一、支在两倍段的光滑窗，有限重叠使全部局部 $H^1$ 范数平方和受全局范数平方控制。各 $j$ 用正交性，低端用 (6) 后已述的普通界。遂得 (3)，与非零且点数有统一上盖矛盾。证明 (2)。

## 去掉 Fourier 分割

给任一 $\epsilon>0$，先取 $L$ 略大于 $2/\pi$，再取 $\eta$ 足够小使 $L/(1-\eta)<2/\pi+\epsilon$。在 (2) 的非空项上 $2<|k_{nj}|\le L(1+x_n)/(1-\eta)$。去掉 Fourier 限制后可用 (7) 及 Plancherel。需说明 Gaussian 在 $x$ 上无紧支的问题。

固定小 $a>0$，使 $e^a L/(1-\eta)<2/\pi+\epsilon$ 和 $2e^{-a}>1$。在 $|x-x_n|\le a$ 且 $x_n$ 充分大，$K(m,j)=|j|\operatorname{sech}x$ 正在 (1) 的带中，且与 $|k_{nj}|$ 可比。为避免按固定 $a$ 截去 Gaussian 所留下的误差，直接回到 (8) 第二项。对于上述非空行，整项按其实际支撑 $|x-x_n|\le d<a$ 的普通二次范数估计，**不再分解其输入频率**。其余行没有 (2) 最后所留的频率，沿用 (6)–(8) 即可。因此若 (1) 左侧有限，非空行也有可和的平方上盖，仍给 (3)。这证明 (1)。这一推论不能只把 (2) 的 Gaussian 全部截到固定半径后不计误差。

本页只定位在 $E\in L^2$ 时的必要发散带。未证明物理数据在此带的积分有限，也未从现有输入推出 $E\in L^2$。
