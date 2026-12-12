# 移动自旋窗中的纵坐标与横向区间上盖

Lacia，t16x。采用[移动平方根窗 (2)–(5)](parabola.md)及其候选前提。只在该稿的 $\mathcal K_c$ 内讨论，$c\ne0$。$T$ 为 $(M_i S_i-p_i)/N_i$ 的谱紧极限，$p_i/N_i^2\to c$。令 $U_s=e^{isT}$，$\rho(d\zeta,dx)$ 是该稿的交换正算子值次概率，$\mu$ 是横坐标边际。没有先要求真长度紧。下面的区间估计也容许任意 Borel 集。

## 完整输运

对任意有界 Borel 函数 $F$，
$$
        \boxed{\quad
      U_s\rho(F)U_s^*
         =\rho\big(F(\zeta-cs,x-s\zeta+cs^2/2)\big).
        \quad}                                                      \tag{1}
$$
确实在 $F(\zeta,x)=f(x-t\zeta+ct^2/2)$ 时两边均为 $U_{s+t}\mu(f)U_{s+t}^*$，由移动窗 (5)。这些方向的特征函数确定整份有限测度，得 (1)。

总量 $q=\rho(1)$ 与 $U_s$ 对易。在 $q>0$ 上取 $\rho/q$ 的纵坐标下中位数 $Z$，可按有理切口上的分布函数定义实可测函数，故给出自伴算子。它满足
$$
                 U_s Z U_s^*=Z-cs .                                \tag{2}
$$
因此 $Z,T$ 的相位满足 Weyl 关系。无需假定纵坐标有矩或是单点。另有 $Z$ 与质量极限 $M_*$ 强对易。为证此点，在移动窗 (5) 取 $f_s(y)=g(cs/2-y/s)$，其中 $g$ 实光滑紧支。右边为 $\rho(g(\zeta-x/s))$，当 $s\to\infty$ 时弱趋 $\rho(g(\zeta))$。左边的 $U_s$ 与 $M_*$ 强对易。按 t16w [纵坐标与质量的交换][axis] 所用的质量型估计，两端夹在 $M_*\le D$ 的开内带上，$[M_*^2,\mu(f_s)]$ 的模至多 $C D\|g'\|_\infty/|s|$。这里只需在共同紧质量带传一次型，平移 $cs/2$ 不改变导数上盖。送 $s\to\infty$ 再穷尽质量带，得 $\rho(g(\zeta))$ 与 $M_*$ 强对易。纵向总量及中位数由单调类及谱演算得到。

再在 $q>0,\ \mu(|x|)<\infty$ 上取
$$
                      m=\mu(x)/q,\qquad z=\rho(\zeta)/q .
$$
此处 $z$ 也有定义。确实若 $\rho(|\zeta|)=\infty$ 而 $\mu(|x|)<\infty$，则对任意 $s\ne0$ 都有 $\rho(|x-s\zeta+cs^2/2|)=\infty$。这一事件投影与其任一非零时刻的像正交，强连续性迫使它为零。于是所用部分约化 $U_s$，且
$$
       U_s z U_s^*=z-cs,\qquad U_s m U_s^*=m-sz+cs^2/2,\qquad
             U_s(m-z^2/(2c))U_s^*=m-z^2/(2c) .
$$

## 两个频率上盖

用 $|A|$ 表 Borel 集 $A\subset\mathbb R$ 的 Lebesgue 测度。对 Borel 集 $A,B$ 皆有限测度，有
$$
 \boxed{\begin{aligned}
   \|\mu(A)^{1/2}\mathbf1_{T\in B}\|^2
         &\le\frac{|B|}{\pi}\sqrt{2|A|/|c|},\\
   \|\mathbf1_{m\in A}\mathbf1_{T\in B}\|^2
         &\le\frac{|B|}{\pi}\sqrt{2|A|/|c|},\\
   \|\mathbf1_{Z\in A}\mathbf1_{T\in B}\|^2
         &\le\frac{|A|\,|B|}{2\pi|c|}.
 \end{aligned}}                                                     \tag{3}
$$
第二行限在 $m$ 的定义部分，第三行限在 $q>0$。首行的 $\mu(A)$ 为位置概率的读数，一般不是投影。因而对每一枚固定 Lebesgue 零集 $A$ 有 $\mu(A)=0$、$\mathbf1_{m\in A}=0$。不将前者读成每个样本的横测度都绝对连续。

证明。固定实数 $x,\zeta$，抛物线 $x-s\zeta+cs^2/2$ 在 $A$ 内的参数集长度至多 $2\sqrt{2|A|/|c|}$。平移顶点并反向后，正半轴的推前密度为常数乘 $y^{-1/2}$，同长度取原点起的区间最大。于是由 (1) 和 Tonelli，
$$
        \int_\mathbb R\|\mu(A)^{1/2}U_s v\|^2ds
                                    \le 2\sqrt{2|A|/|c|}\|v\|^2 .
$$
对 $m$ 的投影用同一抛物线，对 $Z$ 的投影直接用 $|A|/|c|$。一般若 $\int\|F U_s v\|^2ds\le C\|v\|^2$，对任意单位向量 $w$，有限复测度 $\langle w,F E_T(d\tau)v\rangle$ 的 Fourier 变换在二次空间。因此该测度有二次可积密度，平方范数至多 $C\|v\|^2/(2\pi)$。在 $B$ 上积分用 Cauchy，即得 $\|F\mathbf1_{T\in B}\|^2\le C|B|/(2\pi)$，证完 (3)。

(3) 是固定移动尺度的极限估计。不能直接把 $|B|$ 取成随列趋大的宽度后仍指望得到 (1) 的移动窗消失。它也没有给每个中心的趋零速率。

[axis]: ../../20261211-conformal-locality/disk/radon.md#去掉外变量
