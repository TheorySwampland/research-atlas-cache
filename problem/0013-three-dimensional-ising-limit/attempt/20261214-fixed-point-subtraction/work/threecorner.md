# 包含增量趋零时只要三个角收敛

用[包含增量 (1)–(2)](gain.md)、02 [有限余循环 (1)][cocycle]及其前件。这里只用普通模酉，不需要取单项熵的连续极限。

## 1　命题

在同一可分 Hilbert 空间和同一向量 $\Omega$ 上，设 $P_j\subset Q_j$，$X_j\subset Q_j'$，三者均有[内部矩阵逼近](gain.md)。$P_j$ 的逼近矩阵可选成在 $P_j$ 中有一枚极小投影等价于 $1$，即每个所选矩阵因子中的首个对角单位是 $P_j$ 内一枚等距算子的像投影。用 $PX$ 略记 $P\vee X$。设 $\Omega$ 对 $P_j,Q_j,P_jX_j,Q_jX_j$ 都循环分离。存在固定代数 $E\subset (Q_jX_j)'$ 对充分大 $j$ 成立，且 $\Omega$ 对 $E$ 循环。记 $D_M(t)=\Delta_M^{-it}$。

假设
$$
  N(P_j,Q_j;X_j)\longrightarrow0,\qquad
  \Delta_{P_j}^{it}\to A(t),\quad
  \Delta_{Q_j}^{it}\to B(t),\quad
  \Delta_{P_jX_j}^{it}\to C(t)
$$
逐个实参数强收敛，三个极限都是强连续酉群。再假定某个有循环向量 $\Omega$ 的固定代数 $P_*$ 在有界元上可用 $P_j$ 一致有界强星逼近。则
$$
 \boxed{\qquad                    C(t)A(-t)B(t)
                      \ \text{是强连续酉群} .\qquad}                \tag{1}
$$
若第四角本来也有模酉强极限，它就是 (1)。本次只需 (1) 本身。特别地，**不需要第四角的几何对偶**。

用于平直或剖面楔时，关于极小投影的前提容易满足。由[剖面位移][profile]及[磁网识别][real]只需看普通楔。用零时底面内的紧含大方框穷尽，每对嵌套且有正距余量的框之间用[分裂中间因子][split]。在无限 I 型因子 $\mathcal B(\mathcal H_0)$ 内，对任意有限表选足够大维首块，再将 $\mathcal H_0$ 写成无穷份同维块的和，各块用同一首块矩阵。作为首块的有限秩投影趋于单位，给出强星逼近，每个对角单位的像仍无限维。逐个有限表选择即够。

## 2　固定一档先作共同的矩阵逼近

固定 $j$ 暂略下标。取所给 $F\subset X$ 的矩阵逼近，再取 $P$ 的逼近矩阵 $P_0$，其矩阵单位为 $e_{ik}$。在 $Q$ 中有
$$
      P_0'\cap Q \simeq e_{11}Qe_{11}\simeq Q .
$$
第一同构的逆将 $y$ 送到 $\sum_i e_{i1} y e_{1i}$，第二同构由题中等距算子给出。因此在 $P_0'\cap Q$ 内可取矩阵逼近 $L$，$Q_0=P_0\vee L$ 逼近 $Q$。所有同构都正规，等距算子的左右乘法也直接保有界强星逼近。三个矩阵 $L,P_0,F$ 两两对易，联合矩阵带忠实态。

对固定 $F$，由有限侧相对熵从下逼近的证明，$I(F:P_0)\to I(F:P)$，并且 $I(F:Q_0)\le I(F:Q)$。因而可以在四份模酉都逼近到指定精度的同时，保证
$$
       I(L:F\mid P_0)
             \le N(P,Q;X)+1/j .                                    \tag{2}
$$
具体精度先用可数稠密向量的前 $j$ 项、每份模图投影及闭包投影来指定。对 $X,P$ 两列取足够精细的 $F,P_0$，再为此 $P_0$ 取足够精细的 $L$。每角可强星逼近所需矩阵元，用共同代数包含与 Tomita 图稠密核得图投影强逼近，见[四角的极限][cocycle]。逼近 $P_*$ 的前 $j$ 份测试也可放进 $P_0$ 一同办理。对 $j\to\infty$，需用的前三个角的模酉在矩阵闭包外补零后有指定的强极限。为说明这一点，先用给定模酉强收敛和 Stone 定理得相应模生成元的预解强收敛，连续截断得真空模算子的 $(1+\Delta)^{-1}$ 强收敛。极限均在 $0,1$ 没有原子。各档矩阵图第一块逼近到同一极限，再作连续截断，逐个实参数的模酉极限即得。第四角即便模图未知，其矩阵闭包投影也强趋于一，因为含 $P_0$，而 $P_*\Omega$ 稠密。

## 3　从三个角迫出第四个群律

对所得矩阵表采用[有限余循环 (1)][cocycle]，记四个角依次为 $00=P_0,\ 10=Q_0,\ 01=P_0 F,\ 11=Q_0 F$。由 (2) 抽子列，对几乎所有实 $t$，
$$
        U=\rho_{10}^{it}\rho_{11}^{-it},\qquad
        V=\rho_{00}^{it}\rho_{01}^{-it},\qquad
                    \|(U-V)\Omega\|\to0 .
$$
$U,V$ 均与 $E$ 对易，故差强趋零。取 $a,b\in P_*$ 的一致有界逼近 $a_j,b_j\in P_0$，先取足以在真空上稠密的可数份。用 $\sigma_{ik}^t$ 表相应矩阵模作用。对固定好参数，
$$
 \begin{aligned}
   \langle \sigma^t_{11}(b_j)\Omega,\sigma^t_{01}(a_j)\Omega\rangle
      &=\langle U\sigma^t_{11}(b_j)\Omega,
                                     V\sigma^t_{01}(a_j)\Omega\rangle+o(1)\\
      &=\langle\sigma^t_{10}(b_j)\Omega,
                                   \sigma^t_{00}(a_j)\Omega\rangle+o(1).
 \end{aligned}
$$
第一行只要第二槽强收敛，因为先把两槽都乘 $U$，再在第二槽换 $V$。第二行用 $\sigma_{10}^t(b_j)U\Omega$ 和 $\sigma_{00}^t(a_j)V\Omega$，把后者的 $V\Omega$ 换成 $U\Omega$，再用 $U\Omega$ 在 $10$ 角仍是原态。

第二槽的极限是 $C(t)a\Omega$，右端极限为 $\langle B(t)b\Omega,A(t)a\Omega\rangle$。故第四角的模酉在 $b\Omega$ 上弱趋于 $C(t)A(-t)B(t)b\Omega$。极限酉及收缩界给强收敛。矩阵模酉补零后仍满足乘法律，故 (1) 中的映射在 $t,s,t+s$ 同属满测集时满足乘法律。在平面上这是满测集。由已知三群的强连续性延拓到全部实对，证 (1)。

[cocycle]: ../../20261211-ising-c4-02-entropy/cocycle.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[real]: ../../20261213-bridge-entropy/work/kkstrip.md
[split]: ../../20261211-ising-kac-fold/modular/factor.md
