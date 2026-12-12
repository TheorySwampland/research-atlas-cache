# 向内生成元的同时相加

使用[稀疏窗](../global/sparse.md)的向内定义与 [08 楔代数](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)。以下在任一单枚实际切线的 Hilbert 空间 $\mathcal H$ 上，$\mathcal N$ 为楔代数，真空 $\Omega$ 循环分离。沿边界的正零平移 $T(s)=e^{isb}$ 对 $s>0$ 向内。记 $\tau_s=\operatorname{Ad}T(s)$。由平移的真空唯一性、单射线谱投影为零及推进，$T(-s)$ 在 $s\to\infty$ 时弱趋 $|\Omega\rangle\langle\Omega|$。具体在 $b>0$ 上由[光向乘法](../wave/sector.md)的 $db/b$ 表示用 Riemann–Lebesgue，$\ker b$ 只有真空。在含中心的直积分中本结论应逐纤维使用，不能把极限投影替成单个外部真空。

## 联合谱

令 $L_i$ 是任意族强交换的正向内生成元，各与 $b$ 强对易并消灭真空。可包括 $b$ 自身和加回横向质心的各个非负光线剖面，也可包括[原子分量](../global/sparse.md)和[维数分量](../commutator/dimension.md)。不要求 $L_i$ 有共同上界。则对任意有限子表，联合谱 $\Sigma$ 满足
$$
                          \boxed{\ \Sigma+\Sigma\subset\Sigma\ }.   \tag{1}
$$
若各 $L_i$ 还受同一个推进群以一次权缩放，则 $\Sigma$ 是闭凸锥。特别，若 $0\le L\le b$ 及其余同一推进条件成立，$b^{-1}L$ 在 $b>0$ 的谱为闭区间。若它是投影，则只能为零或恒等。对任意有限个非负分量 $L_i\le b$，在 $b>0$ 的比值 $L_i/b$ 亦有凸联合谱。

## 乘积态的极限表示

对有限张量和 $v=\sum_\ell A_\ell\Omega\otimes B_\ell\Omega$，$A_\ell\in\mathcal N,\ B_\ell\in\mathcal N'$，定义
$$
          I_s(v)=\sum_\ell A_\ell \tau_{-s}(B_\ell)\Omega,
                                      \qquad s>0 .
$$
这是代数张量积上的线性映射，因为两端以向量确定对应算子。下列论证只对逐个固定张量求极限，无需 $I_s$ 在完成空间上一致有界。对任意 $v,w$，
$$
                   \lim_{s\to\infty}\langle I_s(v),I_s(w)\rangle
                                            =\langle v,w\rangle .   \tag{2}
$$
确实 $\tau_{-s}(\mathcal N')\subset\mathcal N'$，所以对单张量把左端写为 $\langle\Omega,A^*C T(-s)B^*D\Omega\rangle$ 即得。

给任意与 $T(s)$ 对易的酉 $U$，设 $U\Omega=\Omega$ 且 $U\mathcal N U^*\subset\mathcal N$。记 $C_U=U C U^*$。则
$$
 \begin{aligned}
   &\langle A\tau_{-s}(B)\Omega,U C\tau_{-s}(D)\Omega\rangle\\
     &\qquad=\langle\Omega,A^* C_U T(-s) B^* U D\Omega\rangle\\
     &\qquad\longrightarrow
            \langle A\Omega,U C\Omega\rangle
                     \langle B\Omega,U D\Omega\rangle .             \tag{3}
 \end{aligned}
$$
第二行只将 $\tau_{-s}(B^*)$ 移过 $A^* C_U$。**不要求** $U D U^*\in\mathcal N'$。

为明确 (3) 的作用，把有界向量族 $(\xi_s)_{s\ge1}$ 按范数趋零的族取商，商范数为 $\limsup_{s\to\infty}\|\xi_s\|$。由 (2) 和循环性，$I_s$ 给出 $\mathcal H\otimes\mathcal H$ 到该完备赋范空间的等距嵌入 $\mathcal I$。固定有界算子 $U$ 逐项作用于商空间。由 (3)，对代数张量积中的 $v,w$ 有
$$
   \lim_{s\to\infty}\|U I_s(v)-I_s(w)\|^2
                                   =\|(U\otimes U)v-w\|^2.
$$
因而 $\mathcal I(U\otimes U)=U\mathcal I$，并可反转取 $U^*$。这说明同时对任意多个这样的酉及其逆成立，不必在含有负时间的乘积上假定向内性。

取 $U=e^{it L_i}$，$t\ge0$，再取有限个任意次序和符号的乘积。对代数张量 $v,w$，逼近 $(U\otimes U)w$ 后仍有矩阵元极限 (3)。故对任一单张量 $A\Omega\otimes B\Omega$，$I_s$ 的有限表联合谱分布弱趋两端谱分布的卷积。这一步可以直接对全部实 Fourier 参数使用，由特征函数连续性定理得出。右侧的有限测度由 (2) 有正确总质量。每份 $I_s$ 的分布支在 $\Sigma$，而单张量各端可分别按范数逼近任意两向量。谱测度随向量按全变差连续，故任意两向量的联合律卷积也支在 $\Sigma$。对两个谱点各取任意小邻域上的单位向量，由闭性得 (1)。推进给共同正数缩放。加入 $b$ 一列并在 $b=1$ 取截面，即得比值的断言。谱支撑的结论没有将任意向量谱分布的卷积断言为原谱表示中的正规态。

## 物理平移

同一 $\mathcal I$ 还交织全部物理平移 $V(d)$ 与 $V(d)\otimes V(d)$。固定 $d$，先取 $A,C$ 在楔内足够深的开菱形中，$B,D$ 在相反楔内足够深的开菱形中，使各自平移 $d$ 后仍在相应的楔。由真空的局部循环性这些向量仍稠密。此时
$$
     V(d) I_s(A\Omega\otimes B\Omega)
       = I_s\big(V(d)A\Omega\otimes V(d)B\Omega\big)
$$
逐个 $s$ 成立，故可取商再按范数延拓。这也允许把与所有 $L_i$ 强交换的平移生成元加进 (1)，即使它们没有正谱。

若 $A,B$ 为保持上述严格余量的光滑平移卷积，则任一固定阶物理平移导数作用 $I_s(A\Omega\otimes B\Omega)$ 后的范数都有与 $s$ 无关的上盖。直接对两个因子作 Leibniz 展开即可，因为平移后的算子范数不变。任一有限平移导数乘积的极限内积亦按 (2) 取两份平移相加。这些上界可依赖 $A,B$ 的卷积宽度。

作为例子，记物理平移为 $a,b,k$，$M^2=2ab-k^2$。两端 $b_i>0$ 时，张量空间上的总质量为
$$
       M_{\rm tot}^2=(b_1+b_2)
                    \left(\frac{M_1^2}{b_1}+\frac{M_2^2}{b_2}\right)
                  +b_1 b_2\left(\frac{k_1}{b_1}-\frac{k_2}{b_2}\right)^2 .
$$
相应光线的未归一位置测度为 $b_1 p_1+b_2 p_2$，原子或维数标记也分别相加。这两句话指上述同一个嵌入对相应酉群的交织，没有假定总质量与位置测度彼此交换。由于 $T(-s)$ 不是推进或反向零旋转的不变量，不能据此把这两类 Lorentz 生成元换成固定张量上的和。
