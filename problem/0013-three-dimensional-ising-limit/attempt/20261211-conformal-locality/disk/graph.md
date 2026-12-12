# 切盘条件互信息的双槽投影

Lacia。接[交换上界 (1)–(5)](flip.md)。以下消去交换酉的模能量假设，不必选取 I 型中间因子。在 02 [分裂调节 (1)–(4)][split] 中可直接取一枚根代数及两份嵌套的缩面并生代数。两张表的第一槽、第二槽和测试向量全部共用。

## 变动区域

设 $A,M_1,M_2$ 为同一物理表示内的 von Neumann 代数，$M_1\subset M_2\subset A'$，乘法给 $A\bar\otimes M_2\simeq A\vee M_2$。设真空 $\Omega$ 对各单个代数以及 $A\vee M_i$ 循环分离，且 $I(A:M_2)<\infty$。记
$$
       {\cal L}={\cal H}\oplus\overline{{\cal H}\otimes{\cal H}},
       \qquad e=(\Omega,0).
$$
固定 $s\in\mathbb R$。在 $\mathcal L$ 中取下列向量的闭线性张成，记其投影为 $P_i(s)$，
$$
       \left(a m\Omega,\
         e^{-s/2}\overline{a^*\Omega\otimes m^*\Omega}\right),
                        \qquad a\in A,\quad m\in M_i .
$$
对数用自然底。则
$$
 \boxed{\quad I(A:M_2)-I(A:M_1)
      =\int_{\mathbb R}\|(P_2(s)-P_1(s))e\|^2\,ds . \quad}             \tag{1}
$$
如果 $M_2=M_1\vee C$ 是分裂乘积，左边正是 $I(A:C\mid M_1)$。式 (1) 两端对条件区都取同一次增量，不需 $\Omega$ 对实际的有限矩阵调节循环。可以在三角面上先选几何内缩，保留其全部局域代数。

**证明。** $A\vee M_i$ 的真空态记 $\rho_i$，边际乘积记 $\sigma_i$。相对 Tomita 图从 $\rho_i$ 的物理 GNS 空间到 $\sigma_i$ 的张量积 GNS 空间，定义为 $x\Omega\mapsto x^*(\Omega\otimes\Omega)$ 的闭包。后一槽用分裂表示。两态正规且忠实，图核可取有限表 $\sum a_j m_j$，因为其单位球在两份表示中同时强星稠密。令 $\Delta_i$ 为该反线性算子的模平方。上述 $P_i(s)$ 是把此图的第二槽取共轭并缩放后的图投影，故
$$
       \|P_i(s)e\|^2
         =\langle\Omega,(1+e^{-s}\Delta_i)^{-1}\Omega\rangle .
$$
对 $\lambda>0$，
$$
       \int_\mathbb R
       \left(\frac1{1+e^{-s}\lambda}-\frac1{1+e^{-s}}\right)ds
                 =-\log\lambda .
$$
对每个 $\lambda$ 被积式不变号。$\Delta_i$ 在 $\Omega$ 上的一阶矩是一，故对数正部可积，负部用给定互信息的有限性。对两份谱测度取差，利用 $P_1(s)\le P_2(s)$ 就得 (1)。

## 两边试向量

令 $\iota:A\vee M_2\to B({\cal H}\otimes{\cal H})$ 为 $a m\mapsto a\otimes m$ 的正规延拓，$\Omega_2=\Omega\otimes\Omega$。取任意有界 $L:{\cal H}\to{\cal H}^{\otimes2}$，满足
$$
              Lx=\iota(x)L\qquad(x\in A\vee M_2).
$$
则
$$
         \big(L^*\Omega_2,-e^{s/2}\overline{L\Omega}\big)
                    \ \in\ (1-P_2(s)){\cal L}.
$$
直接配单个 $am$，两项均取同一矩阵元而符号相反。这样的向量已给整个垂直补。把两表示直和后取 $\Omega\oplus\Omega_2$ 及两个矩阵指标的标准放大，按[互补图证明](flip.md#互补式的图证明)取跨槽，交换子 Tomita 图核的非对角块正是这些交织算子。具体可用 $R=\{\mathrm{diag}(x,\iota(x))\}$，在 $({\cal H}\oplus{\cal H}^{\otimes 2})\otimes\mathbb C^2$ 上考虑 $R\bar\otimes B(\mathbb C^2)$ 及向量 $\Omega\otimes e_1+\Omega_2\otimes e_2$，两个对角分量各自循环分离。取交换子从第一表示到第二表示的那一格，即得所需图核。此处 $\iota$ 只用于方程和下式，允许两个 GNS 空间不等同。

于是有可用于上盖也可用于下盖的精确式
$$
 \boxed{\quad
 \begin{aligned}
  \|(P_2(s)-P_1(s))e\|^2
     =\inf_{x,L}\Big(&\|\Omega-x\Omega-L^*\Omega_2\|^2\\
                 &+\|e^{-s/2}\iota(x)^*\Omega_2-e^{s/2}L\Omega\|^2\Big)
 \end{aligned}\quad}                                                  \tag{2}
$$
其中 $x$ 只取 $A\vee M_1$，$L$ 只须交织 $A\vee M_2$。这是到 $P_1(s)\mathcal L\oplus(1-P_2(s))\mathcal L$ 的距离平方。尤其，被积式的尾部可用
$$
    \begin{aligned}
         \int_T^\infty\|(P_2-P_1)e\|^2 ds &\le e^{-T},\\
         \int_{-\infty}^{-T}\|(P_2-P_1)e\|^2 ds
            &\le\langle\Omega,\log(1+e^{-T}\Delta_2^{-1})\Omega\rangle .
    \end{aligned}                                                       \tag{3}
$$
第一行取 $x=1,L=0$。第二行只留 $P_2$。若 $A$ 是 $n$ 阶矩阵，可逐 Schmidt 方向估计第二行。具体地，在 $A\bar\otimes M_2$ 以根 Schmidt 展开记 $\Omega=\sum_j \sqrt{\lambda_j}e_j\otimes u_j$，按[互补式](flip.md)有 $\Delta_2=\bigoplus_j\lambda_j T_M^*T_M$。用逆算子 $T_D^*T_D$ 的图，$u_j$ 由第 $j$ 个系数 $1/\sqrt{\lambda_j}$ 的常数行取得，因此二次读数为 $1/\lambda_j$。于是 $\langle\Omega,\Delta_2^{-1}\Omega\rangle=\sum_j1/\lambda_j$，该粗界会依赖小本征值。下节保留不依赖最小本征值的对数界。

## 负端的熵尾

对上述矩阵根，由对数凹性，
$$
 \int_{-\infty}^{-T}\|(P_2-P_1)e\|^2 ds
     \le\sum_{j=1}^n\lambda_j\log(1+e^{-T}\lambda_j^{-2})
      \le 2n e^{-T/2}.                                                \tag{4}
$$
最后用 $\log(1+z^2)\le2z$。同式的第一份和适用于可数阶 I 型根，若 $\sum_j\lambda_j^{1-2p}<\infty$，$0<p\le1$，即得 $p^{-1}e^{-pT}\sum_j\lambda_j^{1-2p}$。对一般缩面根可在有分裂隙时先按[交换稿 (2)](flip.md)的单调性扩大到该种根，届时 $P_i$ 也需按新根定义。

在 02 [切盘 (5)][palm]，用 (1) 替换互信息差，仍须对根、方向和 $s$ 积分后取得 $o(h\delta^2)$。所以一条具体剩余问题是构造同时满足 (2) 两槽的 $x,L$，在所需负端窗内有足够好的平方误差。仅使 $\Omega$ 的第一槽恢复、或仅以根和远面间的无条件互信息给上盖都还不够。

[split]: ../../20261211-ising-c4-02-entropy/seam/split.md
[palm]: ../../20261211-ising-c4-02-entropy/seam/palm.md
