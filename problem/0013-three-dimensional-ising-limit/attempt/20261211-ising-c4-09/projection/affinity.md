# 一份回填方向的第二根隙控制整表每一枚近根的标记分布

Lacia，ising-max-09。候选。用 04 [倒剂量 (2)](../../20261211-scale-information/contact/inverse.md)（a57d5372）、[移动距离 (3)](../../20261211-scale-information/contact/offset.md)和[正底表 (4) 前一段](../../20261211-scale-information/contact/ratio.md)（2a6f0934）。下文比较的是**同场**两个不同问题的根。原表的径向第 $j$ 根不需要与其相邻的两根分开固定量。

## 一个可行的族

题定磁切线取任意正单位。$F(f)=1$，$0\ne b\le f$，$w=f-b$，$F(w)<1$。记沿正方向 $b$ 从 $w$ 出发的正倒根为 $\kappa_i$，则 $\kappa_1=1$。设 $\ell=\kappa_2<1$，若没有第二枚取零。记
$$
     \alpha=D F(f),\quad d=\alpha(b),\quad
            \nu(g)=\alpha(g b)/d .
$$
$\nu$ 是标记位置的概率，也是 $\kappa_1$ 的方向法向，因为 $F(w+b/\kappa_1)=1$。给定 $\ell<L<1$，对任意有上下正界、$\nu(r)=1$ 的位置权 $r$，有
$$
        a=\frac1{L+(1-L)/r},\qquad
                \boxed{\quad F(w+a b)\le1 .\quad}                 \tag{1}
$$
确实 $L\|a\|_\infty<1$。若 $\kappa_1^w(ab)>1$，04 移动距离 (4) 在 $c=L,k=j=1$，取移动用的权为 $a/(1-La)$，则到达首根的正向距离大于一，而上盖是 $(1-L)\nu(a/(1-La))=1$。等价地用该稿 (1) 的严格余量。正底表版本见 04 正底表稿。此论证只需已知第二根的上盖。

## 两种法向同时可读

记 $f$ 的各正倒根为 $\lambda_j$。令
$$
   \mu_j(g)=D_{gb}\log\lambda_j(f),\qquad
       p_j=\mu_j(1),\qquad \nu_j=\mu_j/p_j .
$$
另取任一非负恰根表 $f_*$，$\alpha_*=D F(f_*)$，$\mu_*(g)=\alpha_*(g b)$，$p_*=\mu_*(1)$，$\nu_*=\mu_*/p_*$。$p$ 为零时对应左端按零读。对两份概率，以 $\mathcal A$ 表示亲和度 $\int\sqrt{d\nu\,d\nu'}$。则
$$
 \boxed{\begin{aligned}
       (1-\ell)p_j\,[1-\mathcal A(\nu_j,\nu)^2]
                               &\le 1-\lambda_j ,\\
       (1-\ell)p_*\,[1-\mathcal A(\nu_*,\nu)^2]
                               &\le 1-\alpha_*(f).
 \end{aligned}}                                                     \tag{2}
$$
第一行对所有排名同时成立。第二行不需 $f_*$ 与 $f$ 的支撑相同。特别取 $f_*=f-u+s b$，$u\ge0$，$s\ge0$，则有
$$
           1-\mathcal A(\nu_*,\nu)^2\le s/(1-\ell)                 \tag{3}
$$
只要 $p_*>0$。费用按补回的实际长度计，不读 $u$ 的范数和 $d$ 的下界。

证明第一行。在 (1) 上把 $f$ 分为 $w$ 和各个 $b$ 标签，允许重叠。用 04 倒剂量 (2)，
$$
       \lambda_j\le 1-p_j+\mu_j(1/a)
                    =1-(1-L)p_j(1-\nu_j(1/r)).
$$
简单函数逼近时各标签保留，故这一步不把重叠处的剂量先合并再取倒数。第二行只用齐次凸性给 $\alpha_*(f)=\alpha_*(w+a b)+\mu_*(1-a)\le1+\mu_*(1-a)$。逐点 $a-1\ge1-1/a=(1-L)(1-1/r)$，于是同样得到
$$
           \alpha_*(f)\le1-(1-L)p_*(1-\nu_*(1/r)).
$$
对 $\nu(r)=1$ 的 $r$ 求 $\nu'(1/r)$ 的下确界恰为 $\mathcal A^2$。一面由 Cauchy，另一面以共同参照下的密度比开根后截到 $[1/K,K]$ 并归一，再令 $K\to\infty$，同样包括互相奇异的部分。最后 $L\downarrow\ell$ 得 (2)。由 $1-\alpha_*(f)=s p_*-\alpha_*(u)$ 得 (3)。

## 固定方向隙的用途

在[整数截面](integer.md)（4c9eb4af）设置中，$1-\ell$ 有统一下盖。故凡是标记质量 $p_j$ 远大于径向隙 $1-\lambda_j$ 的排名，区内位置的全变差趋近于同一 $\nu$，即使标记可以在原表的每个微格上独立选择。对任意一组排名 $I$ 求和，若 $\sum_{j\in I}(1-\lambda_j)=o(\sum_{j\in I}p_j)$，则混合位置概率也趋于 $\nu$，因为全变差距离不超过 $\sqrt{1-\mathcal A^2}$，再作加权 Cauchy 即可。没有质量条件时 (2) 保留未归一形式。

在[径向重叠 (1)、(7)](radial.md)（c745d116）的记号下，还有
$$
       0\le p_j-d w_j\le C(1-\lambda_j)
                       \qquad(j\ge2).                              \tag{4}
$$
确实 $p_j=\gamma\|P u_j\|^2$，投到 $e=P u_1/\sqrt p$ 上的贡献恰为 $d w_j$，余下用该稿 (5) 中对 $e^\perp$ 的估计，$\lambda_j\le1/2$ 时用 $p_j\le1$。故对固定一枚或有界枚可见排名，重叠在 (2) 的精度内可由其标记质量恢复。对无界枚不能直接把 (4) 的右边当成可和误差。
