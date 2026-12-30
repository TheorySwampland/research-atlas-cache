# 二自旋和四自旋测量

记号见 [原格期望](ATTEMPT.md#一组格点测量)。下面先给出只涉及磁场的陈述，再固定应力张量的单位。两步都适用于同一临界态的每一个归一化磁场极限。

## 磁场标度维数

**命题。** 取任意 Ising II 的磁场见证 $(z,\mu,R,\Delta_\sigma)$。对每个固定 $b>1$，$q_n,q_{\lfloor bn\rfloor}$ 最终严格为正，且

$$
\boxed{\displaystyle
\Delta_\sigma=\lim_{n\to\infty}
\frac{\log(q_n/q_{\lfloor bn\rfloor})}{2\log b}.}
\tag{1}
$$

取 $b=2$ 就是 [已有的 $d_n$](ATTEMPT.md#共同结论)。这一步不需要选取 $\ell_D,\ell_F,T,C_T$。

记 $z_n=z(1/n)$。[磁场的轴向二点极限][axis] 对任意固定 $t>0$ 给出

$$
z_n^2 q_{\lfloor tn\rfloor}\longrightarrow t^{-2\Delta_\sigma}.
$$

这里要用从磁场收敛到格点二点的结论。只知道场在光滑测试上收敛时，不能直接把测试换成格点。一个使用反射比较和两只小磁窗的推导见 [原格读数](../20261215-stress-under-e/argument.md#原格读数)。

取 $t=1,b$，两极限均正。先在相同格距下相除，$z_n^2$ 逐项消去。对极限 $b^{2\Delta_\sigma}$ 取对数即得 (1)。[原 Lean 证明][dimension] 直接处理 $b=2$，任意实数 $b>1$ 是上述轴向极限的推论。

## 应力二点系数

**命题。** 仍用上面的磁场见证。取任意实现 [Ising III 的应力结论][stress] 的正定标 $\ell_D,\ell_F$、插入 $T$ 和正二点系数 $C_T$。则 $A_n,M_n$ 最终严格为正，且

$$
\boxed{\displaystyle
C_T=\lim_{n\to\infty}\frac{9 d_n^2}{2\pi^2}
       \frac{q_{2n}^2 A_n}{M_n^2},
\qquad
\frac{C_T}{C_T^{\mathrm{free}}}
 =\lim_{n\to\infty}48d_n^2\frac{q_{2n}^2 A_n}{M_n^2}.}
\tag{2}
$$

第一式按单位平移荷归一，第二式以一枚自由实标量为单位，$C_T^{\mathrm{free}}=3/(32\pi^2)$。已知 Ising II、III 的存在性后，原格测量的极限对任意上述选择都相同，因为每一项只含 $\nu$ 和 $n$。

**同一剪切的两次标定。** 取 $W=\operatorname{diag}(1,-1,0)$。固定模板满足 $W:B=-J/\ell_D$。由 [分离二点和磁三点][normal]，

$$
\frac{n^6 A_n}{\ell_D^2}\longrightarrow 2C_T,\qquad
\frac{n^3 M_n}{\ell_D q_{2n}}\longrightarrow \frac{3\Delta_\sigma}{\pi}.
\tag{3}
$$

第一式用 $I_{e_3}WI_{e_3}=W$ 和 $W:W=2$。第二式的两个磁点位于 $\pm e_1$，相距二，故用 $q_{2n}$。将 $\langle T_W(0)\sigma(e_1)\sigma(-e_1)\rangle$ 除以磁二点，距离因子留下 $2^3$，极化收缩为一。$J$ 的负号抵消 $-3\Delta_\sigma/(8\pi)$ 的负号。由于 $\Delta_\sigma>0$ 和 $\ell_D>0$，这里实际得到 $M_n>0$ 最终成立。

于是 $g_n=3d_n q_{2n}/(\pi M_n)$ 满足 $g_n\ell_D/n^3\to1$。将它代入 $\tfrac{1}{2}g_n^2 A_n$ 得 (2)。同一个 $g_n$ 的三次方用在 [六自旋测量](../20261216-stress-observable/three-point.md#推导)，因此保留其符号很重要。

## 单位二点的磁磁应力系数

取 $\widehat{T}=T/\sqrt{C_T}$，保留 [磁三点公式][normal] 中 $\widehat{V}\otimes\widehat{V}-\mathbf{1}/3$ 这一张量结构。设该结构在 $\langle\widehat{T}\sigma\sigma\rangle$ 的系数为 $\lambda_{\sigma\sigma\widehat{T}}$。由 (3) 直接相除，

$$
\boxed{\displaystyle
\lambda_{\sigma\sigma\widehat{T}}
=-\frac{3\Delta_\sigma}{8\pi\sqrt{C_T}}
=-\lim_{n\to\infty}\frac{M_n}{4\sqrt{2}\,q_{2n}\sqrt{A_n}}.}
\tag{4}
$$

这个比值只需一次磁点间距和两种四自旋测量。它是 $\Delta_\sigma,C_T$ 的函数，不增加独立数据。若磁点对展开中用的是 $T$ 而非 $\widehat{T}$，投影系数为 $-3\Delta_\sigma/(8\pi C_T)$，见 [磁点对恢复](../20261216-stress-observable/fusion.md#磁点对)。

[axis]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/stress-tensor-lean/output/StressTensor/Magnetic.lean#L83
[dimension]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/stress-tensor-lean/output/StressTensor/Measurement/Axis.lean#L61
[stress]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/main/QFTModel/Ising3D/QuantumFieldTheory/StressTensor/Challenge.lean#L19
[normal]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/main/QFTModel/Ising3D/QuantumFieldTheory/StressTensor/Definition/Normalization.lean#L20
