# 原始磁窗上的反对称谱矩阵

本端 ising-c4-07，Lacia。采用[变高度 (1)–(5)](diagonal.md)、[球面坐标 (1)–(2)](coordinate.md)、t16x [弱交换 (3)–(5)](../../20261211-ising-kac-fold/generator/commutator.md)及其候选前提。全在实际切线的去常数二次空间，$A$ 为物理生成元，$B=L_{1+|y|^2}$，$T_i$ 为坐标稿的三个有界算子。写 $S_i=T_i-T_i^*$，$G_s=e^{-s B}$。磁面伸缩导子为 $\mathsf D=\mathsf D_y$，特殊共形导子为 $\mathsf K_i=\mathsf D_{2y_i y-|y|^2 e_i}$。$\partial_i$ 是实反对称平移导数。

## 结论

在全二次空间上定义有界反对称算子
$$
 \begin{aligned}
    D_s&=\tfrac14 B G_s S_3 B G_s,\\
    K_{i,s}&=\tfrac12 B G_s S_i B G_s +G_s\partial_i G_s
                         \qquad (i=1,2).
 \end{aligned}                                                       \tag{1}
$$
对任一紧支光滑面窗 $f$，有
$$
 \boxed{\qquad
      D_s\xi(f)\longrightarrow\mathsf D\xi(f),\qquad
      K_{i,s}\xi(f)\longrightarrow\mathsf K_i\xi(f)
                 \quad\text{于 }L^2(\pi).
      \qquad}                                                        \tag{2}
$$
左端的 $G_s$ 可换成任意实谱乘子 $E_s=\eta_s(B)$，只需 $E_s\to I$ 强且 $\sup_{0<s<1}(\|E_s\|+s\|B E_s\|)<\infty$。例如可以只留下 $\le C/s$ 的输出频率。换乘子后不再要求 (1) 反对称。

在 $B$ 的实本征基上以 $\lambda_m$ 表谱点，(1) 等价于
$$
 \begin{aligned}
    (D_s)_{mn}
         &=\tfrac12(\lambda_n-\lambda_m)e^{-s(\lambda_m+\lambda_n)} A_{mn},\\
    (K_{i,s})_{mn}
         &= e^{-s(\lambda_m+\lambda_n)}
               [(\lambda_n-\lambda_m)(J_i)_{mn}+(\partial_i)_{mn}] .
 \end{aligned}                                                      \tag{3}
$$
本征基用 t16v [紧预解 (3)](../../20261211-tangent-uniqueness/harnack/rotation/count.md)，以下证明不需离散谱。没有把 $B A$ 或 $B J_i$ 当成在原始磁窗上的二次算子。

## 证明

由 $T_i^*=C_i B^{-1}$，$C=(2J_1,2J_2,2A-B)$，对 $U,Z\in\operatorname{Dom}B$ 有
$$
       (B U,S_i B Z)=(C_i U,B Z)-(B U,C_i Z).
$$
这给 (3) 及 (1) 的配对解释。$\|A E_s\|+\|J_i E_s\|+\|\partial_i E_s\|\le C/s$，由共同图和物理谱锥。因此用[变高度 (1)](diagonal.md)，右端的 $G_s\xi(f)$ 换为 $Y_s(f)$ 时，整个配对在 $\|U\|=1$ 上的费用为 $o(1)$，这里测试取 $E_s U$。以下简记 $Y_s,\mathcal R_s$ 如该稿。先有
$$
 \begin{aligned}
    &(A E_s U,B Y_s(f))-(B E_s U,A Y_s(f))\\
    &\hspace{12mm}
            =(A E_s U,\mathcal R_s(f))
                          +(E_s U,\mathcal R_s'(f/w)).
 \end{aligned}                                                       \tag{4}
$$
确实 $B A Y_s(f)= A^2 Y_s(w f)-\mathcal R_s'(f/w)$，由 $\partial_s Y_s(f/w)=-A Y_s(f)$ 在共同图成立。首项对应的向量强趋零，因为 $\mathcal R_s/s$ 有强极限且 $s(A E_s)^*$ 一致有界、在 $\operatorname{Dom} A$ 上强趋零，故在全空间强趋零。第二项对应向量强趋 $2\mathsf D\xi(f)$。配上 $1/2$ 得 (2) 首式。

由[变高度 (5)](diagonal.md)，与[逐高度式 (4)](rotation.md)相同的消去给
$$
 \begin{aligned}
  &(J_i E_s U,B Y_s(f))-(B E_s U,J_i Y_s(f))\\
  &\quad=(J_i E_s U,\mathcal R_s(f))
                -s(B E_s U,\partial_iY_s(w f))\\
  &\qquad\quad+(E_s U,\mathcal R'_s(y_i f/w)
                   -\partial_iY_s(w f)+s A\partial_iY_s(w^2 f)).
 \end{aligned}                                                       \tag{5}
$$
这里 $J_i A Y_s(w f)=A^2Y_s(wy_i f)+s A\partial_iY_s(w^2 f)-\partial_i Y_s(w f)$，也可直接对变高度稿 (5) 中的 $s$ 求导。第二行两个配对对应向量强趋零，前项同 (4)，后项用 $\partial_iY_s(w f)\to\partial_i\xi(w f)$ 且 $s B E_s\to0$ 强。末行对应向量强趋 $2\mathsf D\xi(y_i f)-\partial_i\xi(w f)$。加上平移项得
$$
        2\mathsf D\xi(y_i f)-\partial_i\xi(|y|^2 f)
                         =\mathsf K_i\xi(f).
$$
(2) 得证。

## 供检验的纯谱形式

在 (3) 中将输入输出均截为 $\lambda_n,\lambda_m\le s^{-2}$，对 (2) 无影响。确实在 (1) 任一端去掉的谱乘子连同一次 $B$ 的范数至多 $C s^{-2}e^{-1/s}$，另一端代价至多 $C/s$。将截短矩阵记为 $\widehat D_s,\widehat K_{i,s}$。令 $\phi$ 为二维标准高斯密度，$f_R$ 为其趋于 $\phi$ 的光滑紧支截断，收敛取 Schwartz 拓扑。记 $p_R,q_{i,R}$ 为 $\xi(f_R),\xi(y_i f_R)$ 在同一基上的系数列。则 t16x [弱交换符号 (3)](../../20261211-ising-kac-fold/generator/commutator.md)在给定切线上等价于
$$
 \boxed{\quad
   \lim_{R\to\infty}\lim_{s\downarrow0}
      \sum_{i=1}^2 p_R^\mathsf{T}
            \big(\widehat K_{i,s}\widehat D_s
                    -\widehat D_s\widehat K_{i,s}
                    -\widehat K_{i,s}\big) q_{i,R}\le 0 .
    \quad}                                                          \tag{6}
$$
因为矩阵反对称，乘积只需对每个输入一次强收敛。由 (2) 及磁面导子在磁窗上的 Schwartz 连续性，两层极限均存在。若对每条实际切线有 (6)，由所引选择稿即得完整 C。反向在尺度律下取等。(6) 的符号仍待证明。没有从矩阵交换子的迹为零推出此处的非对角配对为零。
