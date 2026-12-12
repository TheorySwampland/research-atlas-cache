# 正磁窗密度的鞍点公式

沿用[联合密度稿](density.md)的假设及记号。给定非负非零 Schwartz 窗 $f$，或一枚长方盒指示窗，取任意场切线上的 $Y=X(f)$，密度 $p$。写
$$
 K(t)=\log E e^{tY},\qquad m=K'(t),\qquad V=K''(t),\qquad
 L=t^2 V.
$$

**定理。** $t\to+\infty$ 时，以下界与渐近式在切线间一致，
$$
 \begin{gathered}
 t^{6/(3+s_+)}\lesssim L\lesssim t^{6/(3+s_-)},\qquad
             K(t)\asymp tm\asymp tm-K(t)\asymp L,\\
 p(m)=\frac{e^{K(t)-tm}}{\sqrt{2\pi V}}\,[1+O(L^{-1})],\qquad
       \Pr\{Y\ge m\}=\frac{p(m)}t[1+O(L^{-1})],                    \tag{1}\\
 (\log p)'(m)=-t[1+O(L^{-1})],\qquad
                   (\log p)''(m)=-V^{-1}[1+O(L^{-1})].
 \end{gathered}
$$
$K'$ 按 (1) 从零严格递增到无穷，故这些式子覆盖全部充分大的正实自变量。特别地，两侧尾部都严格对数凹。这不是全密度对数凹的断言。

## 倾斜后的方差与解析邻域

写 $K_R$ 为原格对应函数，$t$ 固定充分大，先令 $R$ 充分大。由[密度稿 (4)](density.md)，按 $e^{tX_R(f)}$ 倾斜时
$$
         |E_t e^{i\xi X_R(f)}|
          \le \exp\left[-c L_R(w)|\xi|^2/w^2\right],
       \qquad w=\max(t,|\xi|)\le c_3 A_R .                         \tag{2}
$$
这里 $L_R(w)=(R/r)^3$，$w A_r/A_R\asymp1$。令 $\xi\to0$ 得 $K_R''(t)\ge c L_R(t)/t^2$。同样的下界也可用条件方差的加性直接得到。由密度稿的齐次磁化比较有 $K_R(t)\le C L_R(t)$。对匹配强度 $u\in[t/2,2t]$ 有 $L_R(u)\asymp L_R(t)$。在这个区间从下积分 $K_R''$，再用凸性，得
$$
      K_R(t)\asymp t K_R'(t)\asymp t K_R'(t)-K_R(t)
                        \asymp L_R(t).
$$
其中第三个量的下界用 $\int_0^t u K_R''(u)\,du$。

由 [Lee–Yang 乘积](zero.md)，$K_R$ 在 $|z-t|<t/2$ 有一致选取的实轴对数分支。其模至多 $C K_R(t)$。确实，对单个零点 $y$，$1+z^2/y^2$ 的实部至少 $1+c t^2/y^2$，模至多 $1+C t^2/y^2$，辐角至多 $C\min(1,t^2/y^2)$。因此
$$
       |K_R^{(j)}(t)|\le j! C^{j+1}L_R(t)t^{-j}\quad(j\ge1).
$$
固定强度的导数及倾斜特征函数由 Wick 上界传到场切线。于是 $L$ 有 (1) 的比较，与 $K$ 的各阶导数上界，且
$$
 |E_t e^{i\xi Y}|\le
 \begin{cases}
   e^{-c V\xi^2},&|\xi|\le t,\\
   \exp[-c L(|\xi|/t)^{6/(3+s_+)}],&|\xi|\ge t .
 \end{cases}                                                       \tag{3}
$$
后式在每个固定 $t,\xi$ 先用 $L_R(|\xi|)/L_R(t)\gtrsim(|\xi|/t)^{6/(3+s_+)}$，再令 $R$ 足够大以满足 (2) 的频率上限。该比值来自 $\chi$ 的滑动上幂界。

## 局部展开

在倾斜律下写 $Z=(Y-m)/\sqrt V$，密度 $p_t^*$，标准正态密度 $\varphi$。对 $|\xi|\le L^{1/12}$，$K$ 的导数界给出
$$
 E_t e^{i\xi Z}
    = e^{-\xi^2/2}
        \left[1+\frac{K'''(t)(i\xi)^3}{6V^{3/2}}
                        + O\big((|\xi|^4+|\xi|^6)/L\big)\right].
$$
三次系数为 $O(L^{-1/2})$，在该区间三次项仍一致小，四次及以后对数余项按几何级数求和即可。外部用 (3)，把原频率换成 $\xi/\sqrt V$。从 $L^{1/12}$ 至 $\sqrt L$ 是高斯尾，再往外有 $\exp[-c L (|\xi|/\sqrt L)^{6/(3+s_+)}]$。因此 Fourier 反演给出对任意固定次数导数一致成立的
$$
         p_t^*(z)=\varphi(z)
            -\frac{K'''(t)}{6V^{3/2}}\varphi'''(z)+O(L^{-1}).
$$
在零点，三次导数为零，故 $p_t^*(0)=\varphi(0)+O(L^{-1})$，一阶导为 $O(L^{-1/2})$，二阶导为 $-\varphi(0)+O(L^{-1})$。

由 $p(m+\sqrt V z)=e^{K(t)-t(m+\sqrt V z)}p_t^*(z)/\sqrt V$，直接得到密度及两个对数导数式。尾概率乘 $e^{tm-K(t)}$ 后是
$$
              \int_0^\infty e^{-\sqrt L z} p_t^*(z)\,dz .
$$
在零点作一次展开，余项用全实轴上的一致二阶导数上界。所得为 $p_t^*(0)/\sqrt L+O(L^{-3/2})$，完成证明。
