# 位置能量输出在另一光向的正幂小量

**第三批，候选条件证明。** 取[径向平方和 (1)–(5)](radial.md)与其列出的全部前提，包括 t16x [物理图上盖 (1)](../../20261211-ising-kac-fold/path/commute.md)、本端[双楔位置矩尾 (1)、(7)](../energy/tail.md)。固定一条实际切线。仍用 $n$ 表面内 $x$ 动量，$A$ 为物理正能量，$a,b$ 两光动量，$B_\epsilon$ 为同一纵向推进，
$$
     \tau=\sqrt2\epsilon,\qquad
     T_f=\tau B_\epsilon L_f B_\epsilon^*,\qquad
     H_f=bG_{f(0,\cdot)},\qquad
     M_0=A-n,\qquad B_\epsilon M_0 B_\epsilon^*=\tau a .
$$
这里 $H_f$ 的下标允许整个面权。$L_f=D^* fD$。取 $\phi,\psi$ 各为由紧局域光滑群卷积生成的高斯双楔态、具有左右楔两份 Schwartz 表示的单磁波或这些波的有限线性组合，按径向稿与[仿射消去 (1)](locality.md)指定。$1<p<\min(3/2,p_{\rm wall})$。

## 结论

对每枚实或复 Schwartz 位置权 $f$ 及常数，$0<\tau\le1$，有
$$
 \boxed{\quad
       \tau\,\|\sqrt a\, T_f\psi\|^2
          =\tau^2\|\sqrt{A-n}\,L_f\psi_\epsilon\|^2
           \le C_\psi\,\mathfrak s(f)^2\,\tau^{p-1}.
 \quad}                                                            \tag{1}
$$
$\psi_\epsilon=B_\epsilon^*\psi$，$\mathfrak s$ 为固定的有限阶 Schwartz 半范数，若另加常数则加其绝对值。特别由谱锥，
$$
       \|\mathbf1_{\{a\ge L/\tau\}} T_f\psi\|^2
                        \le C_{\psi,f}L^{-1}\tau^{p-1}
                                 \qquad (L>0).                     \tag{2}
$$
这一步读的是物理算子 $L_f$ 的输出。已知 $T_f\psi\to H_f\psi$ 强及 $(b+\epsilon^2a)T_f\psi\to b H_f\psi$ 强，单用后一结论只得 $\tau^2\|\sqrt a\,T_f\psi\|^2=o(1)$。

对 $g$ 也取上述位置权，另有
$$
 \boxed{\begin{aligned}
   \tau^2\langle L_g\phi_\epsilon,[A,L_f]\psi_\epsilon\rangle
       &=i\langle T_g\phi,T_{\partial_x f}\psi\rangle
                                       +O_{\phi,\psi,f,g}(\tau^{p-1})\\
       &\longrightarrow i\langle H_g\phi,H_{\partial_x f}\psi\rangle .
 \end{aligned}}                                                     \tag{3}
$$
允许位置窗彼此相交。这是[单磁推进 (2)–(4)](boost.md)的一枚测试也经过位置能量的版本。左边只有一枚纵向速度，右边读同一剖面的两个样本。这里的误差比较同一推进下的真实 $T$，未用它估计 $T$ 到 $H$ 的收敛率。

## 从一枚径向窗到全部位置权

设 $h$ 为径向平方和稿的非零积分窗。由该稿 (1)，
$$
       \|\sqrt{\tau a}\,T_{h_{s,o}}\psi\|
         \le C_\psi\tau^{(p-1)/2} s^{-m}(1+|o|)^m
                                \qquad (0<s\le1).
                                                                    \tag{4}
$$
可把 $m$ 换成更大的整数。取 $\widehat h$ 在半径 $4c>0$ 的球上无零点。令 $\varpi_j$ 为动量平面上的非负光滑二幂分割，首片含零，支在 $|k|\le 2c 2^j$，$j=0,1,\ldots$，除首片外 $|k|\asymp c 2^j$。以 Fourier 约定 $\widehat q(k)=\int e^{-ik\cdot Y}q(Y)d^2Y$，置
$$
       s_j=2^{-j},\qquad
       \widehat q_j(k)=
              \frac{\varpi_j(k)\widehat f(k)}{\widehat h(s_j k)} .
$$
商只在片内取，片外补零。于是
$$
          f(Y)=\sum_{j\ge0}s_j^{-2}\int q_j(o)h_{s_j,o}(Y)\,d^2o.
                                                                    \tag{5}
$$
每个固定 $m,N$ 下，$\int(1+|o|)^m |q_j(o)|d^2o\le C_{m,N}\,2^{-jN}\mathfrak s_{m,N}(f)$，以 Fourier 分部及支撑上的 Schwartz 导数上盖可得。故 (5) 在 Schwartz 空间收敛，且按 (4) 对 $\sqrt{\tau a}$ 的图绝对收敛。具体地，$T_f$ 的普通向量连续性用[能量图 (2)](../action/graph.md)，任一固定 $\tau$ 下 $a$ 的一次图连续性用[分离稿 (3)](defect.md)对平移单位片分解后相加，故各个位置积分可先对有限和作闭图极限。再令 $N>2+m$，用 (4) 给 (1)。常数权因 $T_1=b+\epsilon^2 a$ 和输入的光滑性有 $O_\psi(\tau)$ 的 (1) 左端。

## 两个位置和一次速度

按[共同图 (4)](lorentz.md)，
$$
     \tau B_\epsilon [A,L_f]B_\epsilon^*
                   =i T_{\partial_x f}+\tau [a,T_f].
$$
在 $\psi$ 的输入上是普通向量等式，因 $L_f$ 将 $\operatorname{Dom}A^2$ 送入 $\operatorname{Dom} A$，且平移协变给 $[n,L_f]=iL_{\partial_x f}$。对于复位置权用线性延拓。与 $T_g\phi$ 配对，右侧余项有
$$
 \begin{aligned}
   \tau|\langle T_g\phi,[a,T_f]\psi\rangle|
      &\le \|\sqrt{\tau a}\,T_g\phi\|
                   \|\sqrt{\tau a}\,T_f\psi\|
                    +\tau\|T_g\phi\|\ \|T_f a\psi\|\\
      &\le C_{\phi,\psi,f,g}\tau^{p-1}.
 \end{aligned}
$$
后项只用能量图上盖。再用同稿 (4) 的 $T\to H$ 强收敛即得 (3)。

**范围。** (1) 允许 $\|\sqrt a\,T_f\psi\|^2$ 按 $\tau^{p-2}$ 发散。没有证明完整的 $a$ 型图收敛，亦没有把 (3) 的两个样本分布改成同一个位置。目标 C 仍未解决。
