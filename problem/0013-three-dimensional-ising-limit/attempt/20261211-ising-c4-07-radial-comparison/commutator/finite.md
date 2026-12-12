# 单原子内部重数的统一上界

本端 ising-c4-07，Lacia。条件推导，采用[跨锥平移荷 (1)](charge.md)、[双无质量平移 (2)–(4)](pair.md)、[全网图界 (7)](../chart/lift.md)以及 [02 逐切线二阶矩](../../20261211-ising-c4-02-entropy/review/orbit.md)。这里先在完整磁网工作。如原子及图界只对偶标准表示成立，则以下证明只给翻号偶的单原子重数界，右、左楔的偶算子通过标准表示忠实性提升到全网，用全网混合荷式。

## 结论

在任意实际切线 $X$ 的光向分解上，记 $\mathcal K_X^1=\ker\kappa_X$ 为内部单原子空间。则
$$
            \boxed{\quad \sup_X\dim\mathcal K_X^1<\infty .\quad}    \tag{1}
$$
若另采用[零壳排除](../massless/README.md)，对任意伸缩不变概率，几乎处处 $\mathcal K_X^1=0$。这一推论要求有限总质量，或将伸缩变换限制在保守部分。单切线 (1) 不需不变测度或零壳排除。

## 两份测试

固定 $c,d>0$，取实 $h\in C_c^\infty((-1,1))$ 非零。取非负非零 $g_+,g_-$ 光滑实紧支，分别支在 $(d+c,\infty)$ 和 $(-\infty,-d-c)$。按 $(b,Y)$ 坐标写
$$
       \xi(b,Y)=h(Y)\widehat{g_+'}(b),\qquad
       \eta(b,Y)=h(Y)\widehat{g_-'}(b),\qquad
       \widehat f(b)=\int e^{ibv}f(v)\,dv .
$$
有 $\xi,\eta\in\operatorname{Dom} b^{-1/2}\cap\operatorname{Dom} b$，且
$$
     \langle\eta,b\xi\rangle
         =-2i\|h\|_2^2\int g_-(w)g_+(v)(v-w)^{-3}\,dw\,dv\ne0.      \tag{2}
$$
用 $e^{-\epsilon b}$ 阻尼对 $b>0$ 的 $b^2 e^{ib(v-w)}$ 积分即得。固定一枚充分小的 $s>0$，使 $m=\langle\eta,b U_0(-2s)\xi\rangle$ 仍非零，$U_0$ 为[平移稿](pair.md)的自由演化。此后 $s$ 不动。

任取 $X$，取 $\mathcal K_X^1$ 中实正交单位向量 $c_1,\dots,c_n$，实结构为楔模共轭。换单位至 $X_\delta$，如[平移稿 (2)](pair.md)记对应嵌入为 $j_{\delta,i}$。相应右、左场 $R_i,L_i$ 的真空向量为 $j_{\delta,i}\xi,j_{\delta,i}\eta$。它们分别从属于 $W_{d+cy^2}$ 与其楔反射的代数。

先核实最后这句。令 $H=b(d+c(Y^2+\kappa))$，$V=e^{iH}$。$V^*j_{\delta,i}\xi$ 即在每个 $Y$ 上将 $v$ 窗左移 $d+cY^2$，新窗仍紧含正半轴，故在右楔标准实空间。具体地 $\widehat{g'}(e^z b)$ 在 $0\le\Im z\le\pi$ 是有界 Hilbert 值条带，因正支撑、近零消失与分部所得的大 $b$ 迅降，顶边正是共轭。平移后的窗按 $Y$ 有一致估计。负支撑用下半条带。故可对 $V^*j_{\delta,i}\xi$ 取右楔场，再用 $V$ 共轭，按 [08 抛物截锥 (1)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)属于所需截锥。它与 $R_i$ 同属原右楔，因 $V$ 交换 $b$，两者满足同一型的全网图界且真空向量相同，故可在共同图域上替代 $R_i$。下文直接以此共轭自伴场为 $R_i$，无需全域相等。以 $V j_{\delta,i}\eta$ 的左场及 $V^*$ 共轭同理。若只在偶标准表示上进行，取谱投影在截锥偶代数中的忠实原像。该提升保持乘积在偶空间上的作用，且保持真空向量。

## 共同向量与正交求和

记 $U(t)=e^{it a_\delta}$。取 $A_i=U(-s)R_i U(s)$，$C_i=U(s)L_i U(-s)$，正好位于[跨锥平移荷](charge.md)的两个截锥。它们满足该稿的域条件，因物理平移与 $b$ 交换。用同一枚 $q_{X_\delta}\perp\Omega$ 测试所有 $i$。可把 $q_{X_\delta}$ 的真空项直接删去，因每份实窗应力的真空期望为实数且 $C_i,A_i$ 强对易。则
$$
 \begin{aligned}
  \langle C_i\Omega,b A_i\Omega\rangle
       &=\langle j_{\delta,i}\eta,
                  b U(-2s)j_{\delta,i}\xi\rangle\to m,\\
  (1-P_\Omega) C_i A_i\Omega
       &=U(s)\, C_{11,\delta}\big(
                   j_{\delta,i}U_0(-2s)\xi\otimes j_{\delta,i}\eta
                                      \big)+o(1).                   \tag{3}
 \end{aligned}
$$
第二行把 $L_i$ 作用在 $U(-2s)j_{\delta,i}\xi$，用[平移稿 (2)–(3)](pair.md)即可。这里仅需固定 $n$ 后取极限，因此没有关于 $c_i$ 的一致速率要求。

各张量输入正交，按[最高项上界](highest.md)及 (3)，
$$
 \begin{aligned}
      n |m|&\le 2\sup_Y\|q_Y\|\limsup_{\delta\downarrow0}
                 \left\|\sum_i(1-P_\Omega)C_i A_i\Omega\right\|\\
            &\le 2\sqrt{2n}\sup_Y\|q_Y\|\,\|\xi\|\,\|\eta\| .
 \end{aligned}
$$
右端的常数与 $X,n$ 无关，证 (1)。整个证明只需一枚真实截锥荷，未将 $\delta$ 依赖的乘积向量传到另一条切线的弱极限。

## 回归

假设每一纤维 $\ker M_X=0$，只在非真空的内部表示上讨论。记 $P_X$ 为 $\mathcal K_X^1$ 的投影。可测函数
$$
          r(X)=\operatorname{Tr}(P_X e^{-M_X}P_X)
$$
由 (1) 有界。可测性可用光向分解的任一共同归一化外窗压缩后对可数正交表求和。对 $X_\lambda=\sigma_{\log\lambda}X$，内部换元给 $r(X_\lambda)=\operatorname{Tr}(P_X e^{-\lambda M_X}P_X)$。因此 $r(X_2)<r(X)$ 恰在 $P_X\ne0$ 上成立。不变概率积分给 $P_X=0$ 几乎处处。保守情形可分解成 $r(X_2)<a<r(X)$ 的可数有理门槛事件，每个事件在正整数次迭代下不再返回。这里保守性指二倍变换的保守性。未证明一般无穷 Radon 测度没有游荡部分。
