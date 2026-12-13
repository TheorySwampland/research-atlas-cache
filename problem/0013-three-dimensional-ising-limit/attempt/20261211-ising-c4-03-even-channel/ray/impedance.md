# 零参数奇剪切波的变分式及单点等号

ising-max-03，Lacia。固定题定磁切线 $X$。用[短长度 (1)–(2)](moment.md)、06 [奇剪切能量 (3)–(6)][energy]（Git blob `cc8c6d376383`）、[局部源 (1)][source]（`b6e230c7e339`）、[单条正弦判据][single]（`0457b271ab85`）及各自候选上游。这里奇指横反射，物理翻号为偶。$M$ 是内部正质量，$H=M^2$，$\mathcal V=\operatorname{Dom}M$。

## 两份量的比较

设
$$
      W_p=J_w\frac{m}{m^2+p^2},\qquad
      A_p=\int\frac{d\rho_{2,X}(m)}{m^2+p^2},\qquad p>0.
$$
令 $W$ 为 $W_p$ 在 $p\downarrow0$ 的局部普通范数极限。这一步用到了全偶首项的严格余幂。取测度 $\alpha_X([0,l])=\|\mathbf1_{\Lambda\le l}W\|^2\le C l$，$l>0$。假设实光滑函数 $f$ 在闭半轴有紧支撑或连同导数指数衰减，$f(0)=1$。则 $f(\Lambda)W-W_p\in\mathcal V$，且
$$
 \boxed{\begin{aligned}
     &\|(H+p^2)^{1/2}(f(\Lambda)W-W_p)\|^2\\
     &\hspace{12mm}=\int_0^\infty (|f'|^2+p^2|f|^2)\,d\alpha_X
                               -p^2 A_p .
 \end{aligned}}                                                     \tag{1}
$$
两份波本身不要求在 $\mathcal V$。特别地
$$
  \boxed{\quad
   \Delta_X(p)=2p\int e^{-2p\lambda}d\alpha_X(\lambda)-p A_p\ge0 ,
     \qquad
     \Delta_X(p)=0\ \text{对某个 }p>0
          \quad\Longleftrightarrow\quad Z_X=0\quad(\Lambda>0).
     \quad}                                                         \tag{2}
$$
此处 $Z_X$ 为偶剪切常波。06 远端能量判据看固定正参数的无限长度尾，本式改用零参数波在所有长度上的一次 Laplace 变换。两份判据的非负量不相同。若每条实际切线都能选到一枚 $p$ 使左侧为零，则按 02 [截锥判据 (1)][cone] 及该稿衔接的原格选择可得完整 C。此处尚无所需反向比较。

## 差在一次图内

记 $L_l=\mathbf1_{\Lambda\le l}$。按[短长度 (2)](moment.md)及单位换算，
$$
       \|L_l(W_a-W)\|\le C\sqrt l(al)^\eta\quad(al\le1),
       \qquad
       \sup_{a>0}\|L_l W_a\|\le C\sqrt l .                          \tag{3}
$$
第二式在 $al>1$ 直接用全范数。故 $fW_a\to fW$，$f' W_a\to f'W$。置 $g=1-f$，则 $gW_a\in\mathcal V$。具体先在无穷处截，再用 06 能量 (5) 及 $W_a$ 的指数尾。对任意 $a,p>0$ 有
$$
 \begin{aligned}
   \|(H+p^2)^{1/2} gW_a\|^2
             &=\|g'W_a\|^2+(p^2-a^2)\|g W_a\|^2,\\
   (H+p^2)(W_a-W_p)&=(p^2-a^2) W_a .
 \end{aligned}
$$
第二式按两枚有理函数的差，在算子域成立。相减给
$$
 \begin{split}
     \|(H+p^2)^{1/2}(fW_a-W_p)\|^2
          =\|f'W_a\|^2+(p^2-a^2)\|fW_a\|^2
                       -(p^2-a^2)\langle W_p,W_a\rangle .          \tag{4}
 \end{split}
$$
这里 $\langle W_p,W_a\rangle\to A_p$ 由质量积分。

核验图极限。对 $u=W_a-W_b$，$a,b\downarrow0$，在 $\mathcal V$ 中有
$$
           \|M(f u)\|^2=\|f'u\|^2+
                     \Re\langle f^2 u,-a^2 W_a+b^2 W_b\rangle .
$$
这是长度型双交换子的局部化公式，$u$ 在算子域，可在零点取非零的 $f$。由 (3) 右边趋零；若保留长度零投影，导数项去掉该投影即可。故 (4) 左边按图收敛，得 (1)。同一证明允许 $f=e^{-(p-a)\lambda}$ 随 $a\to0$，因为对固定 $p$ 可取一致指数尾，且 $f-e^{-p\lambda}$ 在零点为零，可用 06 能量 (5) 估两窗之差。

## 取等传递

写 $E_p=W_p-e^{-p\Lambda}W$。对 $q>p>0$，
$$
 \boxed{\quad
  q^{-1}(H+q^2)E_q
            = e^{-(q-p)\Lambda}\,p^{-1}(H+p^2)E_p
                                           \quad\text{于 }\mathcal V^* .
 \quad}                                                              \tag{5}
$$
固定 $0<a<p$，在 06 局部源 (1) 的第一参数取 $a$，第二参数分别取 $p,q$。右侧分别为 $(p-a)e^{-p\Lambda} M B_a$、$(q-a)e^{-q\Lambda} M B_a$。除去这两个标量后，后一式正是前一式乘 $e^{-(q-p)\Lambda}$。由上节的图极限即可同时送 $a\downarrow0$，指数在 $\mathcal V$ 有界。这里没有独立取 $B_a$ 的极限，亦未从开半轴上的型等式推到零长度。

(1) 取 $f=e^{-p\lambda}$，有 $p\Delta_X(p)=\|(H+p^2)^{1/2}E_p\|^2$。若为零，(5) 给全部 $q>p$ 的 $E_q=0$。$W_q$ 及 $e^{-q\Lambda}W$ 在 $\Re q>0$ 都是普通向量值全纯函数，分别用有理式及 (3)。故对所有 $q>0$ 均相同。对 $q$ 两次求导得
$$
                 \Lambda^2 W_q=\partial_q^2 W_q
                    =-J_w \partial_m^2\frac m{m^2+q^2}.
$$
按 06 单条正弦判据中从全部有理窗到 Dirichlet 算子核的证明，得到 $Z_X=0$。反之，若 $Z_X=0$，该判据给正弦列的长度全谱交织。$W_q$ 是 $\sqrt{\pi/2} e^{-q\lambda}$ 在此交织下的像，故 $W_q=e^{-(q-a)\Lambda}W_a$ 对 $q>a>0$，令 $a\downarrow0$ 即得等号。

## 一个直接可测的充分条件

若在某条切线上，对 $p>0$ 有
$$
             \alpha_X([0,l])\le p A_p\, l\qquad(l>0),
$$
则 (2) 已取等，且由于 Laplace 权处处严格正，$\alpha_X([0,l])=pA_p l$ 对所有 $l$ 成立。更一般地只须 (2) 的反向积分式。这个条件涉及同一条切线上的剪切质量与真长度，不能分别在不同的极限上检查后合并。

[energy]: ../../20261211-c4-06-exterior-response/pencil/energy.md
[source]: ../../20261211-c4-06-exterior-response/incoming/source.md
[single]: ../../20261211-c4-06-exterior-response/pencil/single.md
[cone]: ../../20261211-ising-c4-02-entropy/balance/cone.md
