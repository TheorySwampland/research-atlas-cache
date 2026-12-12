# 两个位置块的二次角调制

Lacia，`ising-02`。三维最近邻、单位耦合、精确临界、零场、无限体积自由态。采用 07 [内部转动 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/internal.md)、[乘子链 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)、02 [质量型 (1)–(3)](../review/internal.md)及其候选前提。在翻号偶、正光向动量的内部空间上工作，$M=\mathsf M>0,\ H=M^2,\ J=MS$，$S$ 为静止自旋。若使用 02 [有限窗拆回](../ray/pair.md#原测试在单条切线上的输入)的逐切线版本，以下也适用于相应的单枚实际切线。本页不使用 $d$、伸缩不变概率下的角联络、二位置支持假设或转动的全图界。

## 结果

令 $p$ 表居中位置测度的联合谱点。固定有界 Borel 集 $D\subset\mathbb R$ 及与它有正间距的 Borel 集 $D'$。取所有满足
$$
          p(D\cup D')=1,\qquad 0<w=p(D)<1
$$
的谱点，允许每块有任意个位置或连续部分。在此谱片上记
$$
       X=\frac{\int_D y\,dp(y)}{\sqrt{w(1-w)}},\qquad
                           \theta=2\arcsin\sqrt w .
$$
给定实数 $k\to+\infty$，实数 $n=n(k)$ 满足 $c k\le |n|\le Ck^2$，其中 $0<c\le C$ 固定。取实 $\psi\in C^\infty(0,\pi)$，令 $V_{k,n}=e^{ikX+in\psi(\theta)}$。对支在该谱片上的任意普通向量 $u$ 和任意有界连续函数 $F$，
$$
 \boxed{\quad
   \left\|F(M/k,S/n)V_{k,n}u
                 -V_{k,n} F(1,-\psi'(\theta))u\right\|
                                    \longrightarrow0 .
    \quad}                                                         \tag{1}
$$
等价地可先将 $M/k,S/n$ 换成 $H/k^2,J/(kn)$，右端不变。尤其 $n=k^2$ 时，$S/M^2$ 的极限读出 $-\psi'(\theta)$。取 $\psi(\theta)=\theta^2/2$，后者区分全部权重。取 $\psi(\theta)=\theta$，则整个谱片上的 $S/M^2$ 在这列波中集中于 $-1$，变换 $n$ 的符号即可取得 $+1$。

同量级 $n\asymp k$ 的位置读数相位可从 07 [振荡窗稿](../../20261211-ising-c4-07-radial-comparison/commutator/carrier.md)及其高频方法得到。本页的要点是允许角参数的频率达到径向频率的**平方**，并在只指定位置支撑的普通向量上取极限。二位置特例中，若 $D$ 只取正点则 $X=\lambda$。结果与[正时间平移稿](translation.md)互补，该稿用额外条件并允许固定径向初值。

## 局部参数与二重交换子

先将 $w$ 限在 $[\epsilon,1-\epsilon]$，最后按普通范数解除。取实光滑紧窗 $\chi$，在 $D$ 邻域恒一、在 $D'$ 邻域恒零。写 $W=p(\chi),\ Y=p(y\chi)$，将
$$
                 X=Y/\sqrt{W(1-W)},\qquad
                       \Theta=\psi(2\arcsin\sqrt W)
$$
在该权重段外作有界光滑延拓。以下两者均为固定的光滑有限读数。设 $\Gamma$ 为 $H/2$ 的二重交换子，$\mathcal B$ 为 $J$ 的二重交换子，记号和[截平稿](kink.md#记号)相同。设 $v=w(1-w)$，逐个所用谱点有
$$
  \Gamma_Y=v,\quad \Gamma_W=0,\quad
  \mathcal B(W,W)=0,\quad
  \mathcal B(Y,W)=-v,\quad
  \mathcal B(Y,Y)=(2w-1)Y .
$$
因为两剖面的导数在所用谱点的支撑上分别是 $0$ 和 $\mathbf1_D$，直接代入 07 内部转动式即得。由一阶乘子链，
$$
    \Gamma_X=1,\qquad
    \mathcal B(X,X)=0,\qquad
    \mathcal B(X,\Theta)=-\psi'(\theta),\qquad
                                \mathcal B(\Theta,\Theta)=0 .        \tag{2}
$$
第二式中来自 $Y$ 的项为 $(2w-1)Y/v$，来自 $W$ 的混合项为 $(1-2w)Y/v$，相消。

## 将普通向量换成可微测试

用[角调制稿 (2)–(3)](modulation.md#在角导数小的区域调制)的未扣均值梯度
$$
              R=p((D\Theta)^2),\qquad
              D\Theta=\Theta_W\,\chi' .
$$
令 $P=\mathbf1_{\{R=0\}}$，这是可能比目标谱片更大的投影。$R=0$ 在目标片成立，且在全部谱上有
$$
   \Gamma_\Theta\le R,\qquad
   \Gamma_R\le C_1 R,\qquad
   |\mathcal B(F,G)|\le C_1\sqrt R\quad(F,G\in\{\Theta,R\}).
$$
取实光滑紧窗 $\zeta$，在零附近为一，在 $[2,\infty)$ 为零。写 $m=|n|$，并置
$$
            U_n=e^{in\Theta}\zeta(mR),\qquad
            w_k=e^{ikX}U_n z,\qquad z\in\mathcal E.
$$
$\mathcal E$ 是 07 原测试及其光滑乘子包络，支撑无需局限在所取谱片。令 $D_k=(1+H/k^2)^{1/2}$，$\|\cdot\|_{k,*}=\|D_k^{-1}\cdot\|$。则
$$
 \boxed{\begin{aligned}
     &\|D_k^{-1}(H/k^2-\Gamma_X) w_k\|\longrightarrow0,\\
     &\left\|D_k^{-1}
        \left(J/(kn)-\mathcal B(X,\Theta)
                     -\frac{k}{2n}\mathcal B(X,X)\right) w_k
        \right\|\longrightarrow0 .
 \end{aligned}}                                                     \tag{3}
$$
式中 $H,J$ 的作用允许在质量图反对偶，$w_k\in\mathcal D$ 源自乘子链。

先列两个估计。$U_n$，以及将它对 $\Theta,R$ 的偏导除以相应 $m$ 次幂所得的一阶和二阶乘子，模一致有界，质量梯度平方至多 $C_2 m$。因为只需在 $R\le2/m$ 上计算。再乘 $e^{ikX}$ 后，质量梯度平方至多 $C_3 k^2$。这些乘子及其共轭在 $D_k$ 图上因此一致有界，由 07 [互补测试](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#迭代与光滑函数)即可。对每个固定的质量图对偶向量 $\ell$，
$$
                           \|\ell\|_{k,*}=o(k),
$$
由普通向量的稠密逼近，或对 $(1+H)^{-1/2}\ell$ 用谱支配收敛。故上述乘子乘 $\ell$ 仍为 $o(k)$。

还有 $\|M U_n z\|=o(\sqrt m)$。分别对实、虚部 $U$ 用
$$
       \|M U z\|^2=\Re\langle Hz,U^2 z\rangle+\langle z,\Gamma_U z\rangle .
$$
首项为 $O_z(1+\sqrt m)$，后项除 $m$ 后趋零，因为 $\Gamma_U/m$ 一致有界且逐点趋零。更具体地，该商只在 $R\le2/m$ 上可能非零，而 $R=0$ 处梯度平方本身为零。

## 两个算子的余项

先令 $v=U_n z$，不带径向相位。上段给 $\|Mv\|=o(k)$，故 $\|Hv\|_{k,*}\le k\|Mv\|=o(k^2)$。又
$$
             [H,X]v=U_n[H,X]z-2\Gamma(X,U_n)z .
$$
首项为 $o(k)$ 于所用对偶范数，第二项在普通范数为 $o(\sqrt m)$，由混合质量梯度的 Cauchy 界和上段的支配收敛。代
$$
             H e^{ikX}v=e^{ikX}(H+ik[H,X]+k^2\Gamma_X)v
$$
得 (3) 首行。

对 $J$ 用 07 乘子链，微分变量为 $X,\Theta,R$。零阶及一阶项在所用对偶范数合计为 $(1+k+m)o(k)$，因 $k\le m/c$，除 $km$ 后趋零。两次微分均落在 $e^{ikX}$ 的项及一次在 $X$ 一次在 $\Theta$ 的项正是 (3) 保留的两项。若一次落在 $X$、另一次落在 $\zeta(mR)$，则除 $km$ 后由 $\zeta'(mR)$ 逐点趋零和有界收敛可去。其余项除 $km$ 后的模在谱中受
$$
                C_4\,\frac{m}{k}\sqrt R\,
                          \mathbf1_{\{R\le2/m\}}|z|
$$
控制。因为 $\sqrt m/k$ 有界，且在 $R=0$ 时右端为零，同样可去。这证明 (3)。

## 联合函数与谱片

说明 (3) 何以不要求目标谱片的锐截断保持质量或转动的图。取联合谱上的两枚自伴算子
$$
                 B_k=(1+H/k^2)^{-1},\qquad
               L_k=(1+H/k^2)^{-1}J/(kn) .
$$
这里第二枚可能无界，下文改用其预解式。先由第一行及 $B_k$ 的有界性得
$$
           B_k(1+\Gamma_X)w_k-w_k\to0 .
$$
又 $w_k-e^{ikX+in\Theta}P z\to0$ 于普通范数。由 $P\mathcal E$ 在 $P$ 的像中稠密，乘子 $\Gamma_X$ 有界，对目标片上的每个 $u$ 得
$$
            B_k e^{ikX+in\Theta}u
                          -\tfrac12 e^{ikX+in\Theta}u\to0 .
$$
再置 $Q_k=\mathcal B(X,\Theta)+(k/(2n))\mathcal B(X,X)$。由 (3) 第二行得
$$
                       L_k w_k-B_k Q_k w_k\to0 .
$$
确实 $D_k^{-1}Jw_k$ 普通，故 $w_k$ 落在 $L_k$ 的谱域。以 $z$ 逼近目标片上的 $u$，有 $Pz\to u$。$Q_k$ 一致有界且在目标片为 $-\psi'(\theta)$，故上述两行给
$$
          (L_k\pm i)^{-1} e^{ikX+in\Theta}
                        \big(-\psi'(\theta)/2\pm i\big)u
                                  -e^{ikX+in\Theta}u\to0 .
$$
具体先在 $w_k$ 的等式两边加 $\pm i w_k$ 再左乘预解式，全程只用两枚有界预解式对误差的控制，最后才作 $Pz\to u$。

将这些结论反复用于目标片中乘任意有界角函数的 $u$，得 $B_k,(L_k\pm i)^{-1}$ 的所有多项式版本。故对角谱律中的 $B_k,L_k$ 联合收敛到 $1/2,-\psi'(\theta)/2$ 所给的律，先在 $[0,1]$ 乘实轴单点紧化上作连续函数逼近即可。后者的目标律无无穷点质量，且第一坐标离开零和一。用支撑在 $0<B_k<1$ 和有限 $L_k$ 的连续截断，再作变量恢复得到 (1)。向量范数版本可先对紧支截断用同一多项式逼近，再由无逃逸控制余部。最后送 $\epsilon\downarrow0$，因普通向量在所取谱片中，$0<w<1$ 的两端误差在有界函数下趋零。

**范围。** 公式不对没有正间距的分割自动成立，也没有在任意初值上给出加权自旋强矩。它允许使用指定谱片中的任何重数，没有假设质量保持两块分离条件。
