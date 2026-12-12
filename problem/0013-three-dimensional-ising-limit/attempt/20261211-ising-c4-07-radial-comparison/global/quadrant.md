# 单侧二次剖面的两侧谱尾

接 [静止自旋分布 (1)–(2)](sign.md)。本端 ising-c4-07，Lacia。引用 [wave/signed (1)–(9)](../wave/signed.md) 的双侧投影上盖、型插值和带符号矩。以下均为依赖上游的候选推导。

## 量和结果

令 $f_+(y)=y^2\mathbf1_{y>0}$，$f_-(y)=f_+(-y)$，$f=a f_++b f_-$，其中 $a,b$ 实。记
$$
       U_f=D_1G(f)Z_1,\qquad A_1=\frac{2MS}{1+M^2}.
$$
此处 $A_1$ 是 [wave/signed](../wave/signed.md) 的 $A$ 乘二。对任一支在 $\mathbb R^\times$ 的紧支连续 $F$，
$$
 \boxed{\quad
  \lim_{v\to\infty} v\langle U_f,F(A_1/v) U_f\rangle
             =\int F(-x)\langle B_f(x),\mu(dx)B_f(x)\rangle .\quad}    \tag{1}
$$
无质量能量权时同一公式用 $G(f)Z_1$ 和 [06 的对角测度](../../20261211-c4-06-exterior-response/light/diagonal.md)。这里 $B_f=a B_++b B_-$，在任意离零紧区间上有
$$
 \begin{split}
      L_+(x)&=(t-iw)e^{-Mx}\quad(x>0),\\
      L_-(x)&=(t+iw)e^{-M|x|}\quad(x<0),\\
 B_+(x)&=\begin{cases}
       L_+(x),&x>0,\\
       2Z-L_-(x),&x<0,
           \end{cases}
       \qquad B_-=2Z-B_+ .                                          \tag{2}
 \end{split}
$$
$t f=J_t f,\ w f=J_w f$。每处的 $Z$ 在对应测度下解读，其范数在离零紧区间有限。特别对 $f=y^2$，两侧均是 $2Z$，该项有非零谱尾当且仅当 [02 的 $B$](../../20261211-ising-c4-02-entropy/harmonic.md#结论) 为正。对 $f=f_+$，可能有两种符号的自旋，直接选单侧位置不能确保自旋同号。

## 去掉轮廓截断

先取 $\eta,T$ 满足 $0<2\eta<1<T$。用光滑偶截断 $\chi=1$ 于单位区间，支在 $[-2,2]$，记
$$
      g_{\eta,T}(y)= f(y)(\chi(y/T)-\chi(y/\eta)).
$$
[分布式 (1)](sign.md)与换元给出左端的 $U_f$ 换为
$U_{f(\cdot)(\chi(\cdot/(Tv))-\chi(\cdot/(\eta v)))}$ 时，右端相应取 $B_{g_{\eta,T}}$。若 $|A_1|\ge c v$，求上述两向量之差投到这段后的范数乘 $\sqrt v$。

* 在 $|y|\ge Tv$，按[带符号稿 (2)–(3)](../wave/signed.md#位置测度) 对各二幂环求和，得 $C/\sqrt T$ 上盖。
* 在 $|y|\le 2\eta v$，先舍弃半径不超过 $v^{-2}$ 的部分，仍由 (2)–(3) 得 $O(v^{-1/2})$。对剩下每个半径 $l$ 的二幂环，用[同稿 (5)–(8)](../wave/signed.md#二次剖面的平滑截断)，$A_1$ 作用后的范数在 $l\le1$ 时至多常数，$l>1$ 时至多 $C\sqrt l$。用指定谱段除以 $cv$，再乘 $\sqrt v$，总计至多 $C_c(\sqrt\eta+v^{-1/2}\log v)$。

无质量权的误差更小，因 $M$ 与 $A_1$ 强对易。由[带符号稿 (1)](../wave/signed.md#结论)截断前向量的同一投影范数乘 $\sqrt v$ 一致有界。因此可先取 $v$ 的极限，再取 $\eta\downarrow0$ 和 $T\to\infty$。

## 计算右端

取 $g=g_{\eta,T}$。按 [06 能量式](../../20261211-c4-06-exterior-response/light/energy.md) 或相同的质量截断，有
$$
 B_g(x)=\frac{M}2\int g''(y)e^{-M|y+x|}
                       (t-i\,\operatorname{sgn}(y+x)w)\,dy          \tag{3}
$$
作为内质量乘法的表达。这里的右侧包含 $t1$ 型项，不能先当作 $L^2(dM)$ 积分。确实，$g''(-x)Z$ 已在膨胀空间定义；减去此项后，(3) 可用 $M^2/(M^2+q^2)$ 和 $M q/(M^2+q^2)$ 的一维 Fourier 逆变换验证，得到[前页](sign.md)的 $v_q$ 项。对 $x$ 在离零紧环内，$g''(-x)$ 最终等于 $f''(-x)$。其余变化均可直接在质量二次范数中计算。

小端 $|y|\le2\eta$ 上，二阶导数差有界，(3) 的变化至多 $C\eta M e^{-cM}$，对 $x$ 的一阶导数多付 $M$。大端 $|y|\ge T$ 同样至多 $C e^{-TM/2}$，一阶导数多付 $M$。这些估计在 $L^2(dM)$ 都趋零。它们也给膨胀范数趋零，因在有限 $x$ 区间内可用一个端点处的向量加上其导数向量的积分，乘区间指示函数后用膨胀等距与三角不等式。这避免将逐点的 Hilbert 范数上盖直接误作算子值积分的上盖。于是右侧可按 $f''(y)=2a\mathbf1_{y>0}+2b\mathbf1_{y<0}$ 计算，直接得到 (2)。

## 带符号配平

设在正半轴上记
$$
 \langle Z,\mu(dx)Z\rangle=c_Z\frac{dx}{x^2},\qquad
 \Re\langle Z,\mu(dx)L_+(x)\rangle=c_{ZL}\frac{dx}{x^2},\qquad
 \langle L_+(x),\mu(dx)L_+(x)\rangle=c_L\frac{dx}{x^2}.
$$
这些齐次式由伸缩及有限区间上的构造给出。用 $\int_{\mathbb R}(1-\cos x)x^{-2}dx=\pi$ 得 $c_Z=B/\pi$。取 $f=f_+$，(1) 的正、负自旋半轴谱尾密度系数分别为
$$
                   4c_Z-4c_{ZL}+c_L,\qquad c_L .
$$
依据[带符号稿 (1)](../wave/signed.md#结论)它们必相等。确实 (1) 给在 $v<|A_1|<2v$ 上的带符号一次矩趋于两系数差乘 $\log 2$，端点无原子，用连续逼近即可。若不相等，连续二幂段累加将与一致上盖冲突。故
$$
                 c_Z=c_{ZL},\qquad c_L\ge c_Z .                    \tag{4}
$$
不等式用 Cauchy。式 (4) 本身没有消去 $B$。特别，单把 $x_+^2$ 的带符号一次矩控制住，仍允许相反自旋以同一强度发散。本页保留 [06 的对角测度](../../20261211-c4-06-exterior-response/light/diagonal.md) 版本的完整尾式 (1)，没有声称该版本也满足 (4)。
