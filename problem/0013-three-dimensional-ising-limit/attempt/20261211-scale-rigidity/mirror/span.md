# 首根余弦在局部二次空间中稠密

将[首根分离](zero.md)的小窗中心平均，能够去掉外响应假设。只用[有号图样投影][signed]、[局部读数][local]、[远端磁泛函][charge]及[首根单纯][simple]与[远端 Rayleigh](../zero/remote.md)。本页为依赖这些输入的候选证明。

## 结论

$X$ 是任意实际切线，$D$ 是任意有界开集。记 $\mathcal H$ 为只读 $D$ 的中心化、磁翻号偶、实二次可积读数空间。$M(v)=E\cos X(v)$。只取 $v\in C_c^\infty(D;\mathbb R)$ 满足
$$
      M(v)=0,\qquad M(u v)>0\ \ (0\le u<1),\qquad
                 \left.\partial_u M(uv)\right|_{u=1}<0 .          \tag{1}
$$
相应 $\cos X(v)$ 均在 $\mathcal H$。

* 对满足 (1) 且非负的 $v$，这些余弦的实线性张成在 $\mathcal H$ 中稠密。
* 对满足 (1) 的有号 $v$，这些余弦的**非负线性组合**在 $\mathcal H$ 中稠密。

甚至只须将任意弱的非负或非正背景与一枚很小、支撑分离、形状预定的正窗合并。由第二条，任意非零 $U\in\mathcal H$ 与某两枚有号首根余弦的内积必严格异号。本页不要求 $U$ 由外部资料给出。

## 局部残差在中心变量上平均

取[首根分离稿](zero.md)的 $w,W_{\ell,z},m_\ell,a_\ell,t_*,Y_\ell$ 和收敛子列。取固定光滑非负 $g$ 紧支在 $D$，与弱非负 $f$ 的支撑有正距。写 $b_\ell=g_X(\ell)$。对 $z\in\operatorname{supp}g$，选择
$$
                 v_{\ell,z}=f+t_\ell(z)w_{\ell,z}/b_\ell
$$
满足 (1)。按[首根分离稿 (2)](zero.md)及其沿射线导数的证明，$t_\ell(z)\to t_*$ 在上述紧集一致，所取局部根唯一，且随 $z$ 连续。同样适用于将 $f$ 整体换为 $-f$。

取固定非负光滑概率窗 $\rho$ 支在单位球，记 $\rho_{\ell,z}(x)=\ell^{-3}\rho((x-z)/\ell)$。令
$$
 R_{\ell,z}=
 e^{i t_\ell(z)W_{\ell,z}}-m_\ell(t_\ell(z))
         -i a_\ell(t_\ell(z))X(\rho_{\ell,z})/b_\ell .
$$
各自中心化，二次范数一致有界，局部磁系数恰为零。由[局部读数 (2) 的双端证明][local]，$d=|z-z'|\ge C\ell$ 时
$$
   |E[R_{\ell,z}\overline{R_{\ell,z'}}]|
       \le C\left(\frac{\ell}{d}\right)^{2\eta}
                            \frac{g_X(d)^2}{b_\ell^2} .             \tag{2}
$$
具体在两端各取半宽 $c d$ 的不交缓冲。先在原格上用[有号投影][signed]消掉局部磁项，给定两个缓冲外记录，每一端的条件均值至多 $C(\ell/d)^\eta g_X(d)/b_\ell$ 所对应的原格量，两端条件独立。各自扣除的原格磁系数由[磁荷传递 (3)][charge]收敛，先固定 $\ell,z,z'$ 取极限得到 (2)。原格估计允许两端不同，二次范数及支撑规格一致即可。光滑概率窗代替方块平均不改变证明，其磁系数由质量一确定。

因此
$$
              b_\ell\int g(z)R_{\ell,z}\,dz\longrightarrow0
                                       \qquad\text{于 }L^2 .         \tag{3}
$$
近对角 $d<C\ell$ 的二次范数平方费用为 $O(b_\ell^2\ell^3)=o(1)$。远区用 (2)，由二点核局部可积和有界收敛。又 $a_\ell(t_\ell(z))\to a_*(t_*)=:a\ne0$ 一致，故
$$
     b_\ell\int g(z)\big[e^{i t_\ell(z)W_{\ell,z}}-
                              m_\ell(t_\ell(z))\big]\,dz
                                     \longrightarrow i a X(g)
                                      \qquad\text{于 }L^2 .         \tag{4}
$$
最后一步只需把卷积窗换回 $g$，系数误差可按二点正性用上确界控制。

## 有号与非负组合

将 (4) 乘 $e^{iX(f)}$，取实部。因为所有合并后的余弦均已中心化，缺少的确定系数乘 $\cos X(f)$ 一项由中心化唯一确定，$M(f)>0$。于是
$$
 \begin{aligned}
 b_\ell\int g(z)\cos X(v_{\ell,z})\,dz
   &\longrightarrow
      a\left[-X(g)\sin X(f)
               -\frac{DM(f)[g]}{M(f)}\cos X(f)\right]\\
   &=a M(f) D\left(\frac{\cos X(f)}{M(f)}\right)[g]
                         \qquad\text{于 }L^2 .                    \tag{5}
 \end{aligned}
$$
对固定 $\ell$，左边可按二次范数用非负有限和逼近，因中心平移及根参数在紧集连续。将 $f$ 换为 $-f$，所得右边恰反号。因此有号首根的闭非负锥包含 (5) 及其相反数，非负首根的闭线性空间也包含二者。

取两两分离的非负磁窗，指定一枚为 $g$，其余各乘弱正系数后相加作 $f$。由 (5) 和正系数方向的有限差分，两个闭集都包含 $\cos X(f)/M(f)$ 在零点的全部非零阶分离混合导数。差分允许负系数，因为 (5) 的两种符号均已取得。二次解析性来自指数矩。乘回确定函数 $M$ 得所有分离磁窗积的中心化偶部。由[首根分离稿的无碰撞逼近](zero.md)，这些在 $\mathcal H$ 中稠密。

这给出了首根测试的完整性。对[固定磁矩判据](signature.md)而言，可在各切线上先按 (1) 取得两端余弦，再检验其任意有限非负组合，最后作立方平均。仍需对这些组合证明该稿的二次不等式。仅测试单枚余弦不足以由本页推出此不等式。

[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[local]: ../../20261211-tangent-uniqueness/transport/local.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[simple]: ../../20261211-tangent-uniqueness/field/simple-zero.md

## 只取非负窗的闭锥

写 $\mathcal C$ 为非负窗满足 (1) 时各枚余弦所生成的闭非负锥，取二次闭包。定义
$$
 \mathcal P=\{ f\in C_c^\infty(D): f\ge0,\;
                       M(uf)>0\ (0\le u\le1)\},\qquad
                        A(f)=\frac{\cos X(f)}{M(f)}.
$$
则以下三份闭非负锥相同。

* $\mathcal C$。
* $DA(f)[g]$ 所生成的闭非负锥，$f\in\mathcal P$，$g$ 为任意非负紧支光滑窗。
* $A(f)-1$ 所生成的闭非负锥，$f\in\mathcal P$。

第二项还可以限制 $f,g$ 的支撑分离。第三项等价于用 $\cos X(f)-M(f)$。特别对 $U\in\mathcal H$，其在全部非负首根余弦上的配对非正，等价于 $E[U A(f)]$ 沿每条留在 $\mathcal P$ 内的正向线段非增，也等价于它在整个 $\mathcal P$ 上非正。

证明分三步。式 (5) 的证明对任意固定 $f\in\mathcal P$ 仍然有效，所需的就是 $M(uf)$ 在闭区间有正下界。$a>0$ 由[远端 Rayleigh](../zero/remote.md)和首根处负导数给出。故分离支撑的第二项落在第一项中。

去掉分离条件时，以边长 $b$ 的光滑分割写 $g=\sum_j g_j$，共 $O(b^{-3})$ 项且 $0\le g_j\le g$。取 $0\le f_j\le f$，在 $g_j$ 附近删去 $f$，只在边长 $C b$ 的盒内改变。写 $s(p)=\|X(p)\|_2$。由二点积分及严格滑动幂，某个 $\gamma<3/4$ 满足
$$
                   s(g_j)+s(f-f_j)\le C b^{3-\gamma}.
$$
故充分小时 $M(uf_j)$ 在 $[0,1]$ 上仍有一致正下界。由四阶 Wick 上盖及正弦余弦的 Lipschitz 界，
$$
       \|DA(f)[g_j]-DA(f_j)[g_j]\|_2
                            \le C_f s(f-f_j)s(g_j).
$$
这是将分母与导数逐项相减，乘积用两份四次范数。相加的误差 $O(b^{3-2\gamma})$ 趋零，得整个第二项包含在第一项中。

径向积分 $A(f)-1=\int_0^1 DA(t f)[f]dt$ 给第三项包含在第二项中。对 (1) 中的非负 $v$，$t\uparrow1$ 时 $M(tv)(A(tv)-1)\to\cos X(v)$，正因子故第一项包含在第三项中。这也给出上述极锥描述。最后令 $f=t p$、$t\downarrow0$，第二项还给
$$
                -X(p)X(g)+E[X(p)X(g)]\in\mathcal C
                                    \qquad(p,g\ge0).
$$
这几项均不声称锥内两向量的内积非负。
