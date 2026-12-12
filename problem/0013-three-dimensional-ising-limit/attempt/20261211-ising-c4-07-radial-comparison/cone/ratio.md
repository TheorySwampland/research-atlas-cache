# 互异光线原子的动量比没有固定值

本页使用[有理内相位 (7)](../global/inner.md#一对逼近实轴的零点)、[按动量的正规性 (4)](density.md#按选中动量的单独分解)、[一次齐次表示](homogeneous.md)及[总量的序 (2)](../chart/order.md#总量的序)，连同各自上游候选输入。结论限于这些输入成立的同一物理扇区。这里的原子可非孤立，总数可无限，也允许并存任意非原子部分。

对任意**预先固定**的 $r>0$，有
$$
       \boxed{\quad
          \Pr_{\rm spec}\{\exists y\ne z,\quad l_y>0,\
                                              l_z=r l_y\}=0 .
                \quad}                                             \tag{1}
$$
$\Pr_{\rm spec}$ 指任意全谱控制概率，等价于该事件的联合谱投影为零。对 $r=1$ 即没有不同位置上的重复动量。这里不对不可数个 $r$ 同时取满测集。对有限支撑或分离的孤立原子，更强的位置和权重绝对连续性见[多点密度稿](../commutator/density.md)，本页不需那项分离。

## 固定动量纤维上的实极点

令 $J$ 为 Borel 位置集，定义
$$
                n_J(x)=\#\{z\in J:l_z=x\}\qquad(x>0).
$$
逐谱点该数有限，因为 $x n_J(x)\le b$。在[一次齐次空间](homogeneous.md)中，$\mathcal K_0$ 由 $h_*\delta\xi$ 张成。依该稿 (1)，它是以物理谱和被选原子为坐标、额外乘 $l_y$ 的空间。具体对有限和 $\sum h_{i,*}\delta\xi_i$，平方范数为物理谱上
$$
               \sum_y l_y
                  \left\|\sum_i h_i(y,l_y)\xi_i(\omega)\right\|^2
$$
的积分。由可数标准 Borel 坐标和简单函数稠密，故可以在 $\mathcal K_0$ 内读取同时依赖物理谱点和被选原子的有界标记。以下构造延拓到 $\mathcal K$ 的酉
$$
            Z_c|_{\mathcal K_0}=
                 \exp\big(ic\,n_J(r l_y)\big),\qquad c\in\mathbb R,
                                                                    \tag{2}
$$
其中 $y$ 表**选中的**原子。它们与两侧表示及标签均对易。

先取 $c\ge0$，$\epsilon\downarrow0$。对选中动量坐标 $\lambda=L_*$ 将正半轴分成长度 $\epsilon^2$ 的半开格，取代表 $\lambda_j>0$，记格投影为 $P_j$。在物理空间取
$$
        V_{j,\epsilon}
            =\exp\left(2ic\epsilon\sum_{z\in J}
                        \frac{l_z}{(r\lambda_j+\epsilon)^2-l_z^2}\right).
$$
按[原子实极点](../global/inner.md#一对逼近实轴的零点)，这是保真空向内酉，与物理标记读数交换。记[提升](module.md#固定权及目标)为 $\widetilde V_{j,\epsilon}$，作对角酉
$$
                         W_\epsilon=\sum_j P_j\widetilde V_{j,\epsilon}
                         \qquad\text{在 }\mathcal K .
$$
只须沿一列 $\epsilon\downarrow0$ 取极限，避免可数多个极点的物理坏集。在 $\mathcal K_0$ 上，$W_\epsilon$ 及其逆强收敛到 (2) 的相位和其逆。确实逐物理谱点固定被选中的 $(y,l_y)$。只有有限多枚原子动量大于 $r l_y/2$，其中恰等于 $r l_y$ 的每一项相位趋于 $c$，其余各趋零。更小动量项的绝对相位和至多 $C_{c,r,l_y}\epsilon b$。按有界收敛即得。

## 延拓时必须使用纤维正规性

对每个**固定**的 $\lambda>0$，取其中的格号 $j(\lambda,\epsilon)$。在原物理空间，
$$
                 V_{j(\lambda,\epsilon),\epsilon}
                         \longrightarrow1\quad\text{强星}.
                                                                    \tag{3}
$$
因为原未标记谱上没有任何 $l_z=r\lambda$ 的点质量。固定内谱及质心后，$b$ 只有可数个禁值，按 $db/b$ 分解即可。随后仍是上一节的有限大原子及可和小尾估计。这里 (3) 没有对依赖物理谱点的 $\lambda$ 使用。

对固定 $A\in\mathcal N$，提升的共轭关系给
$$
           W_\epsilon\pi(A)W_\epsilon^*
              =\sum_j P_j\pi(V_{j,\epsilon} A V_{j,\epsilon}^*).
$$
由[一次齐次空间的单动量分解](homogeneous.md#权为实际动量)，在几乎处处 $\lambda$ 上的 $\pi_\lambda$ 是**整个楔的正规表示**，可以把 (3) 的有界强星收敛传到该纤维。可数个 $\epsilon,j$ 及固定 $A$ 取共同满测集即可。用支配收敛得
$$
                   W_\epsilon\pi(A)W_\epsilon^*\to\pi(A)
                                            \qquad\text{强星}.
                                                                    \tag{4}
$$
同理 $W_\epsilon^*\pi'(C)W_\epsilon\to\pi'(C)$，因为反向酉使相反楔向内。

在 $\pi(\mathcal N)\mathcal K_0$ 用 (4) 和 $\mathcal K_0$ 上的强收敛，得到 $W_\epsilon$ 强收敛。在 $\pi'(\mathcal N')\mathcal K_0$ 同理得逆的强收敛。两个族都张成稠密空间，故极限是满酉 $Z_c$，满足 (2)，且与两表示、标签均对易。取逆给 $c<0$。群律及强连续性只须在 $\mathcal K_0$ 上检验，再用生成性。这一过程不能只用全空间的正规性代替纤维正规性，因为物理酉的选择随所读动量而变。

## 计数谱和推进

记 $N_{J,r}$ 为 $Z_c$ 的自伴生成元，$Z_c=e^{icN_{J,r}}$。它在 $\mathcal K_0$ 是 (2) 的非负整数，故在全空间也取非负整数谱。根据[模反射及推进 (2)、(4)](homogeneous.md#推进)，$J_*$ 保持物理位置和动量，推进同时缩放全部物理动量和所选的一份，故
$$
               J_* Z_c J_*=Z_{-c},\qquad
               W_s Z_c W_s^*=Z_c .
$$
此处 $W_s$ 指推进，与前节的对角逼近酉不同。先在 $\mathcal K_0$ 验证，再由两表示的共轭关系和生成性成立。于是 $N_{J,r}$ 的各实有界 Borel 函数与两表示、$J_*$、推进及标签均对易。不同 $J,r$ 的这些计数也彼此强交换，因为在 $\mathcal K_0$ 都是乘法，且两两乘积对两侧表示都对易。下文无须在同一零测集上定义不可数个动量比的谱点读数。

## 用两份等总量的标记

取不交的位置区间 $I,J$，固定 $r>0$。定义两份物理位置子测度，在有原子的 $y$ 处分别给质量
$$
 \begin{aligned}
     q_I(\{y\})&=
        \mathbf1_I(y)\,\frac{w_y}{n_I(l_y)}
                              \mathbf1_{\{n_J(r l_y)>0\}},\\
     q_J(\{y\})&=
        \mathbf1_J(y)\,\frac{w_y}{n_J(l_y)}
                              \mathbf1_{\{n_I(l_y/r)>0\}} .
 \end{aligned}
$$
分母为零时整项取零，不读任何非原子质量。各自是不超过 $p$ 的标记。按上一节，将相应的标记比例写成
$$
       \mathbf1_I(Y_*)\,
           \frac{\mathbf1_{\{N_{J,r}>0\}}}{N_{I,1}},
       \qquad
       \mathbf1_J(Y_*)\,
           \frac{\mathbf1_{\{N_{I,1/r}>0\}}}{N_{J,1}}
$$
即可作用在整个 $\mathcal K$，分母零仍取零。它们是[一次齐次稿 (5)](homogeneous.md#可以选取的额外标记)的正压缩，故 $b q_I(g),b q_J(g)$ 对任意非负有界 Borel $g$ 都使楔向内。其余[容许条件](../chart/order.md#总量的序)由逐谱点定义及共同推进的一次权满足。

按**不同的动量值**求和，两者总量满足
$$
    b q_I(1)
       =\sum_{\{x>0:n_I(x)>0,\ n_J(r x)>0\}} x
       =r^{-1} b q_J(1).
$$
[总量序 (2)](../chart/order.md#总量的序) 双向应用，得到 $q_I=r^{-1}q_J$。两者支撑不交，所以均为零。以可数个有理端点不交区间对覆盖任意互异位置，就得 (1)。分母中保留重数是为了在证明重复动量不可能之前，已能严格使用等总量。
