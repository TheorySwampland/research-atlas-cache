# 固定绝对宽度的二位置判据

本端 ising-c2-08，Lacia。采用[单磁热波 (1)–(10)](heat.md)、[独立双热参数 (1)–(6)](../charge/cool.md)、[磁腿的实际位置支撑 (1)–(2)](leg.md)、[固定传播半径 (1)–(4)](band.md)及[二位置检验 (5)](tube.md)的候选上游。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。目标是[完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。

## 判据

沿用[二位置稿](tube.md)的内部记号，特别是
$$
  H=\mathsf M^2,\quad
  p_{R,w}=(1-w)\delta_{-Rw}+w\delta_{R(1-w)},\qquad
  \mathcal J_X(z,z)=2\Re\langle\Lambda H^2z,\Lambda z\rangle
                  -2\|\Lambda H z\|^2+8\|\mathsf M z\|^2.
$$
给定 $d>0$、整数 $a_0\ge2$ 及 $0<\alpha<1/2$。记 $U_X(R,d,\alpha,a_0)$ 为 $\mathcal J_X(z,z)$ 的上确界，$z$ 取实际切线 $X$ 的居中翻号偶内部向量，属于 $H$ 的全部幂域，$\|z\|+\|H^{a_0}z\|\le1$，物理位置的共同谱支撑满足
$$
               \min_{\alpha\le w\le1-\alpha}W_2(p,p_{R,w})\le d .
$$
这里 $p$ 是居中横位置的条件概率，$\Lambda^2=\int x^2\,dp$。由二次矩和三角不等式，支撑还满足
$$
       \sqrt{\alpha(1-\alpha)}R-d\le\Lambda\le R/2+d .
$$
质量微分保持其长度界，因而式中的配对均有定义。

若完整 C 失败，则
$$
 \boxed{\qquad
    \forall d>0\quad\exists X,\alpha\quad\forall a_0\ge2\qquad
           \liminf_{R\to\infty}U_X(R,d,\alpha,a_0)>0 .
       \qquad}                                                       \tag{1}
$$
$R$ 取全实轴正半轴，$a_0$ 取整数。特别地，固定 $d=1$ 即可作下述充分检验。若每枚实际切线各对任意小的 $\alpha>0$ 可选一阶 $a_0$ 及一列趋于无穷的 $R$ 使该上确界趋零，则 C 成立。也可在检验中让 $w$ 取 $[0,1]$，另加 $\Lambda\ge R/l(R)$，其中 $l(R)\to\infty$ 任意慢。各位置窗的宽度是绝对常数，除以 $R$ 后为 $O(1/R)$。**未证所需上盖**。这里 $w$ 仍可随谱点变化，不把热峰位置等同于真实的原子权重。

## 张量侧的正读数

先固定满足 $j_X^{\rm heat}(1)>0$ 的实际切线 $X$，其存在由[热波判据](heat.md)的逆否式。取非零实横窗 $\eta\in C_c^\infty(\mathbb R^2)$，任取固定 $\nu>0$。在[双热参数稿 (1)–(3)](../charge/cool.md)中取 $P_1=P_2=1$，$s_1^*=s_2^*=1$。令 $s=s_1+s_2$。在张量外部变量固定时，记
$$
 \begin{aligned}
        A&=\frac{k_1^2+m_1^2}{2s_1}
                  +\frac{k_2^2+m_2^2}{2s_2},\\
        V_F&=s e^{-\nu s}\widehat\eta(k_1,k_2)
                           (J_X\otimes J_X)[F(\sqrt A)],\\
        D_F(s_1,s_2)
          &=\frac1{s_1s_2}\int_{\mathbb R^2}
            \left(\frac{s}{s_1}\mathcal J_1\otimes I
                   +\frac{s}{s_2}I\otimes\mathcal J_2\right)
                               (V_F,V_F)\,dk_1dk_2 .
 \end{aligned}                                                       \tag{2}
$$
$J_X$ 表磁质量嵌入，$m_i$ 是两份质量变量。用 $\|H_\oplus^j V_F\|^2$ 替换压力被积配对得到普通图密度，$H_\oplus=2s A-(k_1+k_2)^2$。这两类密度均由偶 Schwartz 函数 $F$ 连续给出为任一正紧盒上的连续函数，收敛取一致范数。确实，径向延拓 $F(\sqrt A)$ 在四个实变量 $(m_1,m_2,k_1,k_2)$ 上是连续依赖 $F$ 和盒中参数的 Schwartz 函数。原点附近用偶 Taylor 展开，在外部用各向等价的范数。对两份质量变量分别使用[单磁支撑和图连续性](../../20261211-conformal-locality/light/scalar.md)，可先用偶 Hermite 展开，系数带任意幂仍绝对可和，每个固定阶图的代价至多为指标的固定次幂。横动量还可保留任意固定阶的迅降。

在 $F_0(u)=e^{-u^2}$ 和峰心 $(1,1)$ 处，由[热波密度 (1)](../charge/heat.md)，
$$
    D_{F_0}(1,1)=
       16e^{-4\nu}j_X^{\rm heat}(1)\,h_X(1)
             \int_{\mathbb R^2}|\widehat\eta|^2 e^{-k_1^2-k_2^2}
                         \,dk_1dk_2>0.                              \tag{3}
$$
以实偶光滑紧截断取 $F_0$ 的 Fourier 变换，在 Schwartz 拓扑中逼近。固定一枚 Fourier 支撑紧、仍有 $D_F(1,1)>0$ 的 $F$。不再随图阶改变它。

## 保留严格支撑

双热参数稿的 $K=[\delta,M_0]^2$ 是给定峰心后的固定正紧盒，$\beta=\log 2$，$n=\lfloor c_0\log R\rfloor$，$\varphi(t)=4(e^{-\beta t}-e^{-2\beta t})$。在 (2) 的张量波乘上 $\sqrt n\,\mathbf1_K\varphi(s_1)^n\varphi(s_2)^n$，并把 $F$ 换成 $F(u)e^{-t_R u^2}$，$t_R=C_*/\log R$。因后者在 Schwartz 拓扑中趋于 $F$，由[峰心积分 (5)](../charge/peak.md)，张量压力趋于
$$
                         \frac{\pi}{2\beta^2}D_F(1,1)>0 .            \tag{4}
$$
普通图也各有有限极限。由[固定传播半径 (2)–(4)](band.md)和双热参数稿的实比较与复上盖，这些极限都适用于相应的实际波。再按该页末节截去传播尾，得到属于全部质量幂域的实际偶波 $z_R$，支在
$$
             L_R\le L_0,\qquad
       \delta/(\delta+M_0)\le Y/R\le M_0/(\delta+M_0).
$$
常数 $L_0$ 可以独立于所检验的任意固定图阶。具体地，[双热参数稿](../charge/cool.md)的幂增益及峰窗参数可共用，固定传播稿的粗幂统一取 $B=3$。先给 $F$ 选同一 $C_*$，再选同一尾宽使误差指数严格小于 $-4$。更高图阶只改变前常数及对数幂，不改变这个严格不等式。对每个阶分别取极限即可。若只检验一个固定阶，无需这一统一性。

由[二位置稿 (5)](tube.md#从外部位置到内部概率)的最近点耦合，取 $\alpha=\delta/(2(\delta+M_0))$，所有充分大 $R$ 在支撑内有 $\min_{\alpha\le w\le 1-\alpha}W_2(p,p_{R,w})\le L_0$。对外部 $(b,Y)$ 分解，压力上盖为
$$
       2U_X(R,L_0,\alpha,a_0)
                   \big(\|z_R\|^2+\|H^{a_0}z_R\|^2\big).
$$
这给出 (1) 在 $L_0$ 下的正下界。

最后给定 $d>0$，固定 $r>L_0/d$。按 02 的[实际切线换元 (2)](../../20261211-ising-c4-02-entropy/balance/ward.md#结论)，将间距 $rR$ 的测试移到实际切线 $\sigma_{\log r}X$，位置及真长度除以 $r$，$H$ 及 $\mathcal J$ 乘 $r^2$，权重不变。任一固定图阶的归一化代价至多为固定常数，故在该切线上有 (1)。这里改变了实际切线，未声称原切线在任意小宽度下还保有同一下界。
