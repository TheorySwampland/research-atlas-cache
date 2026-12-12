# 负实支上逐段计数与外标积分

ising-05 · Lacia。候选。沿用 01 [各负水平 (1)–(4)][level]、[剩余谱 (1)–(3)](residue.md)及其引用的原格和切线输入。这里固定题定三维最近邻单位耦合、临界零场无限自由原格的非负非零有限表 $v,f$，或任一实际磁切线上的非负非零有界紧支体窗。取 $F(v)<1$。下文消去零谱质量时要求两窗支撑有正距离，在原格可免。

记 $M,H$ 为配分与远磁分子，沿正射线写
$$
 J(z)=H(zv)/M(zv),\quad h(z)=D_fJ(zv),\quad
 q(z)=-D_f\log M(zv),\quad p=|v|,\quad m=|f|,
 \qquad U_a(z)=q(z)-\frac{h(z)-m}{J(z)+az}.
$$
沿 $f$ 取导时在剂量 $zv$ 上加 $tf$，不乘 $z$。取 $0<x\le1$，$j=J(x)$。置
$$
 \mathcal N=\{\rho>0:M(\rho v)\ne0,\ J(\rho)<0\},\qquad
 a(\rho)=-J(\rho)/\rho,\qquad K_x(\rho)=\frac{2x}{\rho(\rho^2-x^2)} .
$$

## 两个积分

对任何非负 Borel 函数 $b$ 有
$$
 \boxed{\begin{aligned}
 \int_{\mathcal N}K_x(\rho)b(a(\rho))\,d\rho
    &=\frac1x\int_0^\infty b(a)
           \left(\frac1{p+a}-\frac1{j/x+a}\right)da,\\
 \int_{\mathcal N}K_x(\rho)b(a(\rho))[h(\rho)-m]\,d\rho
    &=\int_0^\infty b(a)\left(q(x)-\frac{h(x)-m}{j+ax}\right)da .
 \end{aligned}}                                                     \tag{1}
$$
两式均按非负积分理解。第一式不依赖 $f$。第二式的 $h(\rho)$ 是原模型过根后的真实远磁响应，未把 $M$ 换成绝对值。

先证明 01 [水平 (2)–(4)][level] 两份分式均无额外线性项。写 $Q(t)=J(\mathrm i t)/\mathrm i$ 为实正窗的远磁化，$t>0$。由 GKS、GHS 和送远，$Q(t)\ge Q(1)>0$ 对 $t\ge1$，且 $0\le h(\mathrm i t)\le m$。另有 $|q(\mathrm i t)|\le C_{v,f}$。在原格直接用单站绝对值，在实际切线上把内支撑全钉正，外探针处仍有固定厚度的无源邻域，故格上磁化至多为该宽度的二点根乘绝对常数。按[外窗的换算](residue.md#连续读法)即得与 $t$ 无关的界。以上各步先固定 $t$ 再取极限。故
$$
       \lim_{t\to\infty}\frac{U_a(\mathrm i t)}{\mathrm i t}=0,
 \qquad
       \lim_{t\to\infty}\frac{1}{\mathrm i t}
       \left(\frac1{(p+a)\mathrm i t}
                         -\frac1{J(\mathrm i t)+a\mathrm i t}\right)=0
                    \qquad (a\ge0).
$$
第一式用正谱的有界收敛，第二式用去掉零极的奇 Pick 分解，分别消去零谱质量与线性项。由此对每个固定 $a\ge0$ 得
$$
 \begin{aligned}
 \sum_{J(\rho)=-a\rho,\ \rho>0}
     \frac{2x}{(\rho^2-x^2)(J'(\rho)+a)}
       &=\frac1{x(p+a)}-\frac1{j+ax},\\
 \sum_{J(\rho)=-a\rho,\ \rho>0}
     \frac{2x[h(\rho)-m]}{(\rho^2-x^2)(J'(\rho)+a)}
       &= U_a(x).
 \end{aligned}                                                       \tag{2}
$$
$J'(\rho)=D_vJ(\rho v)\ge p$，$h(\rho)\ge m$。固定试验的 $M,H$ 无公共实根，$J$ 的正极点简单。每枚正极点 $\alpha_i$ 刚过后 $J$ 从负无穷上升至零，记该零点为 $\beta_i$。后续若无另一极点仍有零点，由导数下盖可知。故 $\mathcal N$ 是不交区间 $(\alpha_i,\beta_i)$ 的并。每段上 $a$ 从正无穷严格降至零，
$$
                     -a'(\rho)=(J'(\rho)+a(\rho))/\rho .
$$
按段换元，对非负项用 Tonelli，即得 (1)。没有把两份不同磁窗的负支预先配对。

## 水平带与剂量矩

记 $\rho_i(A)\in(\alpha_i,\beta_i]$ 是第 $i$ 段上 $a=A$ 的点，$\rho_i(0)=\beta_i$，$\rho_i(\infty)=\alpha_i$。任取 $0<A<\infty$，
$$
 \boxed{\begin{aligned}
   \sum_i\log\frac{1-x^2/\beta_i^2}{1-x^2/\rho_i(A)^2}
     &=\log(1+A/p)-\log(1+Ax/j),\\
    \sum_i\int_{\rho_i(A)}^{\beta_i}K_x(\rho)[h(\rho)-m]\,d\rho
     &= A q(x)-\frac{h(x)-m}{x}\log(1+Ax/j).
 \end{aligned}}                                                     \tag{3}
$$
第一式用 $\partial_\rho \log(1-x^2/\rho^2)=xK_x(\rho)$。令 $A\uparrow\infty$，整组负支的 $K_x$ 长度恰为 $x^{-1}\log(j/(xp))$。第二式除以 $A$ 的极限为 $q(x)$。两式对有限的参数区间也可直接作差。

取每个整数 $k\ge0$。将 (3) 的第一式在原点按 $x^{2k+2}$ 取系数，得到
$$
  \sum_i\frac{\rho_i(A)^{-2k-2}-\beta_i^{-2k-2}}{k+1}
    =[x^{2k+2}]\log\frac{1+A/p}{1+Ax/J(x)} .                       \tag{4}
$$
$A=\infty$ 时右边用 $\log(J(x)/(xp))$。这是内窗配分及磁分子全部正倒根幂和之差的计数，左边均按相邻单根配对。相应地
$$
 \int_{\mathcal N}\frac{2 b(a(\rho))[h(\rho)-m]}{\rho^{2k+3}}\,d\rho
                   = \int_0^\infty b(a)[x^{2k+1}]U_a(x)\,da.         \tag{5}
$$
两式可先对有界有限支撑的 $b$ 逐项积分，因正谱展开在 $x=1$ 已有限，再取非负单调极限。特别 $k=0$ 的 (5) 由 [水平 (2)][level] 给出密度 $(p L_*+aG_{vf})/(p+a)$，$L_*$ 由[短对 (3)](residue.md)控制。

## 在分离列上的计费

取[内根 (1)](collar.md)的全部假设与同一份 $v,f$，仍用 $x=1$，$T=J(1)$。设 $d=\omega G_{vf}/U_0(1)<1$，$\omega>1$。只在 $\mathcal N_d=\mathcal N\cap\{1-\rho^{-2}\le d\}$ 读 $h$。对每个 $0<A<\infty$ 及实 $s\ge1$，
$$
 \boxed{\quad
   \int_{\mathcal N_d\cap\{a\le A\}} K_1(h-m)^s\,d\rho
      \ge
   \frac{(1-\omega^{-1})^s
      [Aq(1)-(h(1)-m)\log(1+A/T)]^s}
        {[\log(1+A/p)-\log(1+A/T)]^{s-1}} .
 \quad}                                                             \tag{6}
$$
先用各水平的谱总质量 $L_a\le G_{vf}$，故丢掉近层以外对 (2) 第二行至多损失 $G_{vf}/d\le U_a(1)/\omega$。再由 (3) 及 Hölder 得到 (6)。特别取 $A=T$ 时，方括号中的一次量至少为 $T U_0(1)$，而所用长度至多 $\log((1+T/p)/2)$。也可仅在 $T\le a\le2T$ 付费，长度至多 $\log2$，此时一次量至少为 $T q(1)/2$。

这些式子没有给出增长的根数下盖。仅一条很短的负支也可以经过全部 $a$，单独的计数和外标积分应分开使用。尚需在同一组负支上限制 $h-m$ 的可实现大小。

[level]: ../../20261211-c4-01-dilation-order/rank/level.md
