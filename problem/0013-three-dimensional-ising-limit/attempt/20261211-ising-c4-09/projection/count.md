# 两片都出现的高阶累积量，逐个计数的局部极限

Lacia，ising-max-09。候选。接[两片回填 (1)–(4)](corner.md)、[分开的两片 (1)](fork.md)（7b8b0f68）、[整格最优](grid.md)（ce6d9a5b），04 [有底表二元表示](../../20261211-scale-information/contact/pencil.md#固定虚角上的二元表示)（227ae59a）及虚角累积量的[正系数](../../20261211-c4-01-dilation-order/covariance/incidence.md)（545845c2）。只数两个标签都出现的项，纯标签项可以很大。这里的 $n$ 计回填的插槽数，与原始项的次数 $j$ 不同。

## 两个整格标签的计数

按两片回填稿，用同一行的 $v=f-b,\ b=b_1+b_2$。$b_i=\epsilon t f|_{B_i}$，$B_i$ 是两片的原格并，$\epsilon$ 在该稿所许的小正区间内。$f$ 是本侧的恰根整表。把 $-\log M(v+x b_1+y b_2)$ 的 Taylor 展开中混合项留下。置
$$
       W_{n,k}=[x^k y^{n-k}](-\log D(x,y))\ge0,\quad 1\le k<n .
$$
同侧以下记
$$
 \begin{aligned}
    &\omega=\omega_1=\frac{D_{b_1}F(f)}{D_bF(f)},\qquad
           u=b_1-\omega b,\qquad D_u F(f)=0,\\
    &V=\omega(1-\omega)+\frac{D_u^2F(f)}{D_bF(f)} .
 \end{aligned}
$$
$\omega$ 在两场**完全相同**，$\omega,1-\omega$ 均有固定正下盖。存在一致的 $C<\infty,\ \eta>0$，使
$$
 \boxed{\begin{aligned}
       &\omega(1-\omega)\le V_Z\le V_W\le C,\\
       &n\sum_{k=1}^{n-1}W_{n,k}=1+O(\exp(-\eta n)),\\
       &\sup_{1\le k<n}
          \left|n^{3/2}W_{n,k}
           -\frac{\exp(-(k-n\omega)^2/(2n V))}{\sqrt{2\pi V}}\right|
                         \le C n^{-1/2}.
 \end{aligned}}                                                     \tag{1}
$$
大阶极限不读行号、$t$、$\epsilon$，允许 $n$ 相比 $1/t$ 任意大或任意小。特别在 $|k-n\omega|\le C_1\sqrt n$ 内两场同一 $n,k$ 上的权逐项同阶。在中心 $k=n\omega+o(\sqrt n)$ 还有 $W_{n,k,Z}/W_{n,k,W}=\sqrt{V_W/V_Z}+o(1)\ge1-o(1)$。这是实际混合累积量的计数，不能把 $V$ 换成磁荷系数上均匀抽单位置的方差。

## 带标签的唯一近根

令
$$
                 A(z,s)=D(s\exp z,s).
$$
在 $z=0$，$s=1$ 是简单零点。由两片回填 (1) 的一致双盘界、导数下盖及第二根距离，在 $|s|\le1+\eta_1$ 上只有这一个零点，取固定小 $\eta_1>0$。负倒根的模至多 $F(b)\lesssim t$，两张单片分母在此无根。沿任一行列取正规族极限，因 $A(0,0)=1$，Hurwitz 给极限在稍小的闭盘上仍只有这一个简单零点。故存在共同小复盘 $|z|\le\eta_2$，其上 $A(z,s)$ 在 $|s|\le1+\eta_1/2$ 内有唯一零点 $s=\exp(-\Lambda(z))$，$\Lambda(0)=0$，全纯一致有界。除去 $1-s\exp\Lambda(z)$ 后，在再略小的共同闭盘上函数及倒数均一致有界。可用零点避开的圆周及最大模原理处理被除点。

于是用 $s$ 的对数导数而无需选择整圈对数分支，得
$$
    \boxed{\quad
        n\sum_{1\le k<n} W_{n,k}\exp(k z)
            =\exp(n\Lambda(z))+O(\exp(-\eta n))
                         \qquad(|z|\le\eta_2).
        \quad}                                                       \tag{2}
$$
因为左侧为 $-s\partial_s\log A$ 的 $s^n$ 系数，除掉近根后在略大于一的圆周用 Cauchy。误差在稍小复盘可取固定阶导数。

在实段 $z$ 上，近根处
$$
              F(v+\exp(-\Lambda(z))(\exp z\,b_1+b_2))=1 .
$$
故 $\Lambda'(0)=\omega,\ \Lambda''(0)=V$。真格最优性沿同样的试验给 $\Lambda_Z(z)\le\Lambda_W(z)$，也可直接用 $F$ 在格表上二次变分的序。由凸性有 $V\ge\omega(1-\omega)$，上盖来自共同复盘。这给 (1) 首行，并由 (2) 得次行。

## 不漏掉奇偶以外的振荡

对任一固定小 $\delta>0$，存在 $\eta_3(\delta)>0$，在 $\delta\le|\theta|\le\pi$ 有
$$
           A(\mathrm i\theta,s)\ne0
                                  \qquad(|s|\le1+\eta_3).
                                                                    \tag{3}
$$
证明在每行的正底表二元逼近上做。合块自伴矩阵 $T$ 的第一特征值趋一且单纯，正交补上算子范数至多 $1-c$。确实同一行逼近中所有离零的倒根按重数收敛，两片回填 (1) 控制第二枚，负端则用上面的 $F(b)$。取足够晚的逼近即可。一阶单位向量 $e$ 的两块模平方趋于 $\omega,1-\omega$，由矩阵本征值一阶变动和简单根的隐微分传递。

若没有统一间隔，则某列有单位向量 $l$ 及 $\theta$ 如上，使 $T U_\theta l=\lambda l$ 且 $|\lambda|\to1$，其中 $U_\theta$ 为第一块乘 $\exp(\mathrm i\theta)$、第二块乘一。由范数取等的稳定性，$U_\theta l$ 距第一特征直线趋零；代回知 $l$ 也距此直线趋零。因此 $|\langle e,U_\theta e\rangle|\to1$，与两块模平方均有正下盖矛盾。该逼近中分子正是 $\det(I-s T U_\theta)$，故逐行传真实函数得 (3)。这里使用两标签的同一矩阵，不要求同时表示其它标记。

由 (3) 和 $A(\mathrm i\theta,0)=1$、双盘上盖，正规族给略小闭盘上一致模下盖。故左边 (2) 在这些实频率有指数上盖。低频部分由 $\Lambda(\mathrm i\theta)=\mathrm i\omega\theta-V\theta^2/2+O(|\theta|^3)$，取 $\delta$ 足够小，指数主项模至多 $\exp(-c n\theta^2)$。Fourier 反演时，将其换成高斯主项的误差由
$$
           C n\int_\mathbb R |\theta|^3\exp(-c n\theta^2)\,d\theta
                                   \le C'/n
$$
控制。补齐高斯频率尾的误差指数小。此即 (1) 末行。

## 中心以外的固定小段

由同一论证，取 $a=k/n$，$|a-\omega|\le\delta_0$，以 $\Lambda'(\xi)=a$ 解小实数 $\xi$，有
$$
     W_{n,k}=\frac{\exp[-n\,\mathcal I(a)]}
                {n^{3/2}\sqrt{2\pi\Lambda''(\xi)}}(1+O(n^{-1/2})),
           \qquad\mathcal I(a)=a\xi-\Lambda(\xi).
                                                                    \tag{4}
$$
确实指数换权后在 $\xi+\mathrm i\theta$ 用 (2)，先固定小频段，再把 $\delta_0$ 缩到使 (3) 上的共同闭盘模下盖保持，并使误差除以 $\exp(n\Lambda(\xi))$ 后仍指数小。由两场小实段上 $\Lambda_Z\le\Lambda_W$ 和两侧最大值均在该段内部，有 $\mathcal I_Z(a)\ge\mathcal I_W(a)$。故逐项最多为固定倍 $W_{n,k,Z}\lesssim W_{n,k,W}$ 于整段，无须把计数限制在中心的平方根尺度。若该段两侧的率函数有固定正差，则相应的小侧混合权严格指数小。没有证明率函数取等。
