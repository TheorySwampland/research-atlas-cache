# 两枚磁窗的协方差、双条带和最优宽度

沿用[差窗模比较 (1)](difference.md)。与 [01 端的一变量条带](../../20261211-c4-01-dilation-order/gauge/strip.md) 相比，这里由两份复配分的**模比**得到两个实参数的联合正混合，并从混合存在性恢复正窗首根的二元截面。以下为候选推导。

## 记号与结论

任意有限零场铁磁图上取非负非零站窗 $x,y$，或在任一实际磁切线取非负非零光滑紧支窗。允许重叠。写 $X$ 为磁场、$h$ 为任意实背景，记
$$
 Z(z)=E e^{X(z)},\quad M(v)=Z(\mathrm i v),\quad
 \Gamma_h(s,t)=\operatorname{Cov}_{h+s x+t y}(X(x),X(y)).
$$
$F(u)$ 为 $M(ru)$ 第一正根的倒数。对 $a,b>0$，记
$$
        A=\frac{\pi}{2a},\quad B=\frac{\pi}{2b},\qquad
        k_a(s)=\frac A2\operatorname{sech}^2(As) .
$$
若 $F(ax+by)\le1$，有非负测度 $\mu_{h,a,b}$ 使
$$
   \boxed{\quad \Gamma_h(s,t)=\iint k_a(s-p)k_b(t-q)
                      \,d\mu_{h,a,b}(p,q).\quad}                    \tag{1}
$$
测度可取有界大小的单位方块质量，未必总质量有限。若 $F(ax+by)<1$，它有非负有界密度
$$
    \frac1{2ab}
        \log\frac{|Z(h+(p+\mathrm i a)x+(q-\mathrm i b)y)|}
                       {|Z(h+(p+\mathrm i a)x+(q+\mathrm i b)y)|}.   \tag{2}
$$
对 $h=0$，若有限图连通，或对具有[严格 Rayleigh 及首根单纯性][ray]的实际切线，反向亦成立。即 (1) 有非负测度表示的全部宽度对恰为 $F(ax+by)\le1$。该反向只须 (1) 在实原点附近成立并在原点积分有限。

## 两次 Poisson 积分

先设 $F(ax+by)<1$。写 $z=s+\mathrm i u, w=t+\mathrm i v$。定义
$$
 H(z,w)=\log\frac{|Z(h+zx+\bar w y)|}{|Z(h+zx+w y)|}
            \quad(0\le u\le a,\ 0\le v\le b).
$$
由 [差窗模比较](difference.md)，$H\ge0$。在闭条带矩形，分子分母都非零，两项均不超过 $Z(h+s x+t y)$，分母由[正虚窗稿](../tube.md)至少为该实配分乘 $M(ax+by)>0$。故 $H$ 一致有界，且对两个变量分别调和，尽管分子使用一个复共轭。两条下边 $u=0$ 或 $v=0$ 的边值均为零。对两个条带依次作 Poisson 积分，
$$
 H(s+\mathrm i u,t+\mathrm i v)=
   \iint P_a(u,s-p)P_b(v,t-q)H(p+\mathrm i a,q+\mathrm i b)\,dp\,dq,
$$
$$
         P_a(u,d)=\frac1{2a}
            \frac{\sin(\pi u/a)}{\cosh(\pi d/a)+\cos(\pi u/a)}.
$$
确实用 $z\mapsto\exp(\pi z/a)$ 转到上半平面，负实轴对应上边，代入半平面 Poisson 核即得。也可先映到圆盘，两个端点零调和测度，有界性保证无额外项。$P_a(u,d)/u\to k_a(d)/a$，$0<u\le a/2$ 时可用 $C_a e^{-\pi |d|/a}$ 支配。将上式除以 $uv$ 令两者趋零，左边由对数配分二阶展开得 $2\Gamma_h(s,t)$，遂证 (1)–(2)。

若 $F(ax+by)=1$，先以 $(1-\epsilon)(a,b)$ 使用结论。$\Gamma_h(s,t)$ 对所有实 $s,t$ 共同有上盖 $\Gamma_0(0,0)$，有限图用实场协方差比较，实际切线按固定实磁窗传递。该比较也由 [实场三阶稿](../third.md) 所用的 DSS 输入得到。因两核在单位方块有共同正下界，得到任一平移单位方块的测度质量一致有界。取模糊收敛子列，两个核有共同指数尾，可在每个实 $s,t$ 传到极限，得 (1)。若总积分有限，Tonelli 直接给 $\mu(\mathbb R^2)=\iint\Gamma_h$。

## 反向与概率参数

若 $c=\Gamma_h(0,0)>0$，按 $k_a(-p)k_b(-q)/c$ 加权后，将 $p,q$ 推到 $U=\tanh(Ap), V=\tanh(Bq)$。得到 $(-1,1)^2$ 的概率 $\nu$，使
$$
   \frac{\Gamma_h(s,t)}c=E_\nu
     \frac{1}{(\cosh(As)-U\sinh(As))^2
              (\cosh(Bt)-V\sinh(Bt))^2}.                           \tag{3}
$$
由加法公式等价。除去前面的两项 $\operatorname{sech}^2$，再以 $\tanh(As),\tanh(Bt)$ 为局部参数，级数系数是 $(j+1)(k+1)E_\nu U^jV^k$。紧集矩唯一性给 $\nu$ 与 (1) 中的测度都唯一。$c=0$ 时 (1) 迫使测度为零。

即使允许 $\nu$ 质量落在闭方块边缘，(3) 也给在 $|\Im s|<a, |\Im t|<b$ 上的全纯延拓，因分母在每个复紧集和 $|U|,|V|\le1$ 上一致离零。若 $h=0$ 且 $F(ax+by)>1$，则 $(s,t)=\mathrm i r(a,b)$ 在 $r=1/F(ax+by)<1$ 遇零点。它的对数配分混合导数分子在该点非零，因为 $DM(r(ax+by))[x]$ 和 $DM(r(ax+by))[y]$ 均非零。有限连通图用[正虚窗稿的单站条件配分](../tube.md)和第一根前虚磁化非负，实际切线用 [严格 Rayleigh][ray]。在实原点附近将 (3) 乘回配分平方继续解析至该点，矛盾。

## 计算推论

记 $\kappa_{ij}$ 为实背景 $h$ 下 $i$ 枚 $X(x)$ 和 $j$ 枚 $X(y)$ 的联合累积量，$i,j\ge1$。由 (3) 的前二阶导数及矩阵 $E_\nu[(1,U,V)^T(1,U,V)]$，
$$
 \begin{pmatrix}
 c&\kappa_{21}/(2A)&\kappa_{12}/(2B)\\
 \kappa_{21}/(2A)&(\kappa_{31}+2A^2c)/(6A^2)&\kappa_{22}/(4AB)\\
 \kappa_{12}/(2B)&\kappa_{22}/(4AB)&(\kappa_{13}+2B^2c)/(6B^2)
 \end{pmatrix}\succeq0 .
$$
所有 $F(ax+by)\le1$ 的宽度都可用。对 $h=0$ 及分离的两个区域，若内外读数的联合律对边际乘积有统一正上下密度界，则 $\iint\Gamma_0$ 有限。确实先在有限矩形积分，得到四角对数配分的交替和；各角减去单端对数后有一致上盖，且 $\Gamma_0\ge0$。因此可把 (1) 看作两端真实磁响应总质量在两个实参数上的平滑。这里仍在同一切线上，未得到对不同倍率的比较。

[ray]: ../../20261211-tangent-uniqueness/field/rayleigh.md
