# 两端局域测量的联合极限

ising-max-03，Lacia。沿用[两尖乘积 (1)–(7)](separate.md)的实际切线、增广网、两份闭弧 $I,J$ 和全部候选输入。本页允许在移动波两槽之间作测量。结果对全部标准向量成立，不需一阶矩或有界制备。$\mathfrak A$ 是所有有界紧局域元的准局域代数，$N=EME|_E$，$E$ 是整锥标准投影。$P_I$ 是包含真空、天球能量只在 $I$ 的子空间投影。$\mathbb E_I:N\to\mathcal B(I)$ 是[角区 (1)](sky.md)的条件期望。

## 两份映射

有保幺完全正收缩 $\mathcal T_I,\mathcal T_J:\mathfrak A\to B(E\mathcal H)$，满足
$$
 \boxed{\begin{gathered}
  \mathcal T_I(A)=\mathbb E_I(EAE|_E)\quad(A\in\mathfrak A\cap M),\qquad
  \mathcal T_I(A)\Omega=P_I A\Omega,\\
  \mathcal T_I(\tau_x A)=\tau_x\mathcal T_I(A),\qquad
  P_I\mathcal T_I(A)P_I=P_I A P_I,\qquad
  [\mathcal T_I(A),\mathcal T_J(B)]=0.
 \end{gathered}}                                                     \tag{1}
$$
第三式右边取 $E$ 上的平移。每个有界菱形上两映射正规。任意 $A,B\in\mathfrak A$，在 $E$ 上弱算子收敛
$$
     \boxed{\quad
    U_{tf} E A\,\tau_{-ta}(B) E U_{-tf}
             \ \longrightarrow\ \mathcal T_I(A)\mathcal T_J(B).
          \quad}                                                     \tag{2}
$$
这里 $f=(\ell_a)_+$，$I=\{f=0\},J=\{\ell_a\ge0\}$。代入 $A=1$ 或 $B=1$ 给单腿公式；左侧对 $U_{tg}$ 及平移方向相反的交换版本也成立。$W$ 的定义域为 $P_I\mathcal H\otimes P_J\mathcal H$。

**证明。** 在 (2) 的两槽取 $C\Omega,D\Omega$，$C,D\in M'$。若 $A,B\in M$ 有界紧局域，按两尖稿的共轭提升，$C_t,D_t$ 均与 $A,\tau_{-ta}(B)$ 对易，且 $D_t^* C_t=(D^*C)_t$。故左侧配对等于
$$
       \langle U_{-tf}D^*C\Omega,A\tau_{-ta}(B)\Omega\rangle .
$$
用两尖稿 (2)，极限为
$$
 \langle D^*C\Omega,W(P_I A\Omega\otimes P_J B\Omega)\rangle
   =\langle C\Omega,\mathbb E_I(EAE)\mathbb E_J(EBE)D\Omega\rangle .
$$
第一步只使用原算子在端部代数的从属，不能把两个 $E$ 事先分别插在中间。稠密性给 (2)。另外 (5) 的单槽形式直接给所有 $A\in M$ 有
$U_{tf} E A E U_{-tf}\rightharpoonup\mathbb E_I(EAE)$。例如在 $N'\Omega$ 和真空之间测试即是 $U_{tf}$ 对 $\ker\mathcal E(f)$ 的弱极限，且整个轨道在 $N$ 中。也可在两份 $N'\Omega$ 间把算子移至真空腿。这表明对 $\mathfrak A\cap M$ 即便没有预先选定内菱形支撑也有 (1)。

一般紧局域 $A,B$ 可同时作充分大的未来时间平移，结果与所用平移无关，因为 $U_f$ 与平移强对易。以此定义两映射并得全部平移协变。特别若一枚元同时属某局域代数及 $M$，可用上一段的单腿极限验证相同。平移后两算子值在彼此对易的两弧代数，所以原算子值也对易。保持单位、完全正及局部正规来自平移、压缩和条件期望。准局域范数逼近给 (2) 的一般版本。由于 $P_I$ 约化平移和 $U_{tf}$ 在其上恒一，真空式及双压缩可从单腿极限直接取得。这不要求 $P_I$ 与原 $A$ 对易。

## 任何固定精度的局域仪器

对任意 $v\in E\mathcal H$，极限联合态在代数张量上的值由 (2) 给出。若 $v=W(v_1\otimes v_2)$ 为张量单位波，则
$$
     \lim_t\langle U_{-tf}v,A\,\tau_{-ta}(B)U_{-tf}v\rangle
                       =\langle v_1,A v_1\rangle\langle v_2,B v_2\rangle .
                                                                    \tag{3}
$$
一法是两尖稿 (3) 取 $v_j$ 的局域逼近，再用真实类空聚簇。由极化，一般张量像上的极限等于两个物理槽上的普通张量测量。若 $v\perp\operatorname{ran}W$，两尖稿给它与真空的所有固定两腿矩阵元趋零，但 (2) 的自身配对仍是一个态。

还有无速率的**整组强收敛**。另取一组有限个内部互不相交、覆盖单位圆的闭弧 $(I_j)$，网格直径趋零。非退化闭弧都可选作上述某个单位类空向量的负半弧。若 $A\in M$ 且 $\omega(A)=0$，则
$$
        \boxed{\quad
          \sum_j d_j\,\mathbb E_{I_j}(E A E)\ \longrightarrow 0
             \quad\text{在 }N'\Omega\text{ 上，}\quad |d_j|\le1 .
          \quad}                                                    \tag{4}
$$
在 $N'\Omega$ 的每枚固定向量上逐范数读，不主张通常的算子强极限。确实在真空上范数平方至多
$\sum_j\|P_{I_j} A\Omega\|^2$，这是角能量仅支于一片的总事件。真空项已去，固定端点无质量。对网格直径趋零，极限上盖是非真空单点支撑的概率，按非真空正质量为零。再交换任意一枚 $N'$ 元即可。若 $A$ 为一般紧局域中心化算子，作固定平移后可在相应移回的稠密域使用 (4)。

**限制。** 两腿测量的极限存在没有给 $WW^*=E$。尤其 (4) 只在同一枚固定算子上求和。若测量本身随弧缩窄而移动，真空总上盖未必趋零。
