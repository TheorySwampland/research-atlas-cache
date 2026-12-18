# 每一步的方向以及横面和的完整渐近

采用[扩充振幅极限](limit.md)的候选前件。以下另给[慢支分类](tangent.md)的一条证明，同时把[累计横面和](energy.md)中的二次平均升级为全序列逐点渐近。此证可不用 Choi 和 Hung 的梯度流定理，代价是用[固定精度非振荡](precision.md)。

## 径向方向

在非指数支取[扩充极限 (3)–(6)](limit.md)的 $s,r_j,w_j$。则
$$
                x_j/r_j\to u,\qquad f(x_j)/w_j\to -u,\qquad
                       \sum_{i\ge j}w_i\sim r_j .                  \tag{1}
$$
确实对任一有正幂下盖的可定义 Lipschitz 向量函数 $V$，若 $|V(x_j)|\ge c r_j^M$，则 $V(x_j)/|V(x_j)|$ 必收敛。若有两个不同聚点，取一个方向的开锥把二者严格分开，$V$ 在趋向第一个点的列上距锥外有 $c' r_j^M$ 下盖，故其逆像满足[过线条件 (6)](limit.md)，矛盾。此处只需 $V=f$，它是局部实解析的。由 $x_{j+1}-x_j=f(x_j)+o(w_j)$ 和 $\sum w_i<\infty$，从无穷远求和就得 (1)。

## 一份有限的有理阶表

令 $U$ 是[方向稿](tangent.md)的解析势。取足够高阶 Taylor 多项式 $P$，使
$$
           \nabla P(x_j)=-f(x_j)+o(w_j),\qquad
                  U(x_j)-P(x_j)=o(r_j w_j).
$$
例如次数大于 $s+1$ 即可。$P$ 的常、一次和二次项为零。以 $r=|x|>0,\ \omega=x/r$ 写
$$
          A=\omega\cdot\nabla P,\qquad B=\nabla P-A\omega .
$$
在半代数集 $\mathcal C=\{A>0,\ |B|\le A\}$ 的充分小部分，$P>0$，
$$
                   L=rA/P
$$
的全部聚值属于某个有限集合 $\mathcal E\subset\mathbb Q\cap[3,\infty)$，而且在 $L$ 贴近其中一枚 $\ell$ 的部分，$P\asymp r^\ell$。

给出这个初等几何步骤。采用 [Coste，解析曲线选择，定理 1.15][arc]和[可定义选择、胞腔分解][cell]。在 $\mathcal C$ 内任取向零的半代数弧，用 $r$ 重新参数化。球面坐标有收敛的 Puiseux 展开，$r\omega'(r)=o(1)$。于是沿弧
$$
                \frac{d}{dr}P(r\omega(r))
                      =A+rB\cdot\omega'=A(1+o(1))>0 .
$$
这既排除任意近原点的 $P\le0$，也使 $L$ 沿该弧的极限等于 $P$ 的正有理首项次数，且至少为三。对 $(x,L/(1+L))$ 的图作同样的曲线选择，排除正无穷聚值。实聚值集半代数，且全是有理数，故为有限集。用互不相交且闭包不碰其它聚值的小区间分开它们。在第 $\ell$ 区若 $P/r^\ell$ 趋向零或无穷的列存在，再对相应图像用曲线选择，所得弧的首项次数就不等于 $\ell$，矛盾。

按 (1) 有 $A(x_j)\sim w_j,\ |B(x_j)|=o(w_j)$。且 $P(x_j)\asymp r_jw_j\gtrsim r_j^{1+s}$。对 $(rA,P)$ 用 (1) 的向量论证得 $L(x_j)$ 收敛，设为 $\ell\in\mathcal E$。再对 $(P,r^\ell)$ 同用，得
$$
         U(x_j)\sim P(x_j)\sim a r_j^\ell,\qquad
                       w_j\sim \ell a r_j^{\ell-1},\qquad a>0 .    \tag{2}
$$

对每个 $\ell$，在 $|B|/A\to0$ 下的 $a$ 也只有有限个可能值。固定 $L$ 所在的第 $\ell$ 区，则在半径 $r$ 及 $|B|/A\le\delta$ 的纤维中，函数 $P/r^\ell$ 的值集可用至多 $C$ 个长度至多 $C\delta$ 的区间覆盖，$C$ 对小 $r,\delta$ 一致。事实上，按每个达到的值 $z$ 作半代数选择 $\omega(r,\delta,z)$，将 $z$ 轴分成一致有界段数，使各坐标都是 $C^1$ 单调函数，允许留下有界个单点。每段上 $\omega$ 总长度至多 $2\dim E$，而 $P/r^\ell$ 的球面梯度模为 $r^{1-\ell}|B|\le C\delta$，即得覆盖。若有超过这统一段数的不同极限值，选小 $\delta$ 和互离小邻域。每个邻域内有值的半径集是向零聚集的半代数集，因而各自包含整条充分小正区间。在同一充分小的半径就超过上述覆盖数。取 $\delta$ 小于各邻域间距除以 $2C$，即得矛盾。


## 回到格宽与应力

(1)–(2) 给 $r_j-r_{j+1}\sim \ell a r_j^{\ell-1}$。对 $r_j^{-(\ell-2)}$ 求差与求和，令
$$
        \kappa=1/(\ell-2),\qquad b=(\ell(\ell-2)a)^{-\kappa}.
$$
则
$$
       \boxed{\displaystyle
       x_j\sim b j^{-\kappa}u,\qquad
                   f(x_j)=-\kappa b j^{-1-\kappa}(u+o(1)).}        \tag{3}
$$
第一处向量渐近指两侧差为 $o(j^{-\kappa})$。首个非零齐次势 $U_p$ 满足 $\ell\ge p$，因 $U=O(r^p)$。若 $\ell=p$，则 $U_p(u)=a$ 且 $\nabla U_p(u)=pa u$，若 $\ell>p$，则 $U_p(u)=0$ 且 $\nabla U_p(u)=0$，直接由 (1)–(3) 比较 Taylor 首项。由此也得到[方向稿](tangent.md)中所用的全部慢支性质。

用[横面和 (2)](layer.md)及其额外前件，写 $d=b(\log B)^\kappa$，有
$$
 \boxed{\displaystyle
   S_D(n)\sim\frac{\pi l_D^2}{8}\,
            \frac{\kappa^2 d^2}{n^4(\log n)^{2+2\kappa}}.}          \tag{4}
$$
因此单点比值
$$
             \frac{n^8 S_D(n^2)}{n^4 S_D(n)}
                            \longrightarrow 2^{-2-2\kappa}
                      \ \in[1/16,1/4)
$$
在慢支有有限种可能，且
$\sum_{m\ge n}m^3 S_D(m)\sim n^4(\log n) S_D(n)/(1+2\kappa)$。
可直接由 (4) 积分得到[累计稿 (1)](energy.md)。

[一步响应 (2)](step.md)和[横面和 (5) 处的紧倍率识别](layer.md)另外给
$$
  \begin{aligned}
     F_{R_{j+1}}(\mathbf h)-F_{R_j}(\mathbf h)
                 &=-\kappa b j^{-1-\kappa}\mathcal L_u(\mathbf h)
                                           +o(j^{-1-\kappa}),\\
     \frac{d}{d\log R} F_R(\mathbf h)
                 &=-\kappa d(\log R)^{-1-\kappa}\mathcal L_u(\mathbf h)
                                           +o((\log R)^{-1-\kappa}).
 \end{aligned}
$$
第二行只对固定分离光滑窗使用。第一行在[连通矩稿 (2)](cumulant.md)的归一冻结导数解释下也允许重叠。对 $\mathcal L_u\ne0$ 的每一项，相应的一步差最终严格同号。

[arc]: https://perso.univ-rennes1.fr/michel.coste/polyens/RASroot.pdf#page=10
[cell]: https://arxiv.org/pdf/2612.21513v1#page=4
