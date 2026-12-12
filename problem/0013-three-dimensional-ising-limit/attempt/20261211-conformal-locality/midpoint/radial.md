# 近零列产生的径向试腿

Lacia。沿用[两个角算子 (1)–(2)](joint.md)的题定模型、磁权、符号及候选前提。保留无穷多个 $j$ 的 $c_j$ 在支撑上恒为一的假设，取该稿的 $\alpha,a_n$。以下在全内部空间 $\mathcal H$ 作图极限。$\lambda=\Lambda$，$x=\log M,\ y=\log\Lambda$，实轴 Fourier 用 $e^{-itx}$，$t$ 侧范数用 $dt/(2\pi)$。这里 $M,\Lambda$ 均不要求保持单磁子空间。

## 结论

给定 $f\in C_c^\infty([0,\infty))$，允许 $f(0)\ne0$，有 $v_n(f)\in\operatorname{Dom}M$ 满足
$$
  \boxed{\begin{aligned}
      \|(v_n(f))_\Lambda-\lambda^\alpha f(\lambda)a_n\|
                                                   &\longrightarrow0,\\
      \|M v_n(f)\|^2 &\longrightarrow
                      \int_0^\infty |f'(\lambda)|^2
                                                \lambda^{2\alpha-1}d\lambda .
       \end{aligned}}                                               \tag{1}
$$
修正关于 $f$ 线性，普通误差为 $|f(0)|\,o(1)$，在 $\log M>0$ 上只减去一份 $e^{-\alpha x}$ 的向量倍数。$v_n(f)$ 在质量图中弱趋零。等号也对 Gaussian $f=e^{-\lambda^2/2}$ 成立。因而有一列单位向量 $w_n\rightharpoonup0$，在两份图内，且
$$
       \boxed{\qquad
          \|\Lambda w_n\|^2\to\alpha,\qquad
          \limsup_n\|M w_n\|^2\le\alpha\le\delta .
              \qquad}                                                \tag{2}
$$
可要求 $w_n$ 与归一化的长度波 $\lambda^\alpha e^{-\lambda^2/2}a_n$ 在普通范数相差趋零。于是全空间振子 $(M^2+\Lambda^2)/2$ 的本质谱底不超过 $\alpha$，按二次型和读。这不直接控制[型商稿](../marginal/quotient.md)中只在 $V_0$ 取试腿的振子。

## 伴随的上边值

对实 $a\in\mathcal V$，令
$$
        F_a(z)=\mathsf S(-\bar z)^*a,\qquad 0<\Im z<1 .
$$
由[对照算子稿](column.md)可用 $u_\Lambda(y)=\chi(y)a$ 的质量变换作局部商，
$$
        F_a(z)=\widehat u_M(z)/\widehat\chi(-z).
$$
因 $M u\in\mathcal H$，这给两边的局部 $L^2$ 收敛，有
$$
       \|F_a(t)\|^2=\|a\|^2,\qquad
       \|F_a(t+i)\|^2=t^2\|a\|^2+\|\sqrt A\,a\|^2
                        \quad\text{几乎处处}.                         \tag{3}
$$
第二式用 08 [联络型 (1)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)，即把 $e^{-y}\chi(y)a$ 代入联络型。因 $a$ 实，$C[a]=0$。由 Plancherel 等式，乘 $|\widehat\chi(-t-i)|^2$ 积分时两式的第二条成立，对全部 $\chi$ 极化得逐点版本。具体可先取定 $\chi$ 非零，在一槽作任意平移，积分之差便有全部 Fourier 系数为零，$\widehat\chi$ 的零点离散。

另对整数 $k$，
$$
       \sup_{0\le s\le1}
       \int_{k-1}^{k+1}\|F_a(t+is)\|^2dt
                       \le C(1+k^2)\|a\|_{\mathcal V}^2 .
$$
在局部商中取 $\chi(y)=e^{-iky}\chi_0(y)$，$\chi_0$ 为零附近足够窄的光滑概率窗，则分母在所取小盒有共同正下界，分子由 $u$ 的质量图上盖控制。故以下各次快速衰减因子的移线不只在紧频段成立。

## 减一枚质量尾

令
$$
          p_f(z)=\int_{\mathbb R}e^{(\alpha+iz)y}f(e^y)\,dy,
                           \qquad \Im z<\alpha.
$$
一次分部给
$$
    (\alpha+iz)p_f(z)=-\int_{\mathbb R}
                            e^{(1+\alpha+iz)y} f'(e^y)\,dy .
$$
因此 $p_f$ 至 $\Im z\le1$ 只有 $z=i\alpha$ 一处可能的极点，主部为 $f(0)/(\alpha+iz)$。远端对任意固定阶数快降。设
$$
 \begin{aligned}
       (u_n)_\Lambda(y)&=e^{\alpha y} f(e^y)a_n,\qquad
                   d_n=F_{a_n}(i\alpha)=\mathsf S(i\alpha)^*a_n ,\\
       (v_n(f))_M(x)&=(u_n)_M(x)-
                     f(0)\mathbf1_{x>0}e^{-\alpha x}d_n .
 \end{aligned}
$$
由[共同近零列 (1)](joint.md)知 $\|d_n\|\to0$。则 $\widehat{(v_n(f))_M}$ 在实轴是下式的边值，
$$
          F_{a_n}(z)p_f(z)-\frac{f(0)d_n}{\alpha+iz}.
                                                                    \tag{4}
$$
右边极点消去。在 $0\le\Im z\le1$ 具有一致的横线 $L^2$ 上盖和两边 $L^2$ 收敛。实部在紧段且靠近可去点时用普通全纯性，其余用上述局部商与频段上盖，末项在远端平方可积。故上边值是 $M v_n(f)$ 在质量坐标的 Fourier 变换。也可先对 $x$ 的紧支光滑测试移线，再由上边 $L^2$ 界得图结论。

在上边，(4) 末项的 $L^2$ 范数趋零。由 (3) 和 $\|\sqrt A\,a_n\|\to1-\alpha$，
$$
 \begin{aligned}
       \lim_n\|M v_n(f)\|^2
        &=\int_{\mathbb R}\!
             \big(t^2+(1-\alpha)^2\big)|p_f(t+i)|^2\,\frac{dt}{2\pi}\\
        &=\int_{\mathbb R}|e^{\alpha y} f'(e^y)|^2dy .
 \end{aligned}
$$
末步再用分部式。普通弱收敛由 $a_n\rightharpoonup0$ 给出，质量图有界故在此图也弱收敛。这证明 (1)。

## 振子

取上述 Gaussian。$u_n$ 的范数平方为 $\Gamma(\alpha)/2$，$\Lambda u_n$ 的范数平方为 $\Gamma(\alpha+1)/2$，后一个值也是 (1) 的能量极限。为避免假定减去的高质量尾在长度图中，取光滑实 $\chi_R(\lambda)$ 介于零一，在 $[0,R]$ 为一，$[2R,\infty)$ 为零，可取为过渡角的余弦，使配对正弦 $\widetilde\chi_R$ 与其导数同时有界，两个导数均 $O(1/R)$。由[型商稿 (3)–(4)](../marginal/quotient.md#内部振子给出的衰减)，
$$
       \|M\chi_R v\|^2+\|M\widetilde\chi_R v\|^2
             \le\|Mv\|^2+C R^{-2}\|v\|^2 .
$$
对尾端为一的乘子可用常数减去紧支函数读。使 $R_n\to\infty$ 且 $R_n\|d_n\|\to0$，则 $\chi_{R_n}v_n(f)-u_n$ 在长度图趋零，质量能量上极限至多为原极限。归一后得 (2)。若某个 $\alpha'>\alpha$ 以下的振子谱投影为有限秩，弱零性将使此投影上的范数趋零，与 (2) 矛盾。
