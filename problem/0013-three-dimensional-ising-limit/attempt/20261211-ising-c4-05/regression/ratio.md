# 常数平均谱的物理时间分解

**第二批，候选条件定理。** 取[常数平均谱 (1)–(3)](white.md)的 C 失败分支和其中指定的强版不变测度 $\mu$，另用[单面谱锥 (1)](../../20261211-tangent-uniqueness/fk/single.md)、[接触系数 (1)–(6)](contact.md)及其输入。$\mu$ 可有无穷总质量。$\mathbf p$ 是水平动量，$A$ 是物理时间生成元，以下只在非零水平动量上取 $R=A/|\mathbf p|\ge1$。保持每条切线 $K_X(1)=1$。

## 同一个有限测度

存在 $[1,\infty)$ 上与水平动量无关的有限正测度 $\Lambda$，$\Lambda([1,\infty))=\lambda>0$。对 $\widehat f$ 紧支光滑避零的面窗，$W_X f=\mathcal F^{-1}(\widehat f/\sqrt{c_X})$，任意有界 Borel 函数 $\Phi$ 满足
$$
 \boxed{\quad
    \int\langle N_X(W_X f),\Phi(\mathbf p,R) N_X(W_X f)\rangle\,d\mu(X)
       =\int_{\mathbb R^2}\int_1^\infty
            |\widehat f(p)|^2\Phi(p,r)\,d\Lambda(r)\frac{d^2p}{(2\pi)^2}.
 \quad}\tag{1}
$$
$N_X=(1-\Pi_X)V_X$。公式也允许非负无界 $\Phi$，两边按谱积分取扩展值。下文仅在固定面窗上讨论普通物理时间，不对全体 $X$ 同时选取 $A^{-1}$。

证明时局部取一枚 $\widehat f_0$ 恒一的 Schwartz 窗，读 $N_X(f_0)$ 的水平与物理时间联合谱。由平移卷积在小频带内更换窗只给 $\widehat f$ 的乘子，见 t16x [非线性谱 (1)](../../20261211-ising-kac-fold/generator/spectrum.md)，且此乘子与 $A$ 强对易。按小频带拼出非负联合谱测度 $\nu_X(dp,dr)$，$r$ 为谱比。其水平边际为 $n_X(p)d^2p/(2\pi)^2$，没有原点原子。

说明可测性。各固定 $N_X(f_0)$ 可在二次空间由可数个磁多项式作 Borel 系数的逼近。具体地对可数光滑紧支磁窗的多项式用逐次正交化，范数为零的项赋零。每步系数来自有限磁矩及 $V_X$ 的逐槽配对，后者在[无迹权稿](shear.md#一致性与角向积分)中已说明可测性。正交化中的除数只在它为正时取倒数。$e^{-s A}$ 和水平平移在两枚多项式间的配对是两张真实磁面的混合矩，故也可测。对二次逼近取极限，所有 $e^{iz\cdot\mathbf p-s A}$ 配对可测，$s\ge0$。有界函数单调类遂给联合谱测度核，因为这些连续函数及共轭构成含常数、分点的乘法族，取可数稠密参数即可。此论证亦给 $h(X)$ 可测。事实上取固定非零实光滑紧支 $f$，$f_d(x)=d^{-2}f(x/d)$，由[接触系数 (1)](contact.md)在 $X_{[d]}$ 上用 $t=1/d$，
$$
          h(X)=\lim_{d\to\infty}
        \frac{\langle V_X(f_d),(I-P_1)\xi_X(f_d)\rangle}
             {a_X(1)\|f_d\|_2^2}.
 \tag{2}
$$
这里可取正整数 $d$，误差至多 $C_f d^{1/2-\alpha}$，由 $X_{[d]}$ 的统一界。

按[常数平均谱 (1)](white.md)，$\int c_X(p)^{-1}\nu_X(dp,dr)\,d\mu(X)$ 的水平边际为 $\lambda d^2p/(2\pi)^2$。对 $r$ 取任一 Borel 集，所余水平密度必径向，且对全部正倍率不变。确实 $X\mapsto X_{[d]}$ 使 $A$ 和水平动量都乘 $d$，$R$ 不变，其余尺度因子与 $n_X/c_X$ 相同，按 $\mu$ 不变性即得。故该密度为常数。取任一面积有限非零的紧环带，以上述联合平均测度在此环带的限制除以环带的 $d^2p/(2\pi)^2$ 质量，给出这些常数的可数可加版本 $\Lambda$。先对矩形再对有界 Borel 函数即得 (1)。

## 何时必有高能尾部

令 $\gamma=2-2\alpha\in(0,1)$。若下列两者中至少一者成立，
* $\mu$ 给二点函数不是纯幂的实际切线正质量，
* $\mu$ 给 $K_X(r)=r^{-2\Delta_2(X)}$ 但 $h(X)\ne\Delta_2(X)$ 的实际切线正质量，

则存在 $c,t_0>0$，使
$$
 \boxed{\qquad
     \int_1^\infty(1-e^{-t r})\,d\Lambda(r)\ge c t^\gamma
            \quad(0<t<t_0),\qquad
     \int_1^\infty r^\gamma\,d\Lambda(r)=\infty .
 \qquad}\tag{3}
$$
特别，若 (3) 首式在任意子列上为 $o(t^\gamma)$，则 $\mu$ 几乎处处同时有二点纯幂和 $h=\Delta_2$。

确实，固定一枚非零光滑紧支实窗 $f$，$D_t(X)=\langle N_X(f),(I-P_t)N_X(f)\rangle$。由于
$$
       c_X(p)\le C\big(
           |p|^{2\alpha-2}{\bf1}_{|p|\le1}
              +|p|^{2\beta-2}{\bf1}_{|p|>1}\big),\qquad
       1-e^{-t|p| r}\le \max(1,|p|)(1-e^{-tr}),
$$
由 (1) 证明中的联合平均测度及正项换序，
$$
                  \int D_t\,d\mu\le
                     C_f\int_1^\infty (1-e^{-t r})\,d\Lambda(r).
 \tag{4}
$$
这里 $f$ 本身固定，故重新乘回磁谱时仅用共同的确定性上盖，未在 (1) 中直接代入依赖 $X$ 的 $\Phi$。

第一种情形用[接触稿 (6)](contact.md)、$a_X(t)\ge c t^\gamma$ 及 Fatou 给 $\liminf_{t\downarrow0}t^{-\gamma}\int D_t\,d\mu>0$。第二种情形，取某个 $\epsilon>0$，使二点纯幂且 $|h(X)-\Delta_2(X)|>\epsilon$ 的集合 $U$ 有正测度。对 $X_{[t]}\in U$，$X$ 同样有二点纯幂且维数相同。由[接触稿 (1)](contact.md)和二次型 Cauchy，所有充分小 $t$ 同时有
$$
                D_t(X)\ge c_f\epsilon^2 a_X(t)
                                    \ge c'_f\epsilon^2 t^\gamma .
$$
由于 $\mu\{X:X_{[t]}\in U\}=\mu(U)$，积分给相同下盖。由 (4) 甚至可知此时 $\mu(U)<\infty$。这证明 (3) 首式。若 $\gamma$ 阶矩有限，则 $t^{-\gamma}(1-e^{-tr})\le r^\gamma$ 且逐点趋零，矛盾。

仍未排除 $\lambda>0$。本页将失败分成两类。一类需要 (3) 的物理高能尾部，另一类允许 $\Lambda$ 没有这样的尾部，却要求在 $\mu$ 几乎每一条非固定切线上，二点及短时间接触系数同时有尺度律所需的值。
