# 首态远环的磁单位上盖与未平均点

Lacia，ising-07。续[扇区估计 (1)–(8)](sector.md)，另取[原熵估计 (2)–(7)](../ground/mass.md)、[任意阶矩 (1)](../ground/power.md)及[正高度点预测 (3)](power.md)的候选输入。$\beta<3/4$、$\alpha>1/2$ 为磁滑动幂上下端。下文只考虑同一原模型上的实际切线。

## 结论

在 $Y$ 上取中心零半径一的正向单位首态 $v$，$G=Dv$，$g(R)=g_Y(R)$。$J_R$ 是 $R\le 1+|y|<2R$ 的二幂环。对任意 $a<2/3$，
$$
 \boxed{\qquad
        R^2\int_{J_R}|G|^2d\mu
            +R^3\|\delta(\chi G)\|^2
                             \le C_a g(R)^a\qquad(R\ge1).
       \qquad}                                                       \tag{1}
$$
$\chi$ 为[扇区稿 (3)](sector.md)所列的光滑掩膜，常数可依赖固定支撑倍数及尺度斜率。这里第二项也可按固定倍加宽环使用。

因此在任一实际切线 $X$ 中，磁单位首态的一枚点
$$
            h_r^x=\frac{g_X(r)}{\ell(X_{[r]})}\, v_{X,r}^x
$$
对任意固定 $b>0$ 和支在 $|y-x|>b$ 的固定光滑紧支速度 $\chi$，满足
$$
 \boxed{\quad
    \int_{|y-x|>b}(1+|y-x|^2)|D_y h_r^x|^2d\mu_X
             +\|\delta(\chi D h_r^x)\|^2
        \le C_{b,\chi,\epsilon}\,r\, g_X(r)^{4/3+\epsilon}
        \le C'_{b,\chi,\epsilon}r^{1-\beta(4/3+\epsilon)} ,
                              \quad 0<r\le1 .                       \tag{2}
       \quad}
$$
对任意充分小 $\epsilon>0$，末幂严格为正。这里 $h_r^x$ 没有在水平位置上作平均，其全二次范数本身趋于无穷。式 (2) 只给外部趋零，不给除以半径后的极限。

## 保留已有的远环衰减

在[扇区稿 (1)](sector.md)的归纳假设下，记 $e_R=g(R)^a$，$0\le a<2/3$。$h_R$ 在以下递推中表示[原熵估计](../ground/mass.md)的尺度 $R$ 正磁参考窗预测，$b_R=D h_R$，带撇为改用该参考。令
$$
  m=R M'(J_R),\qquad
  W=\frac{R^{3/2}}{1+m}\int_{J_R}G'_y M'(dy),\qquad
  B_* = D^*\omega_R D ,
$$
$\omega_R$ 为[扇区稿 (1) 后](sector.md)的辅助速度。固定 $R$ 时 $\omega_R$ 与 $w=1+|y|^2$ 互相有界倍数可比，故 $B_*$ 取同一最大型域上的闭 Markov 型。又 $\omega_R(y)\le C R^2(1+|y/R|^2)$，常数与 $R$ 无关。

有对 $\epsilon>0$ 的估计
$$
 \boxed{\begin{aligned}
       E W^2&\lesssim e_R,\qquad E W\lesssim R^{-1/2} g(R),\\
       \|\sqrt{B_*} W\|^2
                     &\lesssim_\epsilon R^{1+\epsilon}e_R,\\
       \left\|\int \omega_R^{-1} b_R^2dM\right\|_{L^j}
                     &\lesssim_j R^{-3}e_R^{-1}\qquad(1\le j<\infty).
 \end{aligned}}                                                     \tag{3}
$$
首个平方由位置 Cauchy 及归纳假设。一次均值由 $G,b_R\ge0$，
$$
     E W\lesssim R^{-1/2}\int w G b_R\,d\mu
           = R^{-1/2}\lambda\langle v,h_R\rangle
                     \ \text{乘一个固定上盖常数}.
$$
$\langle v,h_R\rangle\lesssim g(R)$，因为 $h_R$ 有固定比例的正高度余量及一致二次上盖，对另一槽用[点预测 (3)](power.md)。有界半径段放宽常数。

记录梯度公式与[原熵估计 (3)](../ground/mass.md)相同，
$$
   D'_z W=\frac{R^{3/2}}{1+m}\int_{J_R}
               [D'_z G'_y+2(G'_y-W/\sqrt R) C_R(y,z)] M'(dy).
$$
第一项的带 $\omega_R$ 平方积分至多 $C R^2$ 乘[扇区稿 (2)](sector.md)次行。第二项的行和上盖只需 $\omega_R\lesssim R^2(1+|z/R|^2)$，故由[原熵估计 (3) 后](../ground/mass.md)至多
$$
    C R^3 E\!\left[T^2\int_{J_R}|G'_y|^2 M'(dy)\right]
                      \lesssim_\epsilon R^{1+\epsilon} e_R
$$
其中 $T$ 有各阶一致矩，使用[扇区稿 (4)](sector.md)。截断及传递亦同原稿。逆权在 $S\ge R$ 的部分由 $M'(P)$ 的各阶范数 $O_j(1/R)$ 支付，$P$ 为整张面。$S<R$ 时，由 $b_R\lesssim(S/R)^p b_S$ 及当地质量矩，
$$
 \begin{aligned}
  \sum_{S<R}\left\|\int_{J_S}\omega_R^{-1} b_R^2dM\right\|_{L^j}
      &\lesssim_j \sum_{S<R}
             \frac{e_S}{R S e_R}\left(\frac SR\right)^{2p} S^{-1}\\
      &\lesssim_j R^{-3}e_R^{-1}.
 \end{aligned}
$$
这里 $e_S\le C$，严格 $p>1$ 保证二幂可和。得 (3)。

## 熵平滑

令 $q=(1+\tau B_*)^{-1}W$，$\tau=R^{-1-\gamma}$，$\gamma>0$ 待选。谱估计和[原熵估计 (4)](../ground/mass.md)的对数测试给
$$
  \|W-q\|^2\lesssim_\epsilon R^{-\gamma+\epsilon}e_R,\qquad
  \int\omega_R |Dq|^2/q\,d\mu
                \lesssim_\epsilon \tau^{-1}R^{-1/2+\epsilon}g(R).
                                                                    \tag{4}
$$
因 $q\ge0$、$E q=E W$、$\|q\|_2\le\|W\|_2$，可以先用 $\log(q+b)$ 后送 $b\downarrow0$，$q=0$ 处取零。对熵上盖，用 $E W^{1+\eta}\le (E W)^{1-\eta}(E W^2)^\eta$ 及 $g(R)\gtrsim R^{-\beta}$，再取足够小的 $\eta$；$-E q\log q$ 由 Jensen 和相同均值上盖处理。特别对有各阶一致矩的非负 $Y_0$ 总有
$$
                       E[q Y_0]\lesssim_\epsilon
                                      R^{-1/2+\epsilon}g(R).
$$

利用 $q\ge0$ 以全磁窗分部，得到
$$
 \begin{aligned}
      E[W q]
       &\le R^{3/2}\int G b_R q\,d\mu\\
       &= R^{3/2}\left(E[vq A h_R]-\int v b_R D q\,d\mu\right)\\
       &\lesssim_\epsilon R^\epsilon g(R)
                 + R^{\gamma/2+\epsilon}g(R)e_R^{-1/2}.
 \end{aligned}                                                       \tag{5}
$$
第一项用 $v$ 的一致各阶矩和 $\|A h_R\|_\infty\lesssim R^{-1}$。第二项在括号内由 Cauchy 为
$$
   \left(\int\omega_R |D q|^2/q\,d\mu\right)^{1/2}
   \left(E\left[qv^2\int\omega_R^{-1} b_R^2dM\right]\right)^{1/2}.
$$
按 (3)–(4) 即得所述上盖。分部先截断 $v,q$，与[原熵估计 (6)](../ground/mass.md)同样撤截断。

记 $\Delta_a=\alpha(1-3a/2)>0$。以 $E W^2\le 2E[Wq]+\|W-q\|^2$ 合并两式，
$$
        E W^2\lesssim_\epsilon e_R
              \big(R^{-\gamma+\epsilon}
                         +R^{\gamma/2-\Delta_a+\epsilon}\big).
$$
可取 $\gamma=\Delta_a/2$ 和充分小 $\epsilon$，得 $E W^2\lesssim e_R R^{-\Delta_a/4}$。任意固定倍加宽的环亦成立，沿用相同的 $R$ 单位。

## 位置方差和递推

令 $\widetilde J_R$ 为加宽一倍的环。恢复 $1+m$ 时，$W^2\le R^2\int_{J_R}|G'|^2dM'$，故 (4) 的轻微重权版本，指[扇区稿 (4)](sector.md)，给 $E[W^2(1+m)^4]\lesssim_\epsilon e_R R^\epsilon$。与刚得的平方上盖作 Cauchy，得到
$$
       E\left[\left(\int_{\widetilde J_R}G'_y M'(dy)\right)^2\right]
                         \lesssim R^{-3-\Delta_a/10} e_R .
                                                                    \tag{6}
$$

在 $R$ 单位内以 $h=R^{-\rho}$ 为小网格边长。按[原熵稿的位置恢复](../ground/mass.md#恢复位置二次量)，除概率 $O_L(h^L)$ 外，每格质量在该单位至少为 $c h^{2D}$，跳率下盖乘格质量至少为 $c h^{-1/2}$，其中 $D$ 是[尺度密度 (1)](../../20261211-tangent-uniqueness/harnack/rotation/density.md)的固定有限幂。逐片分出均值和方差，非负性使均值项可由加宽环的整份一次积分的平方支付。于是
$$
 \begin{aligned}
  \int_{J_R} |G'|^2 d\mu'
    &\lesssim R h^{1/2}\int_{y,z\in\widetilde J_R}
                        k' |G'_y-G'_z|^2d\nu'
       +R h^{-2D} E\left[\left(\int_{\widetilde J_R} G'dM'\right)^2\right]
       +O(R^{-4})\\
    &\lesssim_\epsilon R^{-2}e_R
            \left(R^{-\rho/2+\epsilon}
                   +R^{2D\rho-\Delta_a/10}\right)+O(R^{-4}) .
 \end{aligned}
$$
坏记录费用取 $L$ 充分大，由[轻微加权的证明](../ground/frequency.md#逐面质量的轻微加权)的多项式 $2+\eta$ 次梯度界。选 $\rho=\Delta_a/(40(D+1))$，$\epsilon<\rho/4$。这将 (1) 的第一项从 $\mathcal I_R\lesssim e_R$ 改进成 $\mathcal I_R\lesssim e_R R^{-c\Delta_a}$，$c>0$ 与 $a$ 无关。由 $g(R)\gtrsim R^{-\beta}$，可将指数 $a$ 提高至 $a+c'\Delta_a$，其中 $c'>0$ 固定充分小。起点 $a=0$，有限次递推可达到任意指定的 $a<2/3$。第二项用[扇区稿 (3)](sector.md)先取稍大的 $a$ 再吸收小幂。式 (1) 得证。

## 换单位

以 $x$ 为中心，$Y=X_{[r]}$。原点的首态单位向量对应 $v$，倍率 $g_X(r)/\ell(Y)$ 在固定正常数倍内等于 $g_X(r)$。把 $b\le |y-x|\le 2b$ 的能量换回 $Y$，位置环在 $S\asymp b/r$，所以梯度平方至多
$$
     C g_X(r)^2 r^{-1} S^{-2}g_Y(S)^a
                \lesssim_b r\, g_X(r)^{2-a}.
$$
生成元像的平方同理，用 $C g_X(r)^2 r^{-2} S^{-3}g_Y(S)^a$。相应掩膜的尺度斜率按固定紧支分解满足要求。梯度带二次位置权的无穷远部分还有 $\sum_{S\ge b/r}g_Y(S)^a\lesssim_a g_Y(b/r)^a$，这里取 $a>0$。用 $a=2/3-\epsilon$ 即得 (2)。若 $b/r$ 有界，直接使用型及算子图上盖即可。
