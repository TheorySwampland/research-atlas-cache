# 两个轴距、同一个远根的四点比较

取[轴向单磁剪切](ray.md)、[真实斜率](strip.md)及其全部候选前提。这里不输入磁维数、格点剪切标尺或任何探针。记 $e=e_3$，
$$
 D(x)=\tfrac12\sigma_x(\sigma_{x+e}+\sigma_{x-e}
                           -\sigma_{x+e_1}-\sigma_{x-e_1}).
$$
在保第三轴的平均下，与[正切口](cut.md)中的 $D$ 有相同单磁荷。取 $z_n=n^2e$，$n\ge4$，对 $s=1,2$ 定义
$$
       U_{n,s}=(sn)^3 E[\sigma_0 D(sn e)\sigma_{z_n}] .
$$
每一数只用四个四点磁矩，且 $U_{n,s}>0$ 对充分大 $n$ 成立。两者带同一个远根，不必测远距二点。

## 二择

对自然对数和[不定层数乘积](logarithm.md)的 $W$，
$$
   \boxed{\displaystyle
         (\log n) W(\log n)
                    \left|\log\frac{U_{n,2}}{U_{n,1}}\right|
               \longrightarrow
             \begin{cases}
                0&\text{纯幂成立},\\
                +\infty&\text{纯幂失败}.
             \end{cases} }                                            \tag{1}
$$
失败时 $\log(U_{n,2}/U_{n,1})$ 最终严格同号。正号对应振幅趋于正无穷，负号对应趋零。若把远根换成 $n^2 e_1$，甚至在同一径向壳上任意变方向，两个 $U$ 仍共用该根，则同一结论成立。

## 与中心差和单层的系数

取 $t=\log n$。用[切口稿 (3)](cut.md)的两个壳投影和远根替换，$a$ 如[逐阶展开](ray.md)。由于 $B_{33}=-2(P_3-(P_1+P_2)/2)/(3l_D)$，
$$
    \frac{U_{n,s}}{G(z_n)}
           =\frac{3l_D}{8\pi}\,a(t+\log s)+O(n^{-c}) .             \tag{2}
$$
这给最终严格正号。以 $\lambda$ 表[单层稿](strip.md)的光滑斜率。慢支中 $a(t)-\Delta=O(t^{-\kappa})$。由[切口稿 (5)](cut.md)及逐阶差估计，同一档内 $a(t)-d(e^t)=O(t^{-1-\kappa})$。确实 $a(t+v)-a(t)=O((1+v)t^{-1-\kappa})$，先用 Newton 插值在每个固定宽段证明，再分段。又 $d(e^t)-\lambda(t)=O(t^{-1-\kappa})$，故[单层稿 (5)](strip.md)同样适用于 $a-\lambda$。得
$$
      a(t+\log2)-a(t)=(\log2)J_n+O(t^{-2-\kappa}).
$$
由 (2)，$U_{n,1}$ 的相对变化率为
$$
 \boxed{\quad
    \log\frac{U_{n,2}}{U_{n,1}}
        =\frac{\log2}{a(t)}
            \left[J_n+O(t^{-2-\kappa})\right]
        =-\frac{4\log2}{l_D a(t)}n L(n)+O(t^{-2-\kappa}).
       \quad}                                                         \tag{3}
$$
对数二阶余量 $O(t^{-2-2\kappa})$ 已并入。快支直接有负幂误差。由[三格判据](logarithm.md)即得 (1)。特别纯幂也等价于
$$
                   \sum_{j\ge2} j
                     \left|\log\frac{U_{2^j,2}}{U_{2^j,1}}\right|
                                                        <\infty .
$$
因为 $J_n$ 要么对 $t$ 是任意次幂小量，要么在有界对数位移内与本档值之比趋一，可按二幂半径逐档比较[三格稿 (1)](three.md)。本页只给判据，尚未证明该具体四点差满足小量一支。

## 再减到四个四点矩

取 $u_s=sn(e_1+e_2)$，$z_n=n^2 e_3$，读
$$
  V_{n,s}=E[\sigma_0\sigma_{z_n}
             (\sigma_{u_s}\sigma_{u_s+e_1+e_2}
                    -\sigma_{u_s+e_1}\sigma_{u_s+e_2})],
                          \quad s=1,2 .
$$
则最终两者严格正，且 **(1) 的商可换成 $8V_{n,2}/V_{n,1}$**，两侧符号和级数形式均不变。所需仅为四个裸四点矩。

证明。用[单方格 (3)][face]的 $r^{-3+o(1)}$ 外预测及[固定标尺 (1)][unit]。跨过一层缓冲可把前一上盖换成上确界。对单方格沿两轴平移一格，在与 $\sigma_0$ 的磁荷配对中可把位移挪到 $\sigma_0$ 上。由磁差分多付 $C/r$，故与四方格平均相差 $O(r^{-4+o(1)})$。远磁根代换仍由[切口稿 (3)](cut.md)的证明，$r^{o(1)}$ 可由严格余幂吸收。四方格平均是 $-l_F B_{12}$。在 $x=u_s$，$r=|u_s|$，由切口稿的单端旋转，
$$
       \frac{r^3 V_{n,s}}{G(z_n)}
                 =\frac{3l_F}{16\pi}a(\log r)+O(r^{-\eta}),
                        \qquad \eta>0 .
$$
确实 $-\widehat x^\top T(x)\widehat x=A(x)$，$T$ 的径向形式为 $-\tfrac32 A(x)(\widehat x\,\widehat x^\top-I/3)$ 至严格余幂，两非零坐标的乘积为 $1/2$。将 (3) 的 $t$ 移到 $t+\log\sqrt2$，固定平移只使 $J_n$ 主项改变 $O(t^{-2-\kappa})$，故结论保持。

[face]: ../../20261212-ising-trace-ward/face.md
[unit]: ../../20261212-ising-trace-ward/unit.md
