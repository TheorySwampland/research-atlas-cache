# 高动量相位下的观察系平均与单位速度

Lacia，ising-12。沿用[任意相位 (1)–(6)](symbol.md)、02 [五个交换量 (1)–(4)](../20261211-ising-c4-02-entropy/front/velocity.md)、[定向比较 (1)](combination.md)及各自候选前提。固定三维题定实际磁切线，正质量全重数。t16x [横相位 (1)–(3)](../20261211-ising-kac-fold/mellin/carrier.md)在一份专门相位和一片动量上得到不作观察系平均的取等。下文使用任意实 $C^2$ 动量相位，取 Lorentz 群的局部二次平均，不要求知道截距。

## 两种输入

沿用矩阵 $G(p)=XX^t$，$Y=\nabla_X\phi(XX^t),\ N=\operatorname{cof}X$。$p$ 是含时间分量的物理动量。令 $g\in SL_2(\mathbb R)$ 对动量按 $G\mapsto gGg^t$ 作用。选 $U_g$ 使 $U_g^*pU_g=g\cdot p$，取自真实 Lorentz 群表示。$\ell_n$ 是朝单位水平向量 $n$ 的推进在这份二重覆盖中的对称无迹生成元。约定 $U_{\exp(t\ell_n)}=e^{itK_n}$。例如 $b=(E-p_1)/2,\ k=p_2$ 时
$$
        \ell_n=\frac12
            \begin{pmatrix}-n_1&n_2\\ n_2&n_1\end{pmatrix}.
$$
$2Z=2\sqrt P$，将 $A(g)$ 记作 $U_g A U_g^*$。对 $t>0$，令 $W_t=e^{it\phi(p)}$。考虑以下任一种输入。

* [质量弹道 (2)](over.md)成立，取 $A_\phi(p)>0$ 的全部输入向量，定义
  $$
        a(g,p)=\sup_{|u|=|v|=1}
                        \frac{|Y:uv^t|}{|g^{-1}u|}.
  $$
* 取所有正质量原子直和内 $B_\phi(p)>0$ 的输入向量。沿用同一 $a(g,p)$ 公式，在上确界中加条件 $N:uv^t=0$。此情形不要求弹道式。

都把指定输入子空间记为 $\mathcal H_0$，它是动量投影的值域。$A_\phi,B_\phi$ 分别为相位稿的算子范数和同质量切向的商范数。下文单位向量 $u,v$ 只是二维实变量。采用 Haar 测度 $dg$，不对非紧群取归一概率。

## 结论

对几乎所有 $(g,p)$，上确界的任一最大点都给同一个实二维单位向量 $d(g,p)$，由
$$
        n\cdot d(g,p)
          =2\,\left.\partial_s \log a(g\exp(s\ell_n),p)\right|_{s=0}
          =2\,\frac{(g^{-1}u)^t\ell_n(g^{-1}u)}
                        {|g^{-1}u|^2}
                                                                  \tag{1}
$$
定义。取 $D=(D_1,D_2)$ 为两推进的速度，$(V_0,\mathbf V)$ 为能量动量二次项。对每个 $\psi\in\mathcal H_0$、紧集 $K\subset SL_2(\mathbb R)$，有
$$
 \boxed{\ \begin{aligned}
   \int_K\!\Big(
      &\|D(g)W_t\psi-W_t d(g,p)\psi\|^2\\
      &+\|(4V_0(g)-1)W_t\psi\|^2
       +\|4\mathbf V(g)W_t\psi-W_t d(g,p)\psi\|^2\Big)\,dg
                                   \ \longrightarrow\ 0 .
 \end{aligned}\ }                                                  \tag{2}
$$
两分量向量的范数取两份平方和。容许 $\psi$ 换为 $g$ 的任意固定二次可积向量函数，几乎处处取值于 $\mathcal H_0$。这是群变量二次平均，保留输出在整个 Hilbert 空间的范数。

## 先求符号，再对观察系求分布导数

对每个 $g$，相位稿 (2) 应用于 $p\mapsto\phi(g\cdot p)$，再搬回原标架，给任意有界连续 $F$ 的极限
$$
        W_t^*F(2Z(g)/t) W_t\psi\longrightarrow F(a(g,p))\psi .
                                                                    \tag{3}
$$
事实上搬到 $g^{-1}\cdot p$ 处选因子 $g^{-1}X$，梯度变为 $g^tY$。在切向式中，切向增量 $u'v^t$ 映到 $gu'v^t$，行列式不变。将 $gu'$ 归一后恰有分母 $|g^{-1}u|$。正质量原子的直和由逐个原子再作范数逼近即可。

在给定 $p$ 上，$\log a$ 为局部 Lipschitz 函数，沿每个单位推进的变化率绝对值至多 $1/2$，因为每一项分母有此界。由实坐标 Lipschitz 函数几乎处处可微及 Fubini，在群测度与动量谱测度之积上几乎处处可微。此时固定任一最大点，其对应函数接触 $\log a$，故梯度必相同。对 $g^{-1}u$ 作直接微分得 (1)。因 $2\ell_n$ 由两份实对称无迹基组成，任一非零实列给出的 (1) 两分量平方和恰为一。可以用坐标差商取可测版本。

取 $F(x)=x/(1+x)$，$x\ge0$，记 $H_F(x)=xF'(x)$。用 02 推进稿的 $[iK_n,\log P]=D_n$ 及 $D_n$ 与 $P$ 强对易，沿右乘 $g\mapsto g\exp(s\ell_n)$ 的导数 $\partial_n$ 满足
$$
            \partial_n F(2Z(g)/t)
                   =\tfrac12 D_n(g) H_F(2Z(g)/t).                  \tag{4}
$$
可先在 $\log P$ 上截为光滑紧窗后作 Fourier 积分，再取趋一的光滑截断，其导数一致趋零。两侧按有界矩阵元的分布等式去窗。令 $D_{n,t}(g)=W_t^*D_n(g)W_t$。将 (4) 用 $W_t$ 共轭，对群变量和两槽测试，右槽取 $\mathcal H_0$ 内。由 (3)，左侧分布导数趋于
$\tfrac12 d_n(g,p)H_F(a(g,p))$。右侧的 $H_F$ 因子强收敛，乘其前的因子统一有界。故
$$
         D_{n,t}(g) H_F(a(g,p))\rightharpoonup
                           d_n(g,p) H_F(a(g,p)) .
$$
这里的弱收敛先对群变量的光滑紧支标量测试和固定向量成立，再由共同上盖延至局部二次空间的任意两槽测试。$H_F(a)>0$ 在指定输入上成立，故其乘法值域稠密。因而可删去这份权得到 $D_{n,t}\rightharpoonup d_n$。没有对随 $t$ 的强极限逐点求导。

在局部二次空间把两坐标合为一个列算子。由 $|D|\le1$ 它是收缩，由 $|d|=1$ 它弱趋等距，故强收敛。对任意常单位方向 $n$，定向比较给
$$
         0\le1-4\mathbf V(g)\cdot n\le5(1-D_n(g)).
$$
将 $d(g,p)$ 按单位圆小弧分片，每份输入上取该弧的固定中点作 $n$，再合并时须留意这些输入分片未必与 $\mathbf V(g)$ 对易。具体把圆分成 $N$ 段，记各输入为 $\psi_l$。则由 $4|\mathbf V|\le 4V_0\le1$，
$$
 \begin{aligned}
   \limsup_t\|(4\mathbf V(g)-n_l)W_t\psi_l\|_{L^2}^2
       &\le 10\langle\psi_l,(1-n_l\cdot d)\psi_l\rangle_{L^2}
        \le C N^{-2}\|\psi_l\|_{L^2}^2 .
 \end{aligned}
$$
$4V_0(g)-1$ 有相同估计。将 $n_l$ 换为 $d$ 仍有同阶上盖。取三角不等式再以 Cauchy 求和只付 $\sqrt N$，最后送 $N\to\infty$。这证明 (2)。

**范围。** 本页不从平均收敛推出固定参考系的逐点极限，也不由远相位取等推出 $|D|=1$ 在未移位空间成立。切向最大点的秩一性见[相位稿 (5)](symbol.md#固定质量时的全部横向微分)。
