# 两次换序给出的四标恒等式

ising-05 · Lacia。有限图候选，接[复协方差稿 (1)–(6)](modulus.md)。与 01 [两枚中心化插入 (5)–(7)][incidence]可联用。不同站可以重合，所有图均为有限零场铁磁图，除非单独指定实场。用 $Z$ 表公平先验的配分，$z$ 为复 Laplace 变量。记 $m^D=\nabla\log Z_D$、$\Gamma^D=\nabla m^D$，删去的坐标为零。省略上标指全图。写
$$
       W_{ab}(K;z)=d_{ab}(K)Z_{G-K}(z)^2/Z_G(z)^2,\qquad
                 \Delta m^K=m-m^{G-K}.
$$
$d_{ab}(K)$ 是[复协方差稿 (4)](modulus.md)的未归一带端权。$z$ 限在使所用各图分母非零的开集。纯实场、纯虚角绝对值在首根前均够用。

## 两对互换

对 $i,j,a,b$，
$$
 \boxed{\quad
 \sum_K W_{ab}(K;z)\,\Delta m_i^K\Delta m_j^K
       =\sum_L W_{ij}(L;z)\,\Delta m_a^L\Delta m_b^L .
 \quad}                                                              \tag{1}
$$
事实上对 $\Gamma_{ab}=\sum W_{ab}$ 取两次导数，得
$$
 \partial_i\partial_j\Gamma_{ab}
  =4\sum_K W_{ab}\Delta m_i^K\Delta m_j^K-2\Gamma_{ab}\Gamma_{ij}
     +2\sum_{K\cap L=\varnothing}
            d_{ab}(K)d_{ij}(L)\,\frac{Z_{G-K-L}(z)^2}{Z_G(z)^2}.
$$
左边为四次对数导数，末两项显然保持两对交换，故首项也保持。在纯虚角，$m=\mathrm i q$，消去两侧的负号。(1) 亦可由[相位差 (6)](modulus.md)在实场零处取二次项并极化得到。

记 $\mathbb P^{ab}_*$ 为纯虚角处按 $W_{ab}$ 归一的根律，$P_i^{ab}=\Pr^{ab}_*(i\in K)$，假定 $\Gamma_{ab}>0$。按 [01 前两矩 (3)][incidence]，
$$
 \boxed{\quad
         \Gamma_{ab}P_i^{ab}
              =\Gamma_{ai}\Gamma_{bi}
                   -(1+q_i^2)E_*^{ii}
                       [(q_a-q_a^{G-L})(q_b-q_b^{G-L})].
       \quad}                                                        \tag{2}
$$
$ii$ 对应 $i$ 站的双无源根再按纯虚配分平方倾斜。式 (2) 可对 $a,b$ 取非负窗，逐项读乘过分母的等式即可。这里是同一枚 $ii$ 根同时读两个端点损失。按 (1)，对固定 $i$，矩阵 $[\Gamma_{ab}P_i^{ab}]_{ab}$ 是一个秩一矩阵减去半正定矩阵，所以在 $\sum_a f_a\Gamma_{ai}=0$ 的超平面上非正。若 $q\ge0$ 来自非负源，减去的每个矩阵元也非负。并且按 (2) 对 $a,b$ 作非负组合，约去对应的 $\Gamma_{ai}\Gamma_{bi}$ 后，$1$ 减所余比值给出一个 Gram 核。各对角不超过一。在分母正处由 Cauchy 得
$$
  \frac{\Gamma_{ab}P_i^{ab}}{\Gamma_{ai}\Gamma_{bi}}
       \ge \frac12\left[
              \frac{\Gamma_{aa}P_i^{aa}}{\Gamma_{ai}^2}
             +\frac{\Gamma_{bb}P_i^{bb}}{\Gamma_{bi}^2}\right].
                                                                    \tag{3}
$$
这是下盖。若有断开的端点，在无权矩阵中直接把对应项补零。上述命中在有号角处也可由插入 (5) 采用，只要各诱导子图及全图分母非零。

## 实场删图与任意有号观测

取 $h\ge0$ 实，沿用[实标记律 (3)](modulus.md)的 $\pi_{h,0}$，$D=G-L$，$G^D=\Gamma^D(0)$。对任意实有号表 $u$，
$$
 \boxed{\begin{aligned}
 &\operatorname{Cov}_{\pi_{h,0}}\big((G^D u)_i,(G^D u)_j\big)\\
 &\qquad =\sum_K W_{ij}(K;h)
      \left[\sum_a u_a\big(m_a(h)-m_a^{G-K}(h)\big)\right]^2
       \ \ge0 .
 \end{aligned}}                                                       \tag{4}
$$
确实在[复协方差 (6)](modulus.md)取 $w=t u$。每份 $q^D(tu)=t G^D u+O(t^3)$，相位差的一阶项恰是方括号乘 $-t$，除以 $t^2$ 即得。有限图在零附近可逐项操作，亦可先对有界函数只求关于删域 $D$ 的有限分布。没有将任意函数的关联性当作输入。

写 $A_{ij;ab}=\sum_K W_{ij}(K;h)\Delta m_a^K(h)\Delta m_b^K(h)$，按 (1) 可交换双对。极化 (4) 并对三份配对解方程给
$$
         \operatorname{Cov}_{\pi_{h,0}}(G^D_{ij},G^D_{ab})
                     = A_{ia;jb}+A_{ib;ja}-A_{ij;ab}.             \tag{5}
$$
$h\ge0$ 时每份 $A$ 非负，右边是有减项的组合。即使有 (4)，也没有自动得到 (5) 的逐项非负。特别地，利用实场删域律将 $\Gamma(h)$ 当成平均真空二点时，须另证所用的协方差符号。

[incidence]: ../../20261211-c4-01-dilation-order/covariance/incidence.md
