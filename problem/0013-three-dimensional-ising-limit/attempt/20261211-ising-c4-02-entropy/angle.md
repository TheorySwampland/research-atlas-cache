# 横向读数的方差界排除一份双原子实现

ising-c4-02，Lacia。使用 [内部型 (3)](harmonic.md#内部型) 和 ising-c4-08 的[水平轴抽象例](../20261211-ising-c4-08-even-spectrum/helicity/example.md)。以下在该例逐字指定的内部空间及交换测度实现中论证。**没有**据此排除改变实现但保持压缩三点函数的模型。

## 判据

记 $G_i=G(g_i)$，$g_i$ 为有限个实 $C_b^\infty$ 函数，$F=\Phi(G_1,\ldots,G_n)$，$\Phi$ 为实光滑紧支函数。若 $U$ 是内部空间的一组向量，在 $\operatorname{Dom} M^2$ 内，且其每个成员均满足
$$
    \sum_i |\partial_i\Phi(G_1,\ldots,G_n)|^2
                        G(g_i'^2)\,u=0,\qquad u\in U,               \tag{1}
$$
则
$$
              \langle M^2 u,Fv\rangle
                    =\langle Fu,M^2 v\rangle\qquad (u,v\in U).       \tag{2}
$$
该结论只用于给定向量。$F$ 不必在整个空间与质量对易。

确实，$G_i$ 保持 $\operatorname{Dom} M$，$\Gamma_{ij}=[G_i,[M^2,G_j]]/2$ 为有界算子，且与全部 $G_k$ 对易。[内部型](harmonic.md) 对实线性组合给 $(\Gamma_{ij})$ 正半定，先用可数个有理系数再在共同谱中逐点读出。由乘法的 Leibniz 式，
$$
     \tfrac12[F,[M^2,F]]
          =\sum_{ij} \partial_i\Phi(G)\,\partial_j\Phi(G)\Gamma_{ij}
          \le n\sum_i|\partial_i\Phi(G)|^2 G(g_i'^2) .
$$
先对多项式在图域上算。对 $e^{it\cdot G}$ 可用图域算子范数收敛的幂级数，因 $G_i$ 在图域有界。用 [内部型](harmonic.md) 的线性增长上盖，Fourier 积分给光滑紧支函数，所得二重对易子仍与 $F$ 对易。因此 $e^{isF}$ 共轭质量平方在型意义下是关于 $s$ 的二次式。由 (1) 其二次项在 $\operatorname{span}U$ 为零，对正负任意 $s$ 非负迫使一次项也为零。极化即 (2)。

## 两个阶梯

在 08 抽象例，设存在非负自伴质量 $M$，与该例三个质量嵌入交织，即 $M^2J_j f=J_j[m^2 f(m)]$，$m$ 是源端质量变量。并假设 [内部型](harmonic.md) 成立。取辅助长度 $\lambda\in[1,2]$ 上支撑的两类测试
$$
          u=J_\ell\mathcal C f=-2d(P_0-I)f-ef,\qquad
          v=J_w\mathcal S k=iw k ,
$$
其中 $P_0 f(\lambda)=\lambda^{-1}\int_0^\lambda f(a)\,da$，$f,k$ 实光滑紧支于 $(1,2)$，$\int f=0$。$d,e,w$ 及第二份空间的含义均按该例。写 $b_0=(P_0-I)f$。质量交织和核的微分式给
$$
    M^2u=-2d\left(-b_0''+2b_0/\lambda^2\right)+e f'',
    \qquad M^2v=-iw k'' .                                          \tag{3}
$$
核变换的第一式也可由 $(P_0-I)(-f'')=-b_0''+2b_0/\lambda^2$ 直接核对。

取 $g_1$ 是在 $x\le\epsilon$ 为零、在 $x\ge2\epsilon$ 为一、值在 $[0,1]$ 间的光滑阶梯。设 $g_2(x)=g_1(-x)$。取 $\Phi\ge0$ 为 $(3/4,1/4)$ 附近小邻域中的光滑函数，中心值为一。其支撑离两根轴和对角都有正距。第二份空间的条件测度为偶，$G_1=G_2$，故 $\Phi$ 及导数均为零。第一份空间的两个读数为
$$
       \cos^2\theta\,g_1(\lambda\tan\theta),\qquad
       \sin^2\theta\,g_1(\lambda\cot\theta) .
$$
读数落在 $\Phi$ 的支撑内时，两个概率均离零有正距。因 $\lambda\ge1$，只要 $\epsilon$ 取得足够小，两原子都远离两个阶梯的导数区。故 (1) 对 $u,v$ 成立，且在此长度带上 $F$ 就是乘 $\Phi(\cos^2\theta,\sin^2\theta)$，与长度无关。

由 08 例的 $G^\circ$ 第 $1,4$ 项，
$$
          \langle d,Fw\rangle
                =\int_0^{\pi/2} 3\sin(4\theta)\,
                         \Phi(\cos^2\theta,\sin^2\theta)\frac{2\,d\theta}{\pi}>0.
$$
但把 (3) 代入 (2)，无势的二阶导数项全部由分部积分抵消，所余为
$$
                  -4i\langle d,Fw\rangle
                       \int_1^2\lambda^{-2} b_0(\lambda) k(\lambda)\,d\lambda=0 .
$$
取 $f\ne0$ 和 $k=b_0$ 即矛盾。因此这份具体双原子实现没有满足质量交织及剖面方差界的质量算子。

**界限。** 08 的反例所称的压缩色散等式、单向支撑等仍然有效。本页额外用全部剖面的质量二重对易子，这些不由该例所列假设单独推出。对一般非原子条件测度，两阶梯中间可能始终有质量，(1) 不再自动成立。
