# 一组键只接一站时可以去掉多余配分

考虑[四端比较 (2)](terminal.md)。在任意有限零场图，记
$$
   F_{V,W}(H)=P_V(H)(M_W(H)-M_V(H)),\qquad
          H\ge |U|,\quad V\ge |W|.
$$
则有以下两个结论，各自均允许另一组键在任意多个位置、任意重叠。
$$
 \boxed{\quad
     F_{V,W}(H)\ge |F_{V,W}(U)|
     \quad\text{若 }|\operatorname{supp} H|\le1
                     \ \text{或 }|\operatorname{supp}V|\le1 .
        \quad}                                                        \tag{1}
$$
向量绝对值与比较均逐点。下文只需 [四行普通符号](terminal.md)、两副本和差及 FKG。

## 先固定 $V,W$ 的支撑

若 $V=v e_j,W=w e_j$，则用一个自旋的精确加场式。写 $r=m_H(j)$，$C_H$ 为截断协方差，$d_v(r)=\cosh^2 v-r^2\sinh^2 v$，有
$$
 \begin{aligned}
   P_V(H)&= Z(H)^2 d_v(r),\\
   M_V(H)&=2m_H-\frac{2r\sinh^2 v}{d_v(r)}C_H(\cdot,j),\\
   F_{V,W}(H)&=2(\sinh^2 v-\sinh^2 w)\,
           Z(H)^2 C_H(\cdot,j)\frac{r}{d_w(r)} .
 \end{aligned}                                                        \tag{2}
$$
因 $m_H(j)\ge|m_U(j)|$，最后的纯标量比在 $H$ 处覆盖 $U$ 处的绝对值。该磁化比较只需 $-H\le U\le H$ 和 FKG。另有 $Z(H)^2 C_H(i,j)\ge Z(U)^2 C_U(i,j)$。取两份自旋的和差半值 $A,B$，左侧是两倍零场下 $E[B_i B_j\exp(2H\cdot A)]$，固定同异号域，$B$ 的二点非负，$A$ 的指数按零场偶矩展开即可。由 (2) 得 (1)。

## 再固定 $H,U$ 的支撑

若 $H=h e_j$，$u=\tanh h$，则交换两组背景的位置并用自旋翻号，得到
$$
  M_V(H)=\frac{2u\,C_V(\cdot,j)}{1-u^2 m_V(j)^2},
       \qquad P_V(H)= Z(V)^2\frac{1-u^2m_V(j)^2}{1-u^2}.
$$
令 $a=m_V(j)^2,\ b=m_W(j)^2$，有 $0\le b\le a<1$。代回精确分解为
$$
 \boxed{\displaystyle
  \frac{F_{V,W}(h e_j)}{2 Z(V)^2}
   =\frac{u}{1-u^2}
       \left(\frac{1-a}{1-b}C_W(\cdot,j)-C_V(\cdot,j)\right)
    +\frac{u}{1-bu^2}\frac{a-b}{1-b}C_W(\cdot,j).}                    \tag{3}
$$
两项中的向量都非负。后者由 FKG。前者只要将 $M_W(H)\ge M_V(H)$ 用于每个 $h>0$，再送 $u\uparrow1$。所以 (3) 在 $u\in(-1,1)$ 上为奇且逐项非减。这就证明了另一支。特别是
$$
        \frac{ C_V(i,j)}{C_V(j,j)}
                        \le \frac{C_W(i,j)}{C_W(j,j)}
                       \qquad(V\ge|W|).                            \tag{4}
$$
式 (4) 本身不需要 $V$ 或 $W$ 为单点，取极限时只限制了 $H$ 的支撑。

## 在四端中如何使用

沿用[四端 (3)](terminal.md)的 $B_i$。若对每个 $i$，$B_i,B_y$ 共同支撑在一站，或余下两端 $B_j,B_k$ 共同支撑在一站，则每项均可用 (1)，得到任意隐藏站下的 $v_x\ge\max_q p(q)v_y$。也可允许删除四端后的图有许多分量，只需对含 $x$ 的分量满足上述条件。其它分量在 $M_W-M_V$ 中对 $x$ 的贡献为零，在 $P_V(H)/P_V(U)$ 中各贡献不小于一。以上没有消去一般图中两个方向都有多站支撑的情形。
