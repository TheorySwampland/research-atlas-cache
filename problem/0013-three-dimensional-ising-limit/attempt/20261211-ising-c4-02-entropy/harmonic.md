# 受质量能量控制的调和波

ising-c4-02，Lacia。沿用 [接触项 (1)–(3)](contact.md) 及其伸缩不变概率和增广网。此页使用 [二重对易子 (1)–(3)](metric.md) 及 08 的 [有界剖面](../20261211-ising-c4-08-even-spectrum/ward/measure.md)。不要求两光线交换、$h=\kappa$ 或 $R_g=0$。

## 结论

在内部 Hilbert 空间中 $M\ge0$ 是质量，$\mu$ 为横向测度。记 $G(g)=\int g(x)\mu(dx)$。取 $r\in\mathbb R$，$Z_r$ 为接触稿 (1)，特别 $Z_0=Z=t1$ 在 $\Lambda=\sqrt\kappa$ 的正谱上解释。对每个实 $g\in C_b^\infty$，$g(0)=0$，有
$$
 \boxed{\quad
 \|(M^2+r^2)^{1/2}G(g)Z_r\|^2
  =\langle Z_r,\Gamma_g Z_r\rangle
  \le \langle Z_r,(G(g'^2)-G(g')^2)Z_r\rangle .\quad}                \tag{1}
$$
右边合并后是有限型。$\Gamma_g$ 是 $[G(g),[M^2,G(g)]]/2$ 的型实现。对每个 $r\ne0$ 及每个 $q\in\mathbb R$ 有
$$
 \boxed{\begin{aligned}
   \|(M^2+r^2)^{1/2}\kappa Z_r\|^2
                         &\le 4\|\Lambda Z_r\|^2,\\
   \|(M^2+q^2)^{1/2}\nu(q)Z\|^2
                         &\le 2q^2\Re\langle Z,\nu(q)Z\rangle .
 \end{aligned}}                                                     \tag{2}
$$
第二式的左端包括完整的内部质量权。下文记 $\Re\langle Z,\nu(q)Z\rangle=B|q|$，其中 $B\ge0$，$B=0$ 等价于 $q_\kappa=0$。这个一次式来自伸缩。因 $\mu(1-\cos qx)$ 非负，$B=0$ 即在每个正长度紧带都无非零横向支撑，二阶矩给该带上的 $Z$ 为零。反向由[尾系数](contact.md#零质量边界值)即得。

## 内部型

写 $\Gamma_g(v,v)=\|M G(g)v\|^2-\Re\langle Mv,M G(g)^2v\rangle$。对 $v\in\operatorname{Dom} M$，
$$
           0\le\Gamma_g\le G(g'^2)-G(g')^2\le
                              \min(\|g'\|_\infty^2,\|g''\|_\infty^2\kappa).
                                                                    \tag{3}
$$
且 $\Gamma_g$ 与 $\mu$ 各值对易。这是 [二重对易子](metric.md#横向质心的扣除) 在 $Y=0$ 的读数。为避免对零测集取值，先在 $\mathsf L=-\partial_Y^2+M^2$ 的图型上取 $e^{itG_g}$，其中 $G_g(Y)=G(g(Y+\cdot))$。扣去横向动能，所余是 $M^2$ 的逐点共轭。对于常内部向量乘任意紧支光滑横窗，施以 (1) 型的二次多项式等式及非负性。用横窗的模平方局部化，对几乎处处 $Y$、可数稠密图域向量与有理 $t$ 得
$$
   \|M e^{itG_g(Y)}v\|\le\|Mv\|+|t|\,\|g'\|_\infty\|v\| .
$$
对这样的一点由闭性扩展到全部 $v,t$，再由算子范数连续性与闭型下半连续延至每个 $Y$。对 $g(\cdot+Y)-g(\cdot+Y')$ 也有同样界，且两个乘子对易，故左右极限的质量范数之差至多 $|t|\,\|g'(\cdot+Y)-g'(\cdot+Y')\|_\infty\|v\|$。由弱收敛和范数收敛得图连续。光滑紧支频谱演算恢复 $G_g(Y)$ 及平方在图域的作用和连续性，如 [metric](metric.md) 中的 Fourier 论证。于是二次项不等式和交换性可取到 $Y=0$。最后用 $g'(0)$ 代替方差中最优常数即得 (3)。

## 调和近似

取 [接触稿](contact.md) 定义的 $H_0$，记 $h_\epsilon(M)=H_0(\epsilon M)$。用
$$
     Z_{r,\epsilon}=t\!\left(\frac{M^2}{M^2+r^2}h_\epsilon\right)
                     +w\!\left(\frac{Mr}{M^2+r^2}h_\epsilon\right).
$$
其范数为 $O(\epsilon^{-1/2})$。$(M^2+r^2)Z_{r,\epsilon}=t(M^2h_\epsilon)+w(rMh_\epsilon)$ 的范数为 $O_r(\epsilon^{-5/2})$，且支在 $\Lambda\le C\epsilon$。第一项的余弦逆变换是支在 $[0,C\epsilon]$、积分为零的二阶导数，故用三半阶比较，第二项正弦逆变换是一阶导数。$r=0$ 也适用。

在 $\Lambda$ 的正谱上，$Z_{r,\epsilon}$ 由稳定的 $Z$ 截断近似减去对 $v_r$ 的强近似组成。故对与 $\mu$ 对易、模不超过 $C\min(1,\Lambda)$ 的算子，两者之差在该算子作用后趋零。小长度上只需 $\|\mathbf1_{0<\Lambda\le C\epsilon}\Lambda Z\|=O(\sqrt\epsilon)$ 和原近似范数。由质心条件，$|G(g)|\le C\min(1,\kappa)$。对 $u=Z_{r,\epsilon}$ 或两个不同尺度近似之差，恒有
$$
 \|(M^2+r^2)^{1/2}G(g)u\|^2
   =\langle u,\Gamma_g u\rangle
      +\Re\langle (M^2+r^2)u,G(g)^2u\rangle .                       \tag{4}
$$
最后一项趋零。确实，对左测试的尺度 $\epsilon$，在 $\Lambda\le C\epsilon$ 上 $G(g)^2\le C'\epsilon^4$。另一侧同尺度给 $O(\epsilon)$，不同尺度 $\delta\ge\epsilon$ 只减少上盖。若 $\delta\ll\epsilon$，将另一侧限在 $\Lambda\le C\delta$ 的部分同法付 $O(\epsilon^{-5/2}\delta^{7/2})$。其外到 $C\epsilon$ 间的部分用 $Z$ 的精确尾和 $v_r h_\delta$ 的全局范数，得 $\|G(g)^2 Z_{r,\delta}\|_{\Lambda\le C\epsilon}\lesssim\epsilon^{7/2}$。于是 (3)–(4) 证明图域收敛和 (1) 的等式。

最后取 $g_R(x)=x^2/(1+x^2/R^2)$，$|g_R'|\le 2|x|$。由 (3) 和 (1) 右端上界 $4\|\Lambda Z_r\|^2$，经强收敛和闭型下半连续得 (2) 的首式。次式将 (1) 用于 $r=0$ 时的 $g=1-\cos(qx)$ 与 $g=\sin(qx)$，再相加。两部分分别作用在反射偶和奇空间，质量与反射对易，故左端给 $\|M\nu(q)Z\|^2$。右端是
$$
        q^2\langle Z,(I-(1-\nu(q))^*(1-\nu(q)))Z\rangle ,
$$
其中 $\nu(q)$ 为正规算子。整理即得 (2)。这里取两部分求和很重要。对于一般既有奇又有偶的 $Z_r$，没有直接将 (1) 换为一份复剖面。

**核验范围。** 条件推导，尚未从 (1)–(2) 迫使 $B=0$。
