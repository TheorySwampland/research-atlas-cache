# 同一退步在两场的磁谱都由离一同阶的一段支付

Lacia，ising-max-09。候选。接[共同盒 (1)–(2)](pulse.md)、[法向平方和 (1)、(4)](square.md)（84c70d77）和[大侧反馈 (6)](feedback.md)（3209fad1）所用的单腿谱表示。下面使用完全相同的物理输入，两场的磁谱不预先逐根配对。

## 同区间

取共同盒稿的全部前提，固定 $A\ge A_0$，$P=aD$，$A_0\le a\le A$，$s$ 表 $P$ 边长。对 $U=Z,W$ 均用 $f=w|_P$。正谱 $\zeta_U$ 约定为
$$
     J_U(e^{-r} f)=\int_{[0,1]}
                   \frac{e^{-r}}{1-e^{-2r}\lambda^2}\,d\zeta_U(\lambda)
                              \qquad(r\ge0).
$$
用 $\lambda$ 表径向首根及后续各正倒根，零谱允许在零。量词先选所容许的固定例外总权 $\epsilon>0$，再选精度 $\eta>0$。在共同盒稿的固定门槛上可进一步选 $K>1$，对所有充分晚的行，除去盒权 $\omega$ 总和至多 $\epsilon$ 后，同时有
$$
  \boxed{\begin{aligned}
     &g_U(s)\,\zeta_U\{t/K\le1-\lambda\le Kt\}\asymp t e_D,\\
     &g_U(s)\int_{1-\lambda<t/K}\frac{d\zeta_U}{1-\lambda}
                     +g_U(s)\int_{1-\lambda>Kt}
                              \frac{t}{(1-\lambda)^2}\,d\zeta_U
                                      \le\eta e_D .
  \end{aligned}}                                                   \tag{1}
$$
常数允许读 $\epsilon,\eta,A$。相同结论也适用于在小侧取原来的 $z|_P$。每个保留盒两场磁谱在所列区间均有质量，不要求两场给出同一排名、同一根数、同一谱质量或一枚单根已承担这些量。

## 同时看两次额外的退步

先按共同盒稿的条件除去至多一半例外权。以 $q=1-\lambda$ 记谱距离，$0<r\le1$。直接对每个正分式相减，
$$
    J_U(f)-J_U(e^{-r}f)
        \asymp \int\frac{r}{q(q+r)}\,d\zeta_U .
                                                                    \tag{2}
$$
$f$ 在两场都严格根前，因 (1) 前选取的盒在各自原角荷有上盖。写 $j_U(r)=g_U(s)[J_U(f)-J_U(e^{-r} f)]$，则 $j_U(t)\asymp e_D$。对所有 $0<r\le1$，
$$
                j_U(r)\lesssim d_U(P,r)\lesssim_A d_U(AD,r).
$$
第一步用两场旧荷有上盖及正系数，$d_U$ 在各自恰根表的盒限制上计算。$P$ 本身无需按格面选取。第二步由含入比较。

在 $r=t/K$ 及 $r=Kt$ 用共同盒 (4)，或按平方和 (3) 的重叠证明，分别得
$$
  \sum_D\omega_D\left(\frac{d_U(AD,t/K)}{e_D}\right)^2
        \lesssim K^{-1},\qquad
  \sum_D\omega_D\left(\frac{d_U(AD,Kt)}{K e_D}\right)^2
        \lesssim K^{-1}.                                           \tag{3}
$$
只计原保留盒且 $K$ 先固定，$Kt$ 最终小于一。$q<t/K$ 时第一份 (2) 的核至少为 $1/(2q)$，$q>Kt$ 时第二份核除以 $K$ 后至少为 $t/(2q^2)$。因而取 $K$ 大并用 (3) 在每侧同时去小份额即可得到 (1) 次行，仍对全段 $a$ 一致。$j_U(t)$ 的两个尾积分也一并受控，取实际用的误差小于所给 $\eta$ 且小于共同下盖的固定倍，剩余区间上的核与 $1/t$ 可比，得到首行。

## 加权后可以使用的阶数

令 $j$ 为 $\lfloor1/t\rfloor$ 至 $\lfloor2/t\rfloor$ 中任一整数。则在这批盒有
$$
       \boxed{\qquad
          g_U(s)\,[z^{2j+1}]J_U(z f)
                   =g_U(s)\int\lambda^{2j}\,d\zeta_U(\lambda)
                   \asymp t e_D .
           \qquad}                                                \tag{4}
$$
首行区间上一致正下盖来自 $(1-Kt)^{4/t}$。上盖用 $\lambda^{2j}\le C t^2/[q(q+t)]$ 及 (2)。每个固定 $j$ 的系数关系不够得到 (4)，这里阶数随行上升。两场 $w|_P$ 的同阶系数在双向常数内，$z|_P=w|_P/\rho$ 只多出 $\rho^{-(2j+1)}=1+o(1)$，因为 $-\log\rho=o(t)$。
