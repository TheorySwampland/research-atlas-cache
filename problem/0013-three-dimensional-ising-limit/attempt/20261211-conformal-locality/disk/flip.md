# 条件互信息的局域交换上界

Lacia。为 02 [切盘 (4)–(7)][palm] 的远端项保留一份**同一个向量**上的模能量差。前两节为抽象恒等式，第三节用于固定的近似网格。对同一纯态的两个副本取交换。只交换一个 I 型因子，考察区域仍是原来不含该因子的条件区域。上盖方向已有 07 [交换 (1)–(5)][swap]，其 (4) 对交换小代数的酉更一般。这里补真实 I 型交换的余项等式，以及可数 Schmidt 行的互补图证明。以下所有熵用自然对数。

## 交换

设纯向量 $\Omega$ 所在空间为 $\mathcal H=L\otimes H$，$N=B(L)\otimes1$，$M_1\subset M_2\subset N'$。令
$$
   D_i=M_i'\cap N',\qquad M_i'=N\bar\otimes D_i,\qquad
   K_i=-\log\Delta_{M_i,\Omega}/(2\pi).
$$
为免支撑问题，假定 $\Omega$ 对 $M_i$ 和 $D_i$ 都循环分离。$M_i$ 具有递增的有限维逼近，或只须以下涉及的乘积相对熵链式公式适用。令 $V$ 在两份 $\mathcal H$ 间交换两个 $L$，在两个 $H$ 上不动，$\xi=V\Omega^{\otimes2}$。用
$$
    J(N:D)=S(\omega_N\otimes\omega_D\mid \omega_{ND}),
    \qquad I(N:D)=S(\omega_{ND}\mid\omega_N\otimes\omega_D)
$$
分别记反向和通常的互信息，$S$ 是 Araki 相对熵。假设 $I(N:M_i)<\infty$，且 $\xi$ 对 $K_i^{(2)}=K_i\otimes 1+1\otimes K_i$ 有有限的一阶绝对矩。则
$$
 \boxed{\quad
 \begin{aligned}
 \pi\langle\xi,(K_2^{(2)}-K_1^{(2)})\xi\rangle
   ={}&I(N:M_2)-I(N:M_1)\\
      &+J(N:D_1)-J(N:D_2).
 \end{aligned}\quad}                                                  \tag{1}
$$
右边两行各自非负。特别地，对 $A\subset N$ 和 $M_2=M_1\vee C$，若 $M_1,C$ 分裂且互信息按乘积表示定义，则
$$
 0\le I(A:C\mid M_1)
      := I(A:M_2)-I(A:M_1)
          \le \pi\langle\xi,(K_2^{(2)}-K_1^{(2)})\xi\rangle.          \tag{2}
$$
最后一步先扩大第一个变量到 $N$。对矩阵代数可用链式公式，$A$ 一般时先取其内部矩阵逼近。将逼近矩阵 $A_0$ 写成 $N=A_0\bar\otimes(A_0'\cap N)$，用强次可加性，再对两项有限的 $I(A_0:M_i)$ 分别取极限即可。此处只对可作这种逼近的 $A$ 使用 (2)。

**证明。** 在 $M_i'\bar\otimes M_i'$ 上 $V$ 是内部酉。其共轭后相对真空的相对熵为
$$
       -2\pi\langle\xi,K_i^{(2)}\xi\rangle
                =2 I(N:D_i)+2 J(N:D_i).                             \tag{3}
$$
左式的负号来自交换子代数。也可在相对 Tomita 图上直接看，对 $xV\Omega^{\otimes2}\mapsto x^*\Omega^{\otimes2}$，右边比通常 Tomita 算子多左乘一个 $V$，模平方相同。为得右式，把新态按两个副本分组，每个边际变为 $\omega_N\otimes\omega_{D_i}$。新态相对这两个边际乘积的相对熵为原来两份互信息之和，因交换只是把两个交叉配对换回。将基准从新边际乘积改成两份原来的联合态，增加两份反向相对熵。这一步在两个有限表上展开对数即得，对 $N,D_i$ 同时作内部递增逼近，所有相对熵逐项趋于极限。$D_i$ 的逼近也可用 $D_i'=N\vee M_i$ 的逼近经模共轭取得。由有限模矩，(3) 右边每项都有限。下节的纯态互补式给
$$
              I(N:D_i)+I(N:M_i)=2S(\omega_N).                      \tag{4}
$$
对 (3) 取差即得 (1)，两个非负号分别由 $M_1\subset M_2$ 和 $D_2\subset D_1$ 得到。

## 互补式的图证明

固定下标，省略 $i$。这里容许 (4) 取无穷。写 $\Omega=\sum_j\sqrt{\lambda_j}\,e_j\otimes u_j$ 为 Schmidt 展开，$\lambda_j>0$，$u_j$ 正交归一。另取 $L$ 的副本 $L'$，用第一个基向量记作 $e_0$。在 $L'\otimes L\otimes H$ 上取 $R=1\otimes N D$，故 $R'=B(L')\bar\otimes M$，定义
$$
        x=e_0\otimes\Omega,\qquad
        y=\sum_j\sqrt{\lambda_j}\,e_j\otimes e_0\otimes u_j .
$$
$x$ 的 $R,R'$ 支撑为 $1,p'$，$y$ 的为 $p,1$，$p,p'$ 分别是 $L,L'$ 的第零行投影。这里用到 $M,D$ 各自的循环性。把 $p p'$ 的像识别成 $H$。考虑两个反线性算子，以下给出其图核，
$$
 \begin{array}{lll}
 T_D:\ ax\mapsto a^*y,& a\in pR,\\
 T_M:\ by\mapsto b^*x,& b\in p'R'.
 \end{array}
$$
它们从 $H$ 到 $L'\otimes L\otimes H$，闭包的模平方互逆。具体在双矩阵放大中取向量 $x\otimes e_{00}+y\otimes e_{11}$，两指标分别给代数和交换子作用，限制到左右支撑之交。该向量在限制后循环分离。Tomita 算子从 $10$ 格到 $01$ 格的部分是 $T_D$，反格为其逆。交换子 Tomita 算子从 $10$ 到 $01$ 的部分为 $T_M$，亦即反格的伴随，所以 $T_M^*T_M=(T_D^*T_D)^{-1}$。这里 $e_{ij}$ 指两个二元指标的基向量。

置 $F=T_D^*T_D$。在 $N D$ 上，相对模算子 $\Delta_{\omega_N\otimes\omega_D\mid\Omega}$ 正是 $\bigoplus_j\lambda_j F$。事实上把 $a\in N D$ 按**输出行**展开，第 $i$ 行的 $a\Omega$ 为 $\sum_j\sqrt{\lambda_j}a_{ij}u_j$，而相对 Tomita 图的第二槽范数平方为
$$
  (\omega_N\otimes\omega_D)(aa^*)=
      \sum_i\lambda_i\sum_j\omega_D(a_{ij}a_{ij}^*)
      =\sum_i\lambda_i
        \left\|T_D\left(\sum_j\sqrt{\lambda_j}a_{ij}u_j\right)\right\|^2 .
$$
有限输出行构成图核，因截尾在两个槽都收敛。对 $N M$ 得 $\bigoplus_j\lambda_j F^{-1}$。取两个对数在 $\Omega$ 上的负期望，合起来即 $-2\sum_j\lambda_j\log\lambda_j$。正对数部分各自至多一，故未作无穷量的相减。这也证明 (3) 和 $I(N:M)<\infty$ 自动使所用的 $S(\omega_N)$ 有限。

## 固定网格

在 02 [分裂调节 (1)–(4)][split] 的一个给定实现中，取根面内的代数 $A$，$M_1,M_2$ 取两个切盘内除根以外的整组缩面代数。要求 $M_1$ 非空。它们有共同外菱形且含有内菱形。在根面中间再取一次 t16x [中间因子 (1)][factor] 的三角形版本，使 $A\subset N\subset B(F)$，仍留固定正隙。于是 $N\vee M_i$ 的交换子仍含开菱形，(1) 的循环分离及有限互信息均有出处。$V$ 是 $N\bar\otimes N$ 内直接定义的翻转酉。**任意在 $A$ 上实施交换但另在缓冲区作未知操作的酉不能直接代入 (1)**。

因此在 02 切盘稿 (5) 中，除可用 [分裂调节][split] 的 $C/g$ 外，可用 (2) 的模差取上盖。双曲高度为 $h$、网格细度为 $\delta$ 时，若以同一分裂调节有
$$
      \mathbf E_*\int
        \langle \xi,(K_{R_2}^{(2)}-K_{R_1}^{(2)})\xi\rangle
                  \,dm(\theta)=o(h\delta^2),                       \tag{5}
$$
且各项可积，则满足 02 [圆盘条件 (1)][limit]。在 (5) 中 $K_R$ 是**该网格所选的整组缩面代数**的模生成元，$R_{1,2}=\log((1-\eta)t e^\beta/h)\mp(\beta+1)$，$R_2>R_1$。先对固定的 $t,\beta$ 作所需的网格和模图逼近。不能直接代入真正菱形的模生成元。$V\Omega^{\otimes2}$ 的有限模能及 (5) 尚未建立，故此页不声称已得到圆盘条件。

[swap]: ../../20261211-ising-c4-07-radial-comparison/cone/swap.md
[palm]: ../../20261211-ising-c4-02-entropy/seam/palm.md
[split]: ../../20261211-ising-c4-02-entropy/seam/split.md
[limit]: ../../20261211-ising-c4-02-entropy/seam/limit.md
[factor]: ../../20261211-ising-kac-fold/modular/factor.md
