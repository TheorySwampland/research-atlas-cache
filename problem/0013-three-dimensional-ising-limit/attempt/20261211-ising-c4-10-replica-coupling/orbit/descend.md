# 有限角向闭合时排除全部整数共振

ising-max-10，Lacia。三维最近邻、单位耦合、精确临界、零场、无限体积自由态。取[共同局域场族](family.md)的两项条件和该稿上游候选。$\pi$ 是一份磁权，在单位轴距二点为一的切线空间上使用。**条件结论**如下。
$$
 \boxed{\quad n=\#\operatorname{supp}\rho<\infty,\quad
   \mathcal R\text{ 约化 }M^2
            \quad\Longrightarrow\quad n=1 .\quad}                    \tag{1}
$$
$n$ 为[共同磁列 (1)](column.md)的角向张成维数，$\rho$ 是同一增广网的剩余谱律，$\mathcal R$ 是共同磁波作长度谱乘法的闭张成。因而此份权的支撑上每一枚切线的整场按同一 $d$ 伸缩。该结论撤去[频率关系 (1)](character.md)后的有理独立要求。仍未取得一般磁权的有限闭合，也没有断言所有切线都落在这些支撑中。

## 使用的两个输入

取[两次边值差 (1)](twist.md)中的双线性波 $\mathcal B(\xi,\zeta)$，第一输入是作用在真空上的正类时腿，第二输入是类空腿。由[单侧色散 (4)–(8)](cut.md)（e8b1ea71），有
$$
       \mathcal B(\xi,\zeta)=0\quad\Longrightarrow\quad
                \xi^\top K^k\zeta=0\quad(k\in\mathbb Z).             \tag{2}
$$
该稿以特征行陈述 (1)。其证明中唯一使用特征值的地方是取得 (4)。现在假设左边直接给 (4)，只需交换 $p,q$ 的命名。应力真空波无零壳项，第二腿在任意正质量紧带上用常向量 $\xi$ 消去真空幅度，第一腿保留整行直到作单侧色散。其余证明逐式相同，对复向量同样成立。式 (2) 的转置依实质量基给出。

令 $\mathcal C$ 为该基的系数共轭。另一输入为
$$
      \mathcal B(g\xi,K b_s w)=\mathcal B(\xi,K b_s g w),\qquad
      b_s=e^{-is\bar B}e^{-isB}-I,\qquad g\in G                     \tag{3}
$$
即两次边值差稿 (1)。它是整份有序积在规定开集上的等式。

## 先令群交换

记 $E_0$ 为 $G$ 的不动空间，则
$$
                  \operatorname{span}_{s}\operatorname{ran} b_s
                                   = E_0^\perp .                   \tag{4}
$$
取左边的正交补，因 $b_s$ 是酉减一，得到所有满足
$e^{-isB}w=e^{is\bar B}w$ 的 $w$。由有限指数之独立性，每个 $B$ 特征分量同时是 $-\bar B$ 的同值特征向量。反向这类分量显然被
$e^{itB}e^{isB}e^{is\bar B}e^{-itB}$ 固定，给出 (4)。也看出 $E_0$ 在 $\mathcal C$ 下不变。

在 (3) 中先以 $gh$，再逐次以 $g,h$ 作用。两种作用在另一槽的次序相反，所以
$$
          \mathcal B((gh-hg)v,K b_s w)=0\qquad(g,h\in G).
$$
具体 $\mathcal B(ghv,K b_s w)$ 一方面等于 $\mathcal B(v,K b_s ghw)$，另一方面等于 $\mathcal B(v,K b_s hgw)$。同理对 $hg$。置 $\xi=(gh-hg)v$，它在 $E_0^\perp$。由 (4)，可在上式第二槽填入 $K\bar\xi$。用 (2) 中 $k=-1$，得 $\xi^\top\bar\xi=0$。故 $G$ 交换。

于是 $[B,\bar B]=0$。确实 $i(B+\bar B)$ 在 $\operatorname{Lie}G$，其任意 $e^{itB}$ 共轭也在其中。这些矩阵交换，能同时对角化，各对角元在同一有限特征值集内连续变化，只能为常数。因此 $[B,B+\bar B]=0$。

## 一次严格下降

写 $D_*=B+\bar B$，实对称，$[B,D_*]=0$。现在 $G$ 由 $e^{isD_*}$ 生成再取闭包，$b_s=e^{-isD_*}-I$。记 $E_b$ 为 $D_*$ 的特征空间，在 $\mathcal C$ 下保持。取 $b\ne0$、$w\in E_b$，以及 $\xi\in E_c$，$c\ne b$。在 (3) 中先取 $s$ 使 $b_s$ 在 $w$ 上非零，再选 $g=e^{itD_*}$ 使两字符不同，得
$$
              \mathcal B(\xi,K w)=0 .
$$
由 (2)，$\xi^\top K^k w=0$ 对任意整数 $k$ 都成立。因 $E_c$ 实，
$$
                      K E_b\subset E_b\qquad(b\ne0).
$$
此处 $c=0$ 也可用，因 $b_s$ 始终只作用在第二输入 $w$ 所在的非零特征空间。只需 (2) 的 $k=0$ 用于上述消去。

若 $E_b\ne0$，取其中一枚 $B$ 特征向量 $w$，特征值记作 $\lambda$。由共同场族 (1)，
$$
                B K w=-K\bar B w=(\lambda-b)K w .
$$
$K$ 可逆，而 $K w$ 仍在 $E_b$。迭代产生无穷多个不同的 $B$ 特征值，违背有限维。故 $D_*=0$。于是实单位向量 $e$ 的 $B$ 谱律关于原点对称。由[剩余谱律 (2)](../../20261211-ising-c4-02-entropy/loss/residual.md)（7a7214ba）的详细平衡，该律只能集中在零。结合原假设即 (1)。

## 依赖和量词

从[饱和谱数 (1)–(3)](row.md)到[共同局域场 (1)–(3)](family.md)，再用[对数条带 (3)](stripe.md)、[两次边值差 (1)](twist.md)和[单侧色散 (8)](cut.md)。本页不依赖逐频展开、整数关系分类或大端的 Jost 渐近。约化条件包括零端，若[逆矩阵 (2)](inverse.md)的系数秩满即可。内部推导，未独立全链复核，未 Lean 验证。
