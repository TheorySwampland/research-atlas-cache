# 一枚负实场与任意虚部下的磁传递

使用[模比较 (1)–(3)](modulus.md)。取有限连通铁磁图，$G_{ij}=E_0\sigma_i\sigma_j$。令 $M(v)=Z(\mathrm i v)$，$S_i(v)=E_0[\sigma_i\sin(v\cdot\sigma)]$。在 $M(v)\ne0$ 时写
$$
       q_i(v)=S_i(v)/M(v),\qquad C_{i\ell}(v)=
                \partial_{z_i}\partial_{z_\ell}\log Z(\mathrm i v).
$$
$C_{i\ell}(v)=\partial_{v_\ell}q_i(v)$。定义 $R_{i\ell}(v)=M(v)^2 C_{i\ell}(v)$，消去分母后延拓到所有 $v$。下文 $v$ 是任意实向量，不要求在首根以前。

## 一枚实部可为负

固定 $j$，取 $u\ge0$ 且 $u_j=0$。若
$$
         h_{\hat j}=u_{\hat j},\qquad
         h_j> -\operatorname{atanh} m_j(u),
                                                                    \tag{1}
$$
则 $Z(h+\mathrm i v)\ne0$。这是在其余实部已定并要求任意虚部无零的意义下，从 $h_j=+\infty$ 降低时能到的精确门槛。确实，沿用模比较 (3) 中的 $w$，有
$$
 |w|\le\exp\{-2(h_j+\operatorname{atanh} m_j(u))\}<1 .
$$
等号门槛处取 $v=\pi e_j/2$ 就有 $w=-1$。这个门槛随其它正实部增加而降低，由 FKG 即知。

## 三站传递

任意 $i,j,\ell$ 有
$$
       \boxed{\qquad R_{i\ell}(v)\ge G_{ij} R_{j\ell}(v).\qquad}   \tag{2}
$$
先设 $M(v)\ne0$，$i\ne j$，$\ell\ne i$。对 $0<\epsilon<1$ 取
$$
    h=t e_i-(1-\epsilon)\operatorname{atanh}(G_{ij}\tanh t)e_j,
                      \qquad t>0 .
$$
因为 $m_j(t e_i)=G_{ij}\tanh t$，(1) 在此实部成立。保持其余实部，独立增大 $h_\ell$ 后 (1) 仍成立，包括 $\ell=j$。固定虚部，将 $Z(h+\mathrm i v+z e_\ell)$ 写为 $A e^z+B e^{-z}$，它在 $\Re z\ge0$ 无零，故 $\Re a_\ell(h+\mathrm i v)\ge0$。这里 $A\ne0$ 可直接由钉正 $\ell$ 后的余图验证。若 $\ell=j$，用 (1) 证明中的正支系数。若 $\ell\ne j$，在余图 $D=G-\ell$ 让 $a$ 表删去 $\ell$ 后的实场加上钉正带来的非负邻场。去掉负的 $j$ 实坐标后，每个不含 $j$ 的分量均带正场。含 $j$ 的分量上，先把 $j$ 场改回钉前的零值再加钉场，所得 $j$ 磁化不低于原图 $m_j(t e_i)$，由 FKG 的钉正单调性。故把负的实位移加回以后仍满足 (1)。若该分量只含 $j$，同样用单站公式。于是钉正系数非零。也可以仅用有限参数的 $w$ 界，在 $h_\ell\to+\infty$ 时保留 $j$ 站两项的严格模差。

当 $t\downarrow0$ 时，$a_\ell(\mathrm i v)$ 纯虚，故一次实部给
$$
        C_{i\ell}(v)\ge(1-\epsilon)G_{ij} C_{j\ell}(v).
$$
再送 $\epsilon\downarrow0$。

剩下 $\ell=i$。固定 $i$ 为正时，余图 $D=G-i$ 的实场为 $J_i$，即从 $i$ 到其余站的键表。由单站两项公式，
$$
  \frac{C_{ji}(v)}{C_{ii}(v)}
        =\Re a^D_j(J_i+\mathrm i v_{\hat i})
        \le \frac1{m^D_j(J_i)}=\frac1{G_{ij}} .                     \tag{3}
$$
确实，给定 $i$ 为正和负的两种复条件均值相差 $2\Re a_j^D(J_i+\mathrm i v_{\hat i})$，乘 $C_{ii}(v)/2$ 就是 $C_{ji}$。上盖用模比较 (6)。$C_{ii}=1+q_i^2>0$。这证明 (2) 的所有情形，$i=j$ 恒等，$M(v)=0$ 用连续性。

特别在 $M(v)=0$ 时，$R_{i\ell}(v)=S_i(v)S_\ell(v)$，故任意环面实零点的两枚法向分量满足
$$
                 G_{ij}\le S_i(v)/S_j(v)\le G_{ij}^{-1}.          \tag{4}
$$
局部一致收敛后 (2) 仍适用于无限体积中的任意有限站表。原格固定距离的 $G_{ij}$ 可直接保留，在相距宏观尺度的单站之间它会趋零。

## 归一后的键导数

写
$$
       U_{ij}(v)=\frac{G_{ij} M(v)-E_0[\sigma_i\sigma_j
                                      \cos(v\cdot\sigma)]}{S_j(v)}
                                                     \quad(S_j(v)\ne0).
$$
有
$$
        \boxed{\qquad \partial_{v_\ell} U_{ij}(v)\ge0
                            \quad(\text{所有 }\ell).\qquad}        \tag{5}
$$
这是因为 $w=v-\pi e_j/2$ 满足 $M(w)=S_j(v)$，且 $U_{ij}(v)=q_i(w)-G_{ij}q_j(w)$。故 (2) 直接给出导数。对正窗从原点向首根前移动，$U_{ij}=\partial_{J_{ij}}(-\log M)/q_j$。在首根上它等于 $H_{ij}/q_j$，此处 $H,q$ 均采用[距离稿第三行](distance.md)。从首根前到首根的单调性没有分母符号变化。

## 零场处的方向

(2) 允许看方向
$$
         h=\sum_i a_i e_i+\sum_{i\ne j} b_{ij}(e_i-G_{ij}e_j),
                     \qquad a_i,b_{ij}\ge0.                        \tag{6}
$$
若有一枚 $a_i>0$，则存在 $\delta>0$ 使 $0<t<\delta$ 时，$Z(t h+\mathrm i v)$ 对所有实 $v$ 均非零。若否，可取 $t\to0$ 及对应零点的虚部模 $2\pi$ 趋向某 $v_*$。则 $M(v_*)=0$ 且 $S(v_*)\cdot h=0$，后一式取一阶虚部即可。与 (4) 及同号性矛盾。

**不能舍去小量限制。** 两站 $G_{ij}=g\in(0,1)$，取 $h=e_i-\tfrac12g e_j$，仍满足 (6) 的严格项要求。但 $\operatorname{atanh}(g\tanh t)=g t/2$ 有正解，因为左侧初始斜率为 $g$ 且有上界。该处恰遇 (1) 的等号门槛。
