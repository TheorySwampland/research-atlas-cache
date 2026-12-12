# 径向试腿与沿零线分离的团

Lacia。沿用[径向试腿 (1)](radial.md)的题定模型、磁权概率 $\pi$ 及其候选前提。仍假设有无穷多个固定阶 $j$ 在支撑上的磁首项恒一。另用[沿零线分离的两团 (1)–(6)](../disk/cluster.md)及其所列前提。以下证明上述试腿正交于所有这类两团的闭张成，允许逃逸向量同时含别的成分。仅比较振子底和一枚试腿的 Rayleigh 商不会给出这种完全正交。

## 一族共同试腿

固定自由超滤，在磁权直积分的 Hilbert 超积中取
$$
             I f=[\,\lambda^\alpha f(\lambda)a_n\,],
                  \qquad 0<\alpha\le\delta<1/4.
$$
每一项都在 $y=\log\lambda$ 的 Lebesgue 坐标下。$I$ 是 $L^2((0,\infty),\lambda^{2\alpha-1}d\lambda)$ 的等距，交织所有固定的有界长度函数。也允许先张量固定单位外波 $z(b,k)$，$db\,dk/b$ 为外测度，下面所有上盖和等式都保持。写 $\mathcal H_c$ 为超积中质量和长度上端谱都紧的向量，即两种高端截断在超积极限中均按范数趋零。不要求靠近零端也紧。以下只对所用向量谈有限值的质量二次矩，即取固定截断极限
$$
                \mathcal E_M(v)=\sup_{D>0}
                            \|[\min(M,D)]v\|^2.
$$
对 $f\in C_c^\infty([0,\infty))$，由[径向试腿 (1)](radial.md)，
$$
        I f\in\mathcal H_c,\qquad
        \mathcal E_M(I f)\le
              \int_0^\infty |f'(\lambda)|^2\lambda^{2\alpha-1}d\lambda .
                                                                     \tag{1}
$$
这里要用允许 $f(0)\ne0$ 的版本。确实先在每个固定 $D$ 上用该稿的普通范数误差，再用其修正波的质量图上盖，最后对 $D$ 取上确界。

设 $\mathcal C$ 是超积中的闭子空间，在其上 $M,\Lambda$ 两类有界连续函数的超积实现分别是两枚普通非负自伴算子 $M_c,\Lambda_c$ 的演算，并交织到原超积。该空间约化相应的有界演算。设对每个固定 $L>0$ 有某个 $\gamma>\alpha$ 及 $C_L$，使
$$
  \boxed{\quad
      \|\mathbf1_{\Lambda_c\le L}\mathbf1_{M_c\le t}\|
                \le C_L t^\gamma\quad(0<t\le1).
      \qquad}                                                       \tag{2}
$$
则
$$
                          \mathcal C\perp\operatorname{Ran}I .        \tag{3}
$$

证明。可减小 $\gamma$ 到 $\alpha<\gamma<1$。固定 $\chi$ 为紧支光滑函数，在 $[0,1]$ 为一，$f_R(\lambda)=\chi(\lambda/R)$，$R\ge1$。记 $P$ 为到 $\mathcal C$ 的正交投影，$u_R=P I f_R$。由 (1) 及固定的有界连续质量演算，
$$
            \|u_R\|\le C R^\alpha,\qquad
            \|M_c u_R\|\le C R^{\alpha-1}.                           \tag{4}
$$
在 $M_c\le1/R$ 用 (2) 得 $C_L R^{\alpha-\gamma}$。对 $2^j/R<M_c\le2^{j+1}/R$，$j\ge0$，用 (4) 第二项及 (2) 得
$$
        \|\mathbf1_{\Lambda_c\le L}
                 \mathbf1_{2^j/R<M_c\le2^{j+1}/R}u_R\|
                    \le C_L R^{\alpha-\gamma}2^{-(1-\gamma)j}.
$$
上端超过一可在 (2) 中增大常数。和式趋零。对支在 $[0,L]$ 的连续有界 $f$ 及 $R>L$，有 $P I f=f(\Lambda_c)u_R$，故为零。再用稠密性。这一论证不用超积原空间上的锐投影与极限谱投影相等。

## 两团

在[两团稿 (5)](../disk/cluster.md#内部的两份质量和一根横轴)两腿都去真空的像上，按该稿的张量公式，
$$
       M_c^2=M_1^2/\tau+M_2^2/(1-\tau)+r^2,\qquad
       \Lambda_c^2=\tau\Lambda_1^2+(1-\tau)\Lambda_2^2+Z^2,
                       \qquad Z=i\partial_r .
$$
于是对 $\psi\in\operatorname{Dom}M_c$，有
$$
          \|\mathbf1_{\Lambda_c\le L}\psi\|^2
                \le C L\|\psi\|\,\|M_c\psi\|.                       \tag{5}
$$
确实 $\Lambda_c\ge|Z|$ 且二者强对易。写到 $Z$ 坐标，带其余重数的一维 Sobolev 估计给
$\sup_Z\|\psi(Z)\|^2\le2\|\psi\|\|\partial_Z\psi\|$，而导数范数至多 $\|M_c\psi\|$。这给 (2) 的 $\gamma=1/2$，常数不依赖纵向分数 $\tau$ 或两腿质量。也可将 (4) 直接代入 (5)，得到 $C L R^{2\alpha-1}\to0$。故 $I f$ 在这份像内连非零的正交投影都没有。对不同分离序列、不同团的所有这类像，可直接取闭线性张成，毋须各像彼此正交。有一根独立自由横轴的多团表示也满足同一估计。

## 磁权直积分的读法

固定外波 $z$ 后可在每个 $\mathcal H_X$ 的 $b>0$ 表示中使用上节。确切地，对任意可测 $s_n(X)>0$ 使 $s_n(X)\to\infty$ 于几乎每条切线，选任意模一的可测相位 $\theta_n(X)$。有从
$\int^\oplus(\mathcal H_X\otimes\mathcal H_X)d\pi(X)$
到 $\big(\int^\oplus\mathcal H_X d\pi(X)\big)^\omega$ 的等距，在两侧楔的有界可测简单张量场上为
$$
       A_X\Omega_X\otimes B_X\Omega_X
         \longmapsto
             [\,\theta_n(X)\,\alpha_{s_n(X)n_0}(A_X) B_X\Omega_X\,] .
                                                                     \tag{6}
$$
$n_0$ 是固定的未来零向量。这里 $A_X$ 属于右楔，$B_X$ 属于对楔。确实[两团稿 (1)–(2)](../disk/cluster.md#可保留的算子)的证明只用平移量为正且趋无穷。每个固定矩阵元先逐条取极限，再用共同算子范数上盖和支配收敛。相位在两个槽中消去。为作稠密延拓，可先取两个固定严格内含的小菱形中磁场的平移光滑有界生成元的可数乘积表，再取有界可测中心系数的有限和。任一与这些张量正交的截面在逐条纤维都与表中所有张量正交，故由小菱形循环为零。对共同的物理平移、保持轴的零旋转及剖面酉也按同一矩阵元步骤交织，右侧均为强连续群。于是有 (5) 的全直积分版本。全质量与长度演算在真空处可任取固定延拓值，因为两腿均非真空的像上 $b_1+b_2>0$。固定外波和所有内部向量均取在相应非真空部分。

例如取 $A_X,B_X$ 共同有界且均减去真空均值，写 $\xi_{n,X}$ 为 $I f$ 的原列，含外波。对任意 $L_n\to\infty$，
$$
   \boxed{\quad
       \int \sup_{s\ge L_n}
           |\langle \xi_{n,X},
                        \alpha_{s n_0}(A_X)B_X\Omega_X\rangle|\,d\pi(X)
                          \longrightarrow0 .
         \quad}                                                      \tag{7}
$$
取有理 $s\ge L_n$ 即可得上确界，用可测选择逼近至 $1/n$ 并以 $\theta_n$ 消去相位。(6) 在两腿去真空的像与 $I f$ 正交，给 (7) 的超滤极限为零。超滤任意，故为普通极限。尚未证明全部高自旋逃逸都能由 (2) 中的子空间覆盖，特别未把[两次截断的非紧性](../disk/parallel.md#两次截断后的本质范数)当成这种完备性。
