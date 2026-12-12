# 两点管和自旋窗同步收缩

Lacia。用[两种任意宽度 (1)](width.md)、[有次序的双门 (3)–(5)](mask.md)、[高质量中点 (1)](focus.md)及所列候选输入。固定一条 $D_X$ 在开段不恒为零的实际切线。仍用内部的 $u,z,W,V$，左团为指定团。记
$$
  X_*=\frac{2S}{M},\quad T_R=\frac{M^2}{\sqrt{R^2+M^2}},\qquad
                    h_X(R)=\sqrt{K_X(1/R)/R}.
$$

## 一个波和两层窗

在给定的两点参数开片内取[宽度稿](width.md)的小盒 $K$ 和固定的零自旋迹波 $v\in\mathcal V_\ell$。按需缩小 $K$，另取稍大的盒 $K^+$ 仍在给定片内。固定 $0\le f\le1$ 光滑紧支于负半轴，在左质心 $u$ 的取值段附近恒一。
$$
                   C=\tfrac12\iint f(x)f(y)|x-y|\,dp(x)dp(y).
$$
有 $\kappa>0$ 使得对任意 $R^{-\kappa}\le \sigma\ll1$ 有
$$
 \boxed{
   \left(\sum_j
      \|G_{j,\sigma}(p)\,\chi_{j,\sigma}(X_*)\,
                       \mathbf1_{M\ge\sqrt R}\,T_R C v\|^2\right)^{1/2}
               \ \gtrsim\ \frac1{h_X(R)h_X(1/\sigma)} .
       }                                                           \tag{1}
$$
可取 $\chi_{j,\sigma}(x)=\chi((x-j\sigma)/\sigma)$，支在 $|x-j\sigma|\le5\sigma$，$G_{j,\sigma}$ 支在
$$
          p\in K^+,\qquad V\le C_1\sigma^2,\qquad
                             |u-j\sigma|\le 2\sigma.
$$
两类窗都取值在 $[0,1]$，各自平方和统一有界。右至左按式中次序使用。故 (1) 要求在同一枚固定波的高质量部分，首先在自旋读数 $2S/M$ 选一小段，继而在同一段附近读到一团的质心，位置概率又在两点管内。允许的开片任意小，$r,w$ 在其中可变。没有把不对易的算子同时对角化。

## 三点计数仍用同一个距离核

固定 $e$ 比如 $1/10$。取 $h=1/(4R)$，则[宽度稿 (1)](width.md)中 $|t-u|\le C(\sigma^2+h)<\sigma/4$，当 $\kappa<1$，且 $\sigma$ 充分小时成立。取平滑 $G_j=G_{j,\sigma}$ 在该稿 $K,\ V\le C\sigma^2,\ |u-j\sigma|\le\sigma$ 内为一，支撑如上。只用 $p(\theta),p(x\theta),Q$ 的光滑函数。取 $g_j$ 支在 $|x-j\sigma|<2\sigma$，内侧 $3\sigma/2$ 为一。令 $\chi_j$ 在内侧 $3\sigma$ 为一。所涉 $j$ 共 $O(1/\sigma)$ 个。所有固定阶半范数至多为 $\sigma^{-1}$ 的固定次幂。用[有序三点](triple.md)的 $A_{1/R}$ 和 $T_{1/R}$，其中近对窗为 $g_j$，记为 $A_j$ 和 $N_j$ 以避免同质量乘子混淆。写
$$
    C_j=\tfrac12\iint f(x)f(y)\chi_j((x+y)/2)|x-y|\,dp(x)dp(y).
$$
以下 $O(\sigma^{-B})$ 中的 $B$ 可随行增大，但与 $\kappa$ 无关。有
$$
 \begin{aligned}
      \Gamma(G_j A_j,G_j C_j)&=2G_j^2 N_j+O(R^{-1}\sigma^{-B}),\\
      \Gamma(G_j A_j)+R^2(G_j A_j)^2
            &\le C_2G_j^2 N_j+O(R^{-1}\sigma^{-B}) .
 \end{aligned}                                                     \tag{2}
$$
$C_2$ 与 $\sigma$ 无关。对第一式，$C_j-C$ 的核在 $x\in\operatorname{supp}g_j,\ |x-y|<\sigma$ 恒零，其余部分在这一 $x$ 段有两阶 $x$ 导数的多项式上盖。故其一阶变分的空间导数在 $g_j$ 支撑上是 Lipschitz，付 $O(\sigma^{-B})$。如双门稿，$A_j$ 梯度的反对称性留出 $R^{-1}$。$G_j$ 各导数的项相同，或直接用 $|A_j|\le1/(2R)$。第二式的首项常数只用 $0\le g_j,G_j\le1$ 和分格的有限重叠数，导数只进余项。

写 $P_j=\langle v,G_j^2 N_j v\rangle$。在 (2) 用[有序三点稿 (1)](triple.md)的质量型配方，
$$
      P_j\le C_3\|T_R G_j C_j v\|^2+C R^{-1}\sigma^{-B}.              \tag{3}
$$
在宽度稿的事件上取距 $u$ 最近的格心，整个 $(t-h,t+h)$ 都在 $g_j=1$ 内，且 $G_j=1$。按无原子排序，该格给 $N_j\ge ((1-e)(1-W))^3/6$。于是
$$
                 \sum_j P_j\gtrsim
                      \big[h_X(R)h_X(1/\sigma)\big]^{-2}.           \tag{4}
$$
此步没有对每一格单独寻找迹波，亦无需估计各格上的缺陷。

## 只在余项上支付小窗费用

对 $0<\epsilon<1/3-\delta_+$，有
$$
   \big\|T_R G_j C_j v
       -G_j\chi_j(X_*)\mathbf1_{M\ge\sqrt R}T_R C v\big\|
                 \le C_\epsilon\sigma^{-B} R^{-1/3+\epsilon}.       \tag{5}
$$
先用双门稿 (4) 移出 $G_j$。该处对 $C_j$ 只用一次图乘子和梯度上盖，因其核 Lipschitz，费用至多多项式。再用中点稿 (1) 以 $m=f\otimes f$ 把 $C_j$ 换成 $\chi_j(X_*)C$，按双门稿末段求和。其常数对 $\chi_j$ 只用有限阶 Fourier 矩。最后删去低质量，$T_R\le R^{-1/2}M$ 于该带。两稿中以算子截尾处理真实迹波时可保持原截断参数，最终乘子的上盖与图代价仍至多多项式。

在 (3)、(5) 求和，将格数并入 $\sigma^{-B}$，总平方误差至多 $C_\epsilon R^{-2/3+2\epsilon}\sigma^{-B}$。而 (4) 的下盖至少为 $c R^{-2\delta_+}\sigma^{2\delta_+}$。故取固定的充分小 $\kappa>0$ 即证 (1)。此处未把 $M\ge\sqrt R$ 的尾部强制在 $M\asymp R$，也没有消去 $h_X(1/\sigma)$ 的代价。
