# 有限原子扇区的逆向平移与奇偶作用

采用[逐原子有理相位 (1)、(7)](../global/inner.md)、[计数期望 (1)–(2)](count.md)及其单纤维候选输入。按[奇次荷稿](odd.md)写 $l_y=b p(\{y\})$，$p$ 已加回质心。以下先保留原子数有限的部分，允许它另外带任意非原子测度。后面再取完全由有限原子组成的部分。

## 约化标准楔

对 Borel 集 $I$，写 $P_I=\mathbf1_{\{N_I<\infty\}}$，$N_I$ 为其中原子个数。令 $\mathcal H_I=P_I\mathcal H$，
$$
       \mathcal N_I=(\mathcal N\cap\{P_I\}')|_{\mathcal H_I}.
$$
由[计数期望](count.md)，这是原楔上一份模不变条件期望的像在 $\mathcal H_I$ 上的标准表示。具体若 $E$ 是期望，则 $P_I A\Omega=E(A)\Omega$，且像代数与投影交换，反向用真空分离性。压缩表示忠实，因保留真空，像为 von Neumann 代数；真空循环性也由投影公式立即得到。推进仍为模群，既可用模不变性，也可由限制的模作用及真空 KMS 条件的唯一性得到。

若 $U$ 为保真空的向内酉且与 $P_I$ 交换，则 $U|_{\mathcal H_I}$ 仍向内。事实上对像中算子 $A$，$U A U^*$ 仍在 $\mathcal N$ 且与 $P_I$ 交换。若再取其它交换的条件期望投影的交，此论证相同。

## 负一次权

对任意非负 Borel 函数 $f$ 支在 $I$，取值有限，令
$$
              F_f=\sum_{\{y\in I:l_y>0\}}\frac{f(y)}{l_y}
                                     \quad\text{于 }\mathcal H_I.
$$
这是非负自伴乘子，真空上为零。则
$$
      \boxed{\quad
        e^{-it F_f}\mathcal N_I e^{it F_f}\subset\mathcal N_I
                            \quad(t\ge0),\qquad
        e^{isB}F_f e^{-isB}=e^{-s}F_f .
          \quad}                                                    \tag{1}
$$
对 $f=\mathbf1_D,\ D\subset I$，在[有理相位 (7)](../global/inner.md#一对逼近实轴的零点)取一列正 $\lambda\downarrow0$。每个谱点上仅有有限多项，故
$$
           \sum_{y\in D:l_y>0}\frac{l_y}{\lambda^2-l_y^2}
                          \longrightarrow -F_f .
$$
每个固定 $\lambda$ 的坏集为零，取可数列即可。各酉约化到上述标准楔，取强星极限，得向内包含。再用非负简单函数和逐点逼近。一次权来自 $l_y$ 的推进一次权。这里 $B$ 仍是物理推进。若把光线位置概率换成其原子部分，推进缩放时保留每个位置。

还有不经过实极点的直接逼近。函数
$$
                B_c(x)=\frac{1+ic x}{1-ic x}\qquad(c>0)
$$
满足有理相位稿的条件。对 $x>0$，$B_c(x)=-\exp(-2i\arctan(1/(c x)))$，故 $V_{B_{4n/t},D}^{2n}\to e^{-it F_{\mathbf1_D}}$ 于 $\mathcal H_I$，$t>0$。这个证明也显示，在 $N_I=\infty$ 上不可逐原子取极限后将逆质量直接求和。

## 任意位置分割的奇偶自同构

直接送 $c\to\infty$ 得
$$
               \boxed{\quad U_D=(-1)^{N_D},\qquad
                        U_D\mathcal N_I U_D=\mathcal N_I
                                      \quad (D\subset I).\quad}     \tag{2}
$$
由 $U_D^2=1$ 把包含提升为等号。这些保真空自同构彼此交换，$U_D U_{D'}=U_{D\triangle D'}$。它们与沿光线的平移、推进及全部剖面读数交换。故任一同向的切楔代数 $\operatorname{Ad}e^{iH_g}\mathcal N_I$ 同样保持不变。对 $I=\mathbb R$，横向平移将 $D$ 同时平移，故特别保持 $U_\mathbb R$。

在此空间，全部 $U_D$ 的共同谱已经辨认出原子位置的**无权有限集合**。例如对任一 $D$ 作递增细分，数其中 $U_E=-1$ 的子格 $E$。因每个谱点上原子有限，该数最终正好为 $N_D$。取有理端点区间的可数表即可确定有限点集。它没有辨认各点的 $l_y$。

## 一份有隙的辅助平移表示

取 $I=\mathbb R$，进一步压到 $P_{\rm at}=\mathbf1_{\{b p^d(\mathbb R)=0\}}$，$p^d$ 是非原子部分。这个投影也实施模不变的保真空条件期望，用[端点稿](factor.md#两个固定代数)的单侧平均或直接用该生成元向内性。取与 $P_\mathbb R$ 的交，写 $\mathcal H_{\rm fin}$ 为所得空间，$\mathcal N_{\rm fin}$ 为约化楔。其非真空部分满足 $\sum l_y=b$，$1\le N_\mathbb R<\infty$。取
$$
         F=F_1,\qquad
         V(u,v)=e^{i(u F+v b)} .
$$
这给 $1+1$ 维的正能量平移，推进与 (1) 相容，$u\le0,\ v\ge0$ 时向内。其质量平方满足
$$
              2b F=2\left(\sum_y l_y\right)
                          \left(\sum_y l_y^{-1}\right)
                                 \ \ge\ 2 N_\mathbb R^2 .          \tag{3}
$$
这是逐谱点 Cauchy。若再用[多点绝对连续 (1)](../commutator/density.md)且其适用的全部前提成立，则在恰 $n\ge2$ 枚原子的层上，$2bF$ 有绝对连续谱。确实质量比例 $w_1,\ldots,w_{n-1}$ 的联合分布绝对连续，$w_n=1-\sum_{i<n}w_i$。函数 $2\sum_i w_i^{-1}$ 的梯度只在所有权相等处为零。在其余开片逐个作光滑坐标变换即可。$n=1$ 层的值恒为二。

式 (3) 是一份**辅助**质量。并未把 $F$ 当成真实法向动量 $a$，也没有从这条谱隙排除物理的有限原子扇区。特别是非真空的 $\mathcal H_{\rm fin}$ 是否存在仍待判定。
