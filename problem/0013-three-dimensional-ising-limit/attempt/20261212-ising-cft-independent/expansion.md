# 从变温磁二点直接读取去掉真空响应后的能量

用[格上有限部 (1)](finitepart.md)和[齐次压 (1)–(3)](pressure.md)。固定方向 $n$，$|n|_2=1$，$x_\pm=\pm r n/2$。用 $\Sigma_{\kappa,s}(r,n)$ 表实际模型的**未截断**磁二点，$\Sigma_0$ 为临界值。临界热探针的系数与一次响应为
$$
 \begin{aligned}
    B_X(r,n)&=\lim_{|y|\to\infty}
           \frac{\langle\sigma(x_-)\sigma(x_+)\epsilon(y)\rangle_0}
                         {K_X(y)},\\
    D_{r,n}(z)&=
        \frac{\langle\sigma(x_-)\sigma(x_+)\epsilon(z)\rangle_0}
                  {B_X(r,n)},\qquad
    J_X(r,n)=\int_{|z|_\infty\le1} D_{r,n}(z)\,d^3z .
 \end{aligned}
 \tag{1}
$$
本页 $B_X(r,n)$ 含两个自变量，与[换尺](anomaly.md)的一元壳积分分开。点型为去心核。这些定义不要求磁切线有旋转对称。则存在 $\eta>0$ 使
$$
       \boxed{\quad
       \frac{\Sigma_{\kappa,s}(r,n)-\Sigma_0(r,n)}{B_X(r,n)}
                     -\kappa J_X(r,n)
              =\partial_\kappa\Pi_X(\kappa,s)+O(r^\eta) .
                  \quad}
 \tag{2}
$$
误差对实参数紧集及方向一致。一次项由**临界三点**计算。余下常数为同一热力学归一化的温度导数，含远区和磁场的全部影响。

## 传连续极限

令格点 $i,j$ 分别在 $R x_\pm$ 的最近格点，$\ell$ 如[宽标](wide.md)。在临界规格先在共同的 $O(rR)$ 壳上对 $F-T$ 作条件投影。该偶函数的上界 $C p_{rR}$，热荷零。向距中心 $L R$ 以外投影时，得 $C p_{L R}(r/L)^\gamma$。由[临界两端乘积](input.md)，和远处一枚热键先在其自身小盒投影后相配，误差至多 $C p_{L R}^2(r/L)^\gamma$。除以热热二点并用[分离点型 (2)](point.md)，即知
$$
                   u_R^2\ell/\lambda_R\longrightarrow B_X(r,n)>0 .
$$
具体地，格上此比值在固定 $r$ 有正上下界。任意聚点与远端比值之相对差至多 $C(r/L)^\gamma$，可送 $L\to\infty$。该证明沿用[短距系数 (5)](ope.md)的欧氏版本。

现在 $\mathcal B_R(F)\to J_X(r,n)$。在两磁点以外直接用分离插入。半径 $hR\ll rR$ 的磁点邻域按[宽标近端 (3)](wide.md)的首式求和，相对于固定 $r$ 的误差至多 $C_r h^{3-\beta-d}$，包括键与磁点重合。因此上述积分绝对收敛。$\lambda_R E_*F$ 趋于 (2) 的首项，$\lambda_R E_*T-\kappa c_R$ 由[压的热导数 (3)](pressure.md)传递，得 (2)。

当 $K_X$ 局部可积，$J_X(r,n)\to\int_{|z|_\infty\le1}K_X$。确实外部 $|z|\ge C r$ 用上文的远端误差，内区积分至多 $C r^3 K_X(r e_1)$，用近端估计。此上盖趋零由同壳比较和可积性。故
$$
         \frac{\Sigma_{\kappa,s}-\Sigma_0}{B_X(r,n)}
                   \longrightarrow\partial_\kappa\Pi_X^{\rm int} .
 \tag{3}
$$
该支的压见[有限比热 (4)](excess.md)。若不可积，$J_X(r,n)\to\infty$，由正性及远端比较。因此不只单个样本能在[有界表下辨别温度](singular.md)，齐次原单位下的近对期望还在给定 $X$ 后直接给出 $\kappa$。

## 同一列另有 E 时的积分

本节另加[热初级场 (1)–(3)](primary.md)的共形前提，令 $e=\Delta_\epsilon,\ \sigma_*=\Delta_\sigma$，$A=K_X(e_1)$，$p=3-2e$。有
$$
    B_X(r,n)=B r^{e-2\sigma_*},\qquad
                  D_{r,n}(z)=A|z-x_-|^{-e}|z-x_+|^{-e}.
$$
$B>0$ 与方向无关。定义 $b$ 为单位立方的临界热壳系数。$p\ne0$ 时
$$
 \begin{aligned}
 J_X(r,n)&=b/p+A I_e\,r^p+O(r^2),\\
 I_e&=\pi^{3/2}
      \frac{\Gamma((3-e)/2)^2\Gamma(e-3/2)}
           {\Gamma(e/2)^2\Gamma(3-e)} .
 \end{aligned}                                                     \tag{4}
$$
在 $e<3/2$ 时 $I_e<0$。这对应 [Caselle、Costagliola、Magnoli (6)–(7)](https://arxiv.org/pdf/1605.05133#page=2) 在两点单位一时的积分，文献的正温差对应这里的负 $\kappa$。本页不采用数值维数或实验标定。

证明令 $D(z)=|z-n/2|^{-e}|z+n/2|^{-e}$，$k(z)=|z|^{-2e}$。在 $|z|>2$ 有 $D-k=O(|z|^{-2e-2})$，由对称两点的一阶差消失得到。于是
$$
     \int_{|z|_\infty\le1}D+
       \int_{|z|_\infty>1}(D-k)-\frac b{A p}
$$
在 $1<\operatorname{Re}e<2$ 内亚纯，$b/A$ 按 $k$ 的壳积分延拓。实 $e>3/2$ 时恰是 $D$ 的全空间积分。将两枚幂用
$|x|^{-e}=\int_0^\infty a^{e/2-1} e^{-a|x|^2}da/\Gamma(e/2)$
表示，做 $z$ 的高斯积分，再取参数和与其比例，得到 $\Gamma(e-3/2)$ 与 $\mathrm B((3-e)/2,(3-e)/2)$，即 $I_e$。解析延拓后把积分截在半宽 $1/r$，乘回 $A r^p$，尾误差为 $O(r^2)$，证 (4)。$p=0$ 时相应为
$$
        J_X(r,n)=b\log(1/r)+J_*+O(r^2),
     \qquad
        J_* = A\left[\int_{|z|_\infty\le1} D
                       +\int_{|z|_\infty>1}(D-k)\right]_{e=3/2}.
 \tag{5}
$$
$J_*$ 不依赖 $n$，因用球形截断再换回立方只变一个热壳常数。

## 余项能分辨到的阶

$p\ne0$ 时 (2) 给
$$
  \frac{r^{2\sigma_*}}B(\Sigma_{\kappa,s}-\Sigma_0)
      =r^e\partial_\kappa\widehat\Pi
                  + A I_e\,\kappa r^{3-e}+O(r^{e+\eta})
 \tag{6}
$$
可缩小 $\eta$。$p<0$ 时两项都已分辨。$p=0$ 时 (5) 给对数项与同阶有限常数。$p>0$ 时，(6) 单独只保证能量均值项的精度，因为初始 $\eta$ 未证大于 $p$。此时临界三点积分 (4) 已定，若要在**整个变温二点**中分辨其贡献，还须控制其余偶态。没有把文献中给定的低能谱次序当成本模型的结论。
