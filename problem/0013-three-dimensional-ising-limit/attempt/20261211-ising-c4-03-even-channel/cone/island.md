# 有角隙的状态与两片间缺失的子空间

ising-max-03，Lacia。采用[角区 (1)–(6)](sky.md)、07 [非真空零壳排除][shell]及所列候选输入。本页仍用原物理空间的代数与整锥标准部分。$\mathcal R(I)$ 是所有 $\ell_x>0$ 于 $I$ 的开区域上的代数之对易代数，$P_I$ 是天球能量测量仅支在 $I$ 的投影，含真空。下文给出的约束针对有真正空角段的配置。它们没有直接排除含连续底的单枚原子。

## 分角平移

取互有正距的有限闭弧 $I_1,\ldots,I_k$。$I=\bigcup I_j$。在 $P_I$ 上有共同谱的未来因果动量
$$
     p_j=\int_{I_j}(1,\omega)\,\mathcal E(d\omega),
             \qquad \sum_j p_j=\mathcal P .
$$
设 $\mathcal D=\bigvee_j\mathcal R(I_j)\subset\mathcal R(I)$。有等距
$$
  \boxed{\begin{split}
     W:\bigotimes_j P_{I_j}\mathcal H &\longrightarrow P_I\mathcal H,\qquad
     W(\bigotimes_j C_j\Omega)=\left(\prod_j C_j\right)\Omega ,\\
     e^{i\sum_j p_j\cdot x_j} W&=W\left(\bigotimes_j e^{i\mathcal P\cdot x_j}\right),
        \qquad WW^*=[\mathcal D\Omega].
  \end{split}}                                                      \tag{1}
$$
且 $W$ 交织角能量的全部连续读数与各腿之和。确实[角区稿 (3)、(6)](sky.md)给等距。取在 $I_j$ 上各等于 $\ell_{x_j}$ 的共同连续剖面。它的酉将每个 $C_j|_E$ 共轭为相应真实平移，固定真空。将每个 $x_j$ 都向过去加同一个充分大的时间平移，使各平移后的代数保持在各自 $\mathcal R(I_j)$ 内。这样读出的张量等式可由总平移交织移回，总平移交织本身对负时间方向严格内移先成立，再用内移后真空像稠密解除。为说明最后一点，$P_{I_j}$ 约化全部物理平移且 $\mathcal R(I_j)\Omega$ 在该空间稠密，故负时间平移后的真空像仍稠密。亦可直接用[角区稿 (6)](sky.md)中 $\mathcal L(I_j)$ 的真空乘积性。一般剖面先分成非正与非负两份，在非正时用 (1) 的固定点描述和半侧包含，各腿共轭后仍在各自对易代数。反向取伴随，利用酉和负向像在张量各腿上的稠密性。

因此
$$
   \boxed{\qquad
     WW^*\,\mathbf1_{\{p_j^0>0,\ p_j^2=0\}}P_I=0
                        \qquad(1\le j\le k) .\qquad}                \tag{2}
$$
这里 $p_j^2$ 是 Minkowski 平方。谱事件正是 $I_j$ 只载一枚非零原子，因为平方等于该弧上两份能量采样的 $1-\omega\cdot\omega'$ 积分。若天球有正概率出现任何孤立的非零原子，用可数闭弧夹出这样一个事件，故至少有一组弧使 $\mathcal D\Omega$ 在 $P_I\mathcal H$ 不稠密。两份弧够用，第二弧可取去掉第一弧两侧小间隙后的补弧。特别，排除这种不稠密性即足以排除随机二原子支撑。

## 一份实际有界算子的检验

$\mathcal D$ 在 $E$ 上有保持真空的正规条件期望。确实由角区 (1)，每一份 $\mathcal R(I_j)|_E$ 都被 $\mathcal N'$ 的模群保持，故可用模不变子代数的条件期望定理。其真空腿是 $WW^*$。限制的忠实性允许回到原对易代数。因此 (2) 中的事件若非零，可取一份有界 $C\in\mathcal R(I)$，期望到 $\mathcal D$ 为零，且 $C\Omega$ 在此事件上非零。对这份 $C$ 及其伴随有
$$
        \left\langle \prod_j C_j\Omega,C\Omega\right\rangle=0
              \quad(C_j\in\mathcal L(I_j)\ \text{任意}).             \tag{3}
$$
可先用 (1) 取有非零投影的有界元，再减去条件期望。这个论证不给恰好只含事件中那几枚原子的有界算子。

## 把角区移向两个相隔的锥尖

对两片取类空 $a$ 满足 $\ell_a|_{I_1}<0<\ell_a|_{I_2}$。在整圆周置 $f=(\ell_a)_+$。给定任意 $C\in\mathcal R(I)$，$t>0$，有原物理空间算子 $C_t$，满足
$$
  \boxed{\begin{aligned}
       C_t&\in\mathcal M(O_t)',\quad \|C_t\|=\|C\|,\qquad
       C_t\Omega=e^{-itp_2\cdot a}C\Omega,\\
       O_t&=\{x:\ \ell_x>0\text{ 在 }I_1,\quad
                       \ell_{x+ta}>0\text{ 在 }I_2\}.
  \end{aligned}}                                                    \tag{4}
$$
特别两份 $\mathcal M(V_+)$、$\mathcal M(V_+-ta)$ 和中间沿直段的所有平移都与它对易。若 $C$ 酉，则 $C_t$ 亦酉，故移动波的限制在**整个** $\mathcal M(O_t)$ 上是真空。

为证此式，取 $g$ 连续非负、零集为 $I$。由 $O_{-tf-rg}$ 随 $r\uparrow\infty$ 穷尽 $O_t$，同角区稿 (2) 得
$$
           \mathcal M(O_t)'|_E
             =U_{-tf}\,(\mathcal R(I)|_E)\,U_{tf}.
$$
$C_t$ 取右侧共轭的忠实提升。由于 $\Omega$ 不变且 $C\Omega$ 支在 $I$，有 (4) 的真空腿。还可在 $E$ 上写
$\tau_{ta}(C_t)|_E=U_{-t(-\ell_a)_+}(C|_E)U_{t(-\ell_a)_+}$。
这样移动一侧对端相对位置的构造不需要在原完整空间实现 $U_f$。

**界限。** (4) 是几何从属，未给出 $C_t$ 在两份分离菱形中的分解。仅有两片代数彼此对易和真空乘积，仍可能存在 (3) 的正交部分。

[shell]: ../../20261211-ising-c4-07-radial-comparison/massless/energy.md
