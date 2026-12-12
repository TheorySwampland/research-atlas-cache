# 原子动量的 Schur 乘子

本页以[逐原子有理相位 (1)、(7)](../global/inner.md) 和[计数稿的实施算子闭包](../chart/count.md#由平均酉到正规映射) 为候选输入。固定实际切线及其标准楔 $\mathcal N,\Omega$，若上游只在偶扇区成立则均限相应的标准楔。$b$ 是向内光向平移生成元，$\mathcal H_{b>0}$ 可按 $db/b$ 和其余谱坐标分解。逐谱点的位置和相对权重 $(y,w_y)$ 不依赖 $b$，记 $l_y=b w_y>0$，仅对原子求和，$\sum_y l_y\le b$。在 $b=0$ 没有原子。以下全用实际动量 $l_y$，不以 $w_y$ 替代。

## 紧谱窗

给非负实函数 $\varphi\in C_c^\infty(0,\infty)$，置
$$
 \begin{gathered}
   h_\varphi(z)=\frac2\pi\int_0^\infty
                        \varphi(\lambda)\frac{z}{\lambda^2-z^2}\,d\lambda
                           \quad(\Im z>0),\\
   g_\varphi(x)=\frac2\pi\,\operatorname{pv}\int_0^\infty
                        \varphi(\lambda)\frac{x}{\lambda^2-x^2}\,d\lambda
                           \quad(x>0).
 \end{gathered}                                                       \tag{1}
$$
$\Im h_\varphi\ge0$，因为 $2z/(\lambda^2-z^2)=(\lambda-z)^{-1}-(\lambda+z)^{-1}$。实轴正半轴上的上边值为 $g_\varphi+i\varphi$，可直接用 Poisson 核和减去中心值后的对称积分。$|g_\varphi(x)|+|\varphi(x)|\le C_\varphi x$，由零附近解析、无穷远衰减及光滑紧支的主值估计。

取任意 Borel 位置集 $I$，定义
$$
 \begin{gathered}
       S=\sum_{y\in I}\varphi(l_y),\qquad
       G=\sum_{y\in I}g_\varphi(l_y),\qquad F=S-iG,\\
                      V_t=e^{-tF}\qquad(t\ge0).
 \end{gathered}
$$
这是收缩半群，$|F|\le C_\varphi b$。有唯一正规保幺完全正的保真空半群 $\Phi_t:\mathcal N\to\mathcal N$ 使
$$
            \boxed{\ \Phi_t(A)\Omega=V_t A\Omega.\ }               \tag{2}
$$
在 $\mathcal N'$ 上相应实施算子为 $V_t^*$。同一结论允许对有限多对 $(I,\varphi)$ 把 $F$ 相加，不要求位置窗不交。尤其 (2) 的耗散实部精确给原子计数乘 $\varphi$，即使同一动量上有若干不同位置，也没有将若干次计数并成一次。

## 先在光向动量上半平面作逼近

取正系数有限离散测度 $\mu_j$，弱收敛到 $2\varphi(\lambda)\,d\lambda/\pi$，全体支撑在同一正紧段。将 (1) 的 $2\varphi(\lambda)d\lambda/\pi$ 换为 $\mu_j$ 得 $h_j$。按[实轴零点逼近的向内性 (7)](../global/inner.md#一对逼近实轴的零点)，
$$
                   U_j=\exp\left(it\sum_{y\in I} h_j(l_y)\right)
$$
是固定真空的向内酉。每个 $\lambda$ 所给坏谱集为零，按 $db/b$ 及每个谱点可数多个原子取零测并。这里没有把主值在实轴上直接作 Riemann 和。

固定其余谱坐标。对复 $z$ 在上半平面取
$$
                 f_j(z)=\exp\left(it\sum_{y\in I} h_j(z w_y)\right).
$$
这些解析函数模至多一，且在上半平面紧集上一致趋于以 $h_\varphi$ 替代 $h_j$ 的 $f$。事实上充分小的 $w_y$ 使 $|h_j(z w_y)|\le C|z|w_y$，常数只依赖统一支撑和总质量上界。其余权重只余有限项。实轴上的几乎处处边值分别是 $U_j$、$V_t$ 的乘子，$b>0$ 时用 $z=b$。对任何固定非零实点，极小权重仍有同一可和上盖，较大权重只需避开可数个极点。负实轴也可用 (1) 的对称性延伸这些边值。

故 $f_j$ 的边值对 Lebesgue 测度弱星收敛到 $f$ 的边值。具体每个子列的弱星聚点的 Poisson 积分为 $f$，由上半平面有界调和函数的 Poisson 表示和内点收敛，边界的几乎处处唯一性给结论。也可先 Cayley 换元到单位圆，逐项比较 Fourier 系数再用三角多项式稠密。测试 $L^1(db/b)$ 的正半轴函数，只须乘 $1/b$ 并以零延到负半轴即可。再对其余谱坐标用有界收敛，得
$$
                        U_j\ \rightharpoonup\ V_t
                           \quad\text{弱算子拓扑}.                \tag{3}
$$
这一步是在同一复变量 $z$ 中对整份乘积取边值。若不同位置的 $w_y$ 恰好相等，解析乘积在内点仍逐个相乘，边界耗散仍逐个相加，不需额外的无重数假设。

由[实施算子闭包](../chart/count.md#由平均酉到正规映射)，(3) 给 (2)。即在全部输入上一同取 $\operatorname{Ad}U_j$ 的弱聚点，真空分离性使实施算子唯一决定映射，保忠实真空态给正规性。半群性质由实施算子乘法。对相反楔用 $U_j^*$ 即可。不同窗的结论也由合成得到。

## 可用的较一般 Schur 函数

同一证明允许上半平面解析收缩 $B$，满足 $B(-\bar z)=\overline{B(z)}$，并且在零点邻域解析延拓、$B(0)=1$、在零点附近的实轴上模为一。此时
$$
               V_{B,I}=\prod_{y\in I}B(l_y)
$$
也实施唯一的正规保幺完全正保真空映射。若 $B=1$ 显然。否则 $h=i(1-B)/(1+B)$ 取上半平面到自身，$h(-\bar z)=-\overline{h(z)}$，在零附近取实边值。按[上半平面 Herglotz 表示定理 2.2](https://arxiv.org/pdf/funct-an/9712004#page=4) 的标量情形，关于零对称的谱测度在零的某个邻域为零，实常数项也为零，故
$$
            h(z)=c z+\int_{[\lambda_0,\infty)}
                        \frac{z}{\lambda^2-z^2}\,\mu(d\lambda),
 \qquad c\ge0,\quad
       \int\frac{d\mu(\lambda)}{1+\lambda^2}<\infty .
$$
这里 $\lambda_0>0$。无谱邻域也可对上半平面虚部的 Poisson 积分取弱极限得到。先截去大 $\lambda$，再以有限正离散测度逼近，得到有理的 $h_j$，可使 $\int\lambda^{-2}\,d\mu_j$ 一致有界。于是 $B_j=(1+i h_j)/(1-i h_j)$ 满足有理相位稿的所有条件，且 $|B_j(z)-1|\le C|z|$ 于共同的零点小半盘。对整个 $\prod_{y\in I}B_j(z w_y)$ 作前节的上半平面证明即可。这里用有界解析函数的几乎处处径向边值，固定权重后只需排除可数个缩放零测集。

本页的紧谱窗 (1)–(3) 只需有理相位稿 (7)，无需最后一节的一般表示。没有主张单独的 $e^{-tS}$ 或 $e^{itG}$ 也有完全正实现。
