# 有孔删图上的混合四点下盖

本端 `ising-c4-01`。有限图候选。主要用[双流完全单调性][delete]、[正实部的离散表示 (2)][odd]和李–杨实根性。意图是去除[方差有界分解](profile.md)中的二阶限制，在有孔删图中以少数长腿试验代替方差试验。

## 结论

任意有限零场铁磁 Ising 图，非负权 $f,g$。记 $V(f,g)=E[\sigma(f)\sigma(g)]$，
$$
    m_g(s f)=E_{s f}\sigma(g),\qquad
    S_p(f)=\sum_{j\ge1}\lambda_j(f)^p ,
    \qquad U(f,f,g,g)=-\tfrac12\kappa_4(f,f,g,g).
$$
取固定偶整数 $p\ge4$。若有常数 $c,C,B>0$ 使
$$
         c\le V(f,g)\le C,\qquad
         \sup_{s\ge0}m_g(s f)\le C,\qquad S_p(f+g)\le B ,
$$
则存在只依赖这些常数及 $p$ 的 $\eta>0$ 使
$$
                    \boxed{ U(f,f,g,g)\ge\eta .}                    \tag{1}
$$
各自的 $V(f,f),V(g,g)$ 均不要求有上盖。此处不限图的孔、长边或连通性。当两枚源支在两个有相对距离的盒中，钉正第一盒后对第二盒的磁化上盖即可给出实场饱和条件。

## 去掉有限个低阶项

令 $P_{2j}(u)$ 是 $-\log M(u)$ 在原点的 $2j$ 次齐次项，其中 $M(u)=E e^{i\sigma(u)}$。由李–杨乘积，
$$
          P_{2j}(u)=S_{2j}(u)/j\quad(u\ge0),\qquad
          A(u)= M(u)\exp\left\{\sum_{2j<p}P_{2j}(u)\right\}.
                                                                    \tag{2}
$$
求和只取 $j\ge1$。给定固定个数的非负方向 $f_1,\dots,f_d$，只要 $S_p(\sum f_i)\le B$，则 $A(\sum z_i f_i)$ 在每个复紧集有共同上盖。对 $0\le a_i\le1$，沿 $u=\sum a_i f_i$ 的径向乘积有
$$
        |A(tu)|\le \exp(C_p B|t|^p).
$$
逐根使用 $|(1-w)\exp(\sum_{1\le l<p/2}w^l/l)|\le e^{C_p|w|^{p/2}}$，并用正窗根单调即可。于是 $A$ 的 $k$ 次齐次部分在实单位立方的模至多 $e^{C_p B R^p}R^{-k}$，任意 $R>0$。将这枚多项式延到复单位多圆盘至多损失 $C_d^k$。例如逐坐标在 $0,1/k,\dots,1$ 插值，每个坐标的 Lagrange 基函数的模之和至多 $4^k k^k/k!\le(4e)^k$。取 $R$ 为所需复半径的充分大固定倍，几何求和得上盖。形式上 $k=0$ 单独取一。因此可在有限个复方向上抽取局部一致的整函数极限，常数项仍为一。

## 残量和平方项不能分开消失

反设 (1) 失败。取一列 $U_n(f_n,f_n,g_n,g_n)\to0$。下文省去窗的下标，记
$$
    A_n(z,w)=A(z f+w g),\quad
    a_n(z)= -\partial_w\log M(z f+w g)|_{w=0},\quad
    b_n(z)=-\partial_w^2\log M(z f+w g)|_{w=0}-V_n(g,g).
$$
取 $A_n\to A_*$，$A_*(0,0)=1$。在 $A_*(z,0)\ne0$ 的紧集上，$a_n,b_n$ 除了有界次数的多项式外都已收敛，由 (2) 给出。多项式的系数亦有界。确实 $a_n(-is)=-i m_{g}(s f)$，在 $s>0$ 上有界，且
$$
   0\le -b_n(-is)
       =V_n(g,g)-\operatorname{Var}_{sf}(\sigma(g))
       \le s^2 U_n(f,f,g,g).
                                                                    \tag{3}
$$
这是[双流完全单调性][delete]在 $s^2=0$ 处的切线界。取足够多个互异 $s>0$ 作插值即可，因为 Lee–Yang 和 Hurwitz 保证这些点上 $A_*(z,0)\ne0$。再取子列，$a_n,b_n$ 分别在分母离零处局部一致收敛到亚纯函数 $a,b$。由 (3) 及解析延拓，$b$ 恒为零。

若 $z_0$ 是 $A_*(z,0)$ 的实零点，设重数为 $m\ge1$。围以固定小圆，按 $A_*(z,w)$ 在其中的全部 $z$ 根定义对称幂和
$$
                      L_j(w)=\sum_{i=1}^m(z_i(w)-z_0)^j .
$$
当 $w$ 足够小时全纯，按重数计。实 $w$ 时所有这些根都为实。事实上各近似 $t\mapsto M(t f+w g)$ 由正方向的李–杨性只有实根，$f$ 的零坐标先作正扰动，且小圆边界不为零排除恒零。传极限亦然。考察 $-\partial_w\log A_*(z,0)$ 和 $-\partial_w^2\log A_*(z,0)$ 的 Laurent 展开。第一式在 $z_0$ 的残量是 $L_1'(0)$，第二式的双极系数是 $L_2''(0)/2$。这是将局部零点乘积的对数在所取圆周上展开，也可直接用辐角原理。所去掉的多项式不影响这两项。因为 $b=0$，有 $L_2''(0)=0$。实 $w$ 时 $0\le L_1(w)^2\le m L_2(w)$，且 $L_2(0)=L_2'(0)=0$。故 $L_1'(0)=0$。

另一方面，[正实部表示][odd]给
$$
                  a_n(z)=\int\frac{z}{1-\lambda z^2}\,d\rho_n(\lambda),
       \qquad
         \|\rho_n\|=V_n(f,g)\in[c,C].
$$
对有限图只要将所引稿的单站分式按 $g$ 求和再换成角变量即可。正测度支撑在零与各 $\lambda_j(f)^2$ 上。由 $S_p(f)\le B$，取弱极限 $\rho$ 后，除零外支撑只能在 $1/z_0^2$ 这些离散点上。因为任何紧正区间内的对应根都来自 $A_n(z,0)$ 的有界根，且局部根数有界。上一段的残量全为零，故 $\rho$ 只能是零处的质量，$a(z)=z\|\rho\|$。这与 $|a(-is)|\le C$ 在全部 $s>0$ 上成立且 $\|\rho\|\ge c$ 矛盾，证得 (1)。

## 单色删除的损失

固定四枚标签，允许重合。对三种配对 $\pi=(ij)(kl)$，记 $B_\pi=G(i,j)G(k,l)$。记 $A_\pi$ 为一份四源电流的两个带标分量恰按 $\pi$ 分开的总权，除以无源配分。写 $L_\pi=B_\pi-A_\pi$，$U=-\kappa_4(i,j,k,l)/2$。则
$$
               0\le L_\pi\le U,\qquad
               \sum_\pi L_\pi=2U+A_{\rm all},                     \tag{4}
$$
其中 $A_{\rm all}$ 是单色四源全连权。第一项非负由先揭单色 $ij$ 分量 $K$ 得
$$
              A_\pi=G(i,j)\, E^{ij}_{\rm single}G_{\Gamma-K}(k,l).
$$
以总权解释零二点。再添一份独立无源电流，只会减少分离权，而两色完整记录的分离权为 $B_\pi-U$，见[双流分离 (3)][fusion]。最后四源总权是三种分离与全连之和，亦是 $\sum_\pi B_\pi-2U$。这给 (4)。重合标签按奇偶约化来源，但所在分量保留标签，孤点也计入。

现在 $i,k$ 按 $f$ 积分，$j,l$ 按 $g$ 积分。两种跨组配对的损失积分相同，同组配对的损失至多为 $U(f,f,g,g)$。在 $V(f,g)>0$ 时按 $f_i g_j G(i,j)$ 归一抽 $i,j$，再抽一色 $ij$ 根。对删图 $D=\Gamma-K$ 有
$$
    \boxed{\quad
       V(f,g)-E V_D(f,g)
                \ \ge\ \frac{U(f,f,g,g)}{2 V(f,g)} .
           \quad}                                                 \tag{5}
$$
因此在 (1) 的条件下有固定正量的平均损失。此处 $D$ 只删单色分量，允许随后再用第二色将若干次试验连成一枚大根。

[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[fusion]: ../../20261211-tangent-uniqueness/higher/fusion.md
