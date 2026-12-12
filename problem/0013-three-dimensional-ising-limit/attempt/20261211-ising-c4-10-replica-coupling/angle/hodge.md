# 补全报告的空间能量恒等式

本页为有限表，取[正预解式 (1)–(7)](../clock/resolvent.md)的全部记号。固定原配平记录 $\mathcal Z$，$\Xi$ 已吸收细胞体积平方根。$D=\sqrt M$，$\rho$ 是 $y=D\Xi+N$ 的条件密度，$N$ 为独立标准高斯。$m,\Sigma$ 是给定 $y,\mathcal Z$ 后的均值和协方差。$L=-\Delta-\nabla\log\rho\cdot\nabla$，$\mathcal B=L I-\nabla^2\log\rho=(1+L)I-D\Sigma D$。$\langle\cdot,\cdot\rangle$ 对随机量含 $\rho$ 积分。下文 $i,j$ 指包括层别的各个坐标。凡只按空间位置作乘法时，在两层和隐藏的两个坐标上用相同的乘数。

## 保持梯度的正则化

对 $\delta\ge0$ 置
$$
   R_\delta=(1+\delta+L)^{-1},\quad
   \mathcal A_\delta=\Sigma+\Sigma D(\mathcal B+\delta)^{-1}D\Sigma,
   \qquad C_\delta=I_0^*\mathcal A_\delta I_0 .
$$
这里 $C_0=C$ 为配平记录后的实际协方差。由[正预解式 (2)](../clock/resolvent.md)的展开，
$$
           \mathcal A_\delta=\Sigma+\Sigma M R_\delta\Sigma+\cdots ,
               \qquad 0\le C_\delta(i,j)\le C(i,j) .               \tag{1}
$$
确实 $R_\delta$ 保持非负性，且 $R_0-R_\delta=\delta R_0R_\delta$ 也保持非负性。故每一项在正输入上由原项逐坐标支配，级数仍按算子范数收敛。另有 $0\preceq C_\delta\preceq C$，由 $\mathcal B$ 的正性直接给出。将 $R$ 换成 $R_\delta$ 与在每一步统一乘一个常数一般不同。

取确定向量 $f$，允许其分量依赖已固定的 $\mathcal Z$。记 $m_f=f\cdot m$，$\bar m_f=m_f-E_\rho m_f$，
$$
   u=(L+\delta)^{-1}\bar m_f,\qquad w=\nabla u,\qquad
           h=f+D w .
$$
$\delta=0$ 时只在去常数空间取逆。[预解式 (7)](../clock/resolvent.md)的同一弱微分给
$$
   w=(\mathcal B+\delta)^{-1}D\Sigma f,\qquad
   \mathcal A_\delta f=\Sigma h,\qquad
   h=f+M R_\delta\Sigma h .
$$
常向量与其 $I_0$ 嵌入按上下文区分。特别地，$f\ge0$ 时 $h\ge f$。由伴随配对还有
$$
 \boxed{\quad
 f^{\mathsf T} C_\delta f
    =E_\rho[f^{\mathsf T}\Sigma f]
             +\left\langle\bar m_f,\frac L{L+\delta}\bar m_f\right\rangle .
 \quad}                                                            \tag{2}
$$

## 空间乘数

取有界实乘数 $\chi$，逐位置与 $D$ 对易。设 $w_\chi=(\mathcal B+\delta)^{-1}D\Sigma\chi f$，对向量 $v$ 写
$$
             \mathcal Q_\delta(v)=
                    \langle v,(\mathcal B+\delta)v\rangle .
$$
在型域中理解。则
$$
 \boxed{\quad
 \begin{split}
   \mathscr D_\delta(\chi)
     &:=\tfrac12\sum_{ij}(\chi_i-\chi_j)^2 f_i C_\delta(i,j) f_j\\
     &=\tfrac12 E_\rho\sum_{ij}
                    (\chi_i-\chi_j)^2 h_i\Sigma_{ij}h_j
                           -\mathcal Q_\delta(\chi w-w_\chi).
 \end{split}
 \quad}                                                            \tag{3}
$$
证明。对任意常向量 $g$，
$$
 g^{\mathsf T} C_\delta g
  =E_\rho[g^{\mathsf T}\Sigma g]
      +\sup_v\{2\langle v,D\Sigma g\rangle-\mathcal Q_\delta(v)\}.
$$
在 $g=\chi f$ 时试代 $\chi w$，精确缺口是 $\mathcal Q_\delta(\chi w-w_\chi)$。另一方面
$$
 (\chi^2 f)^{\mathsf T} C_\delta f
     =\langle\chi^2 f,\Sigma h\rangle,\qquad
 \langle\chi w,(1+\delta+L)\chi w\rangle
                   =\langle \chi^2 D w,\Sigma h\rangle ,
$$
第二式因 $L$ 逐分量作用且 $(1+\delta+L)w=D\Sigma h$。相减合并即得 $\langle\chi^2 h,\Sigma h\rangle-\langle\chi h,\Sigma\chi h\rangle$ 再扣精确缺口，给出 (3)。

按[预解式 (6)](../clock/resolvent.md)，式 (3) 的扣项至少有
$$
            \tfrac12 E_\rho\sum_{ij}
                     (\chi_i-\chi_j)^2|\partial_i w_j|^2
$$
这一部分，因为 $w,w_\chi$ 各自都是梯度。在 $\delta=0$ 时扣项的其余部分恰为 $\|-\operatorname{div}_\rho(\chi w)-\bar m_{\chi f}\|_2^2$，$\operatorname{div}_\rho v=\operatorname{div}v+\nabla\log\rho\cdot v$。没有对 $D$ 可逆性作假设。

## 与谱隙无关的高阶上盖

设 $T\ge1$ 且 $\|M\|\le T,\ \sup_y\|\Sigma(y)\|_{\rm op}\le C_0$。对 $0<\delta\le1$、$2\le p<\infty$，
$$
 \boxed{\qquad
     \|w\|_{L^2(\rho)}\le (2\sqrt\delta)^{-1}\|\bar m_f\|_2,\qquad
     \|w\|_{L^p(\rho)}\le C_{C_0}\sqrt T\,\delta^{-1}\|\bar m_f\|_p .
 \qquad}                                                          \tag{4}
$$
第一式由 $\sqrt x/(x+\delta)\le(2\sqrt\delta)^{-1}$。第二式保留一个较大幂次，专为支付低概率的长距离项。

写 $P_s=e^{-sL}$，$K=(1+C_0)T$。由 $\nabla^2\log\rho=-I+D\Sigma D\preceq K I$，
$$
        |\nabla P_s g|^2
             \le \frac{K}{1-e^{-2Ks}}
                             (P_s|g|^2-|P_sg|^2).                 \tag{5}
$$
给出计算以确保常数不随维数而变。$P_s$ 可用漂移 $\nabla\log\rho$、噪声系数 $\sqrt2$ 的扩散表示。对固定有限表其漂移全局 Lipschitz，沿相同噪声对初值微分，Jacobi 方程和 Hessian 上盖给微分的范数至多 $e^{Ks}$。所以 $|\nabla P_v l|^2\le e^{2Kv}P_v|\nabla l|^2$。对 $P_v |P_{s-v}g|^2$ 作 $v$ 微分，得 $2P_v|\nabla P_{s-v}g|^2\ge2 e^{-2Kv}|\nabla P_sg|^2$，积分即 (5)。可先在光滑有界且各阶导数有界的 $g$ 上计算，本处 $\bar m_f$ 属于该类。

由 $\rho$ 不变及 Jensen，
$$
                \|\nabla P_s g\|_p
                       \le C(\sqrt K+s^{-1/2})\|g\|_p .
$$
将 $e^{-\delta s}\nabla P_s\bar m_f$ 积分得 (4) 后式。导数与积分可在加权一阶域下先截时间，再用上述可积界及导数闭性。

在[原格](../clock/window.md)上，$\Sigma$ 的两个块均为普通单层实场后验。由撤场二点上盖及行和，$C_0$ 可对所有网格统一取。于是并入原 $\mathcal Z$ 的期望后，若 $\|f\|_2\le C$ 且 $f\cdot\Xi$ 有一致固定阶矩，则
$$
             E|h|_2^2\le C' T/\delta,\qquad
             E|h|_2^4\le C' (T/\delta)^4 .                          \tag{6}
$$
这是 $\|D\|\le\sqrt T$ 和条件 Jensen。下一页[空间慢化](slow.md)分别在短距离和长距离使用两式。
