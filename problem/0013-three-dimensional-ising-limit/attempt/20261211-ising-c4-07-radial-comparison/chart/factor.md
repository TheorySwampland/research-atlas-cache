# 两个互斥端点上的精确张量积

采用[同时相加](addition.md)的单纤维前提，$T(s)=e^{isb}$，$s\to+\infty$ 时 $T(\pm s)$ 弱趋真空投影。设 $L,R$ 为强交换、固定真空的正向内生成元，$L+R=b$。例如用[总量比较](order.md)中的互斥标签及其补，或者对任一 Borel 横向集合 $I$ 取 $L=b p(I),\ R=b p(I^c)$。定义
$$
     P=\mathbf1_{\{0\}}(R),\quad Q=\mathbf1_{\{0\}}(L),\qquad
     \mathcal A=\mathcal N\cap\{R\}',\quad
     \mathcal D=\mathcal N'\cap\{L\}' .
$$
对无界算子写交换子代数，意为与整个酉群对易。两个投影均保留真空。

## 结论

取全部与 $b,L,R$ 强对易且固定真空的正向内生成元 $H$，以下精确等式中的相加先对分解 $H=H_P+H_Q$ 的情形使用，其中 $0\le H_P\le C L,\ 0\le H_Q\le C R$ 均为同类生成元，且强交换。这包括所有原始有界非负剖面和相应标记剖面，只要分解来自同一容许测度的分割。则
$$
 \boxed{\quad
  \begin{gathered}
     \overline{\mathcal A\Omega}=P\mathcal H,\qquad
     \overline{\mathcal D\Omega}=Q\mathcal H,\\
     V:P\mathcal H\otimes Q\mathcal H\longrightarrow\mathcal H,\qquad
         V(A\Omega\otimes D\Omega)=AD\Omega
                       \quad\text{为等距映射},\\
      e^{itH}V=V(e^{itH}|_{P\mathcal H}\otimes e^{itH}|_{Q\mathcal H})
                               \qquad(t\in\mathbb R).
  \end{gathered}\quad}                                              \tag{1}
$$
与[相加稿 (1)](addition.md)不同，这一张量积确实嵌入原 Hilbert 空间，不需沿平移取极限的商空间，但须先有端点上的非真空谱质量。

## 两个固定代数

对 $A\in\mathcal N$，取
$$
         A_t=\frac1t\int_0^t e^{isR} A e^{-isR}\,ds\in\mathcal N .
$$
范数一致有界，$A_t\Omega\to P A\Omega$。任一弱算子聚点都与 $R$ 强交换，因将积分段平移固定距离的范数误差趋零。故 $P A\Omega\in\mathcal A\Omega$，循环性给首式。对 $\mathcal N'$ 用 $e^{-isL}$，即得另一式。由分离性亦知，若 $A\in\mathcal N$ 且 $A\Omega\in P\mathcal H$，则 $A\in\mathcal A$，因为 $e^{isR}Ae^{-isR}\in\mathcal N$ 在 $s\ge0$ 时与 $A$ 有同一真空向量。$\mathcal N'$ 对 $Q$ 同理。

对 $A\in\mathcal A,\ D\in\mathcal D$，有
$$
       \operatorname{Ad}(e^{itL})A=\operatorname{Ad} T(t)A,\qquad
       \operatorname{Ad}(e^{itL})D=D .
$$
只用 $L+R=b$ 及定义的两个强对易，故所有 $t$ 成立。于是
$$
     \langle\Omega,AD\Omega\rangle
        =\langle\Omega,A T(-t)D\Omega\rangle
        =\langle\Omega,A\Omega\rangle\langle\Omega,D\Omega\rangle .
$$
最后取 $t\to\infty$。因两代数对易，应用于 $A^*C,D^*F$ 给 (1) 的等距性。

若 $0\le H_P\le C L$，则 $Q\mathcal H$ 上 $H_P=0$。对 $D\in\mathcal D$，$\operatorname{Ad}(e^{-itH_P})D$ 在 $t\ge0$ 时属 $\mathcal N'$，且真空向量不变，故由分离性与 $D$ 相同。于是 $D$ 与整个群对易。对 $A\in\mathcal A$，$\operatorname{Ad}(e^{itH_P})A$ 在正时间留在 $\mathcal A$。代入 $AD\Omega$ 得 $H_P$ 的交织，负时间用 $P\mathcal H$ 上限制的酉性反演即可。$H_Q$ 从负时间和 $\mathcal D$ 开始。相乘得所需等式。

若推进、横向平移或其它酉族固定真空并同时保持 $\mathcal N,\mathcal A,\mathcal D$，则 (1) 的 $V$ 也交织这些酉的张量作用。对空间分割 $I$，推进保持两份代数，横向平移则把 $I$ 换为平移后的集合。对与位置平移协变的标签总量分割，横向平移保持两份代数。没有从 (1) 得到法向平移保持端点空间。

## 比例的连续谱

若 $L,R$ 有推进一次权，且 $P\mathcal H,Q\mathcal H$ 各自严格大于真空空间，则 $L/b$ 在正光向动量上有一份与 $(0,1)$ 中 Lebesgue 测度等价的谱。确实两个端点空间约化推进和 $b$。在各自非真空部分，$b$ 的谱型均为 $db/b$，由光向平移与推进的标准表示或对数平移不变谱型可见。取两份对该谱型具有严格正密度的二次向量，代入 (1)，在乘积上
$$
                          L/b=b_1/(b_1+b_2).
$$
直接换元给结论。结合[总量的序 (5)](order.md)，互斥标记若只有离散联合谱支撑已经不可能同时非零，而若两个端点都有非真空原子，则整个开区间还须有上述连续谱部分。端点标签本身可能只在谱闭包内，本页未排除这种情形。

## 位置分割时的几何限制

令 $P_I$ 表 $p(I^c)=0$ 的谱投影，同样补上真空。对 $A\in\mathcal N\cap\{b p(I^c)\}'$，有
$$
   A\in\bigcap_{\substack{g\ge0,\ g|_I=0\\g\text{ 有界光滑}}}
                       \operatorname{Ad}(e^{iH_g})\mathcal N .
$$
确实 $H_g$ 在 $P_I\mathcal H$ 上为零，用正向包含及分离性即可。对 $D$ 的相反楔同理。因此若 $I,J$ 不交，起于 $I$ 的这种 $A$ 与起于 $J$ 的相反楔 $D$ 在任意相对 $v$ 平移后仍对易，取 $e^{it b p(I)}$ 同时共轭两者即得。若二者在局域代数中还可对横向平移光滑化并保持集合间隔，则在所保留的代数上可对横移的张量公式微分。没有从上述交代数条件推断算子位于有界时空区域。
