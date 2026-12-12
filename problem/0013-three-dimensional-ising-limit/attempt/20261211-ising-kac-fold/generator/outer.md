# 负半面的有限次项可以逐次消去

**条件定理。** 取[单半面稿](side.md)的记号与输入，$H_-=\{x_1<0\}$。以下的有限次表示包括任意多个负半面磁窗和正半面任意随机系数，但要求表示本身收敛而且次数有共同上盖。令 $\|g\|_*=\|g\|_1+\|g\|_\infty$。考虑实表示
$$
 \boxed{\begin{aligned}
        Z&=C_0+\sum_{j=1}^{d} P_j,\\
        P_j&=\int_{\Omega_j} C_j(\omega)
                     \prod_{i=1}^j \xi(g_{ji,\omega})\,d\mu_j(\omega),
        \qquad g_{ji,\omega}=0\quad\text{在 } H\text{ 上},\\
        & C_0,\ C_j(\omega)\in\mathcal H(H),\qquad
         \int_{\Omega_j}\|C_j(\omega)\|_2
             \prod_i\|g_{ji,\omega}\|_*\,d\mu_j(\omega)<\infty .
 \end{aligned}}                                                     \tag{1}
$$
$\mu_j$ 是确定正测度，汇总时要求通常的强可测性。这里 $\omega$ 是积分标记，与场样本区分。可直接用有限和或可数和。由零场 Wick 和面二点的近区可积、远区有界，$\|\xi(g)\|_{L^p}\le C_p\|g\|_*$ 对每个有限 $p$ 成立，故 (1) 在一次空间有意义。

若 $Z=V({\bf1}_Q)$ 满足 (1)，则全部 $P_j$ 为零，因而 $X$ 有尺度律。这证明单半面稿的第四项与其余各项等价。也允许有限枚全局光滑磁窗的普通多项式加一个半面二次读数，因为把每枚窗拆到两半面即可，普通多项式的正半面系数有全部有限阶矩。不能由该结论直接排除次数无上盖的展开，亦未将 (1) 换成不限制系数范数的闭包。

## 在负半面内施强源

令 $h\ge0$ 光滑紧支在 $H_-$ 内。取[沿源稿 (3)](virial.md)前的固定一列 $t\to\infty$，记 $a=a_X(t)$，$b_t=a/t\asymp g(r_t)\to\infty$。对任意实 $g$ 的 $\|\cdot\|_*$ 有限，有
$$
 \begin{aligned}
   & b_t^{-1}\xi(g)\longrightarrow
           \ell_h(g):=\int \varphi'(h(x))g(x)\,d^2x
                    \qquad\text{在 }E_{th}\text{ 下的每个有限阶范数中},\\
   & \|b_t^{-1}\xi(g)\|_{L^p(E_{th})}\le C_{h,p}\|g\|_* .
 \end{aligned}                                                      \tag{2}
$$
先看均值。由[正源稿 (1)](profile.md)对缓变源的估计和强度归一极限，$m_{th}/b_t$ 一致有界且逐点趋于 $\varphi'(h)$。因此可用任何一次可积的 $g$。再看涨落。对 $g\ge0$，沿 $g$ 再施非负场，由 GHS 得
$$
        E_{th}\exp(s(\xi(g)-E_{th}\xi(g)))
                    \le \exp\big(s^2 E\xi(g)^2/2\big)
                       \qquad(s\ge0).
$$
这与 $E_{th}\xi(g)\le C_h b_t \|g\|_1$ 给出正部的每阶上盖。负部可由 FKG 比较到零场。带场方差至多零场方差，故归一涨落在二次空间趋零。插值给任意固定有限阶。对有号 $g$ 分正负两部分。可先在有界紧支窗上用原格比较，再按 $g$ 的一次和一致上确界包络作大圆盘截断，零场 Wick 和固定强度的指数矩给出传递。这样得到 (2)，未把有号窗的真实倾斜方差直接与有号零场方差比较。

给正半面再加任意固定的非负光滑紧支源 $k$。由相对混合，$E_{th}$ 限制在 $\xi_H$ 上相对于零场 $\xi_H$ 边际的密度有与 $t$ 无关的双向正常数界。因此
$$
                \sup_{t\ge0}|E_{th}[Z e^{\xi(k)}]|<\infty .         \tag{3}
$$
确实先用相对密度给 $E_{th}e^{\xi(k)}$ 上界，再估 $E_{th+k}V({\bf1}_Q)$。按[正源核 (2)–(4)](profile.md)将积分中的 $th$ 和 $k$ 拆开。第一部分离 $Q$ 有正距，逐圈用 $C g(D)$ 求和，第二部分用 $K_0$ 和固定 $k$。这里在同一张面上可同时使用任意大但固定的 $k$。

## 检出最高次系数

若 $d\ge1$，定义
$$
             L_h=\int_{\Omega_d} C_d(\omega)
                        \prod_{i=1}^d\ell_h(g_{di,\omega})
                                                  \,d\mu_d(\omega)
                            \ \in\mathcal H(H).
$$
用 (2) 将 (3) 除以 $b_t^d$，得到
$$
               E_{th}\big[L_h e^{\xi(k)}\big]\longrightarrow0
                      \qquad(\forall k\text{ 如上}).                \tag{4}
$$
逐项替换时，$C_j$ 在 $E_{th}$ 下有二次范数上盖 $C_h\|C_j\|_2$，$e^{\xi(k)}$ 有固定四次范数上盖，用 (2) 的 $4j$ 次估计处理其余因子。所需积分包络恰由 (1) 给出，低次项有 $b_t^{j-d}$ 额外衰减。这里无需假定 $C_j$ 有高矩。

正半面的非负源指数实线性张成在 $\mathcal H(H)$ 稠密，用有限组非负窗联合 Laplace 变换的全纯延拓即可。$E_{th}$ 在此半面上的密度一致有上盖，故在 (4) 中可把 $e^{\xi(k)}$ 的线性组合换为 $L_h$。一致下盖给 $E|L_h|^2=0$。对每个 $h$ 都得到这一结论，不要求在所有 $h$ 上选择共同的零测集。

## 从确定窗的积分回到随机项

记最高次对称化核为
$$
       U(x_1,\ldots,x_d)=
        \operatorname{Sym}\int_{\Omega_d} C_d(\omega)
                 \prod_{i=1}^d g_{di,\omega}(x_i)\,d\mu_d(\omega).
$$
它在 $(H_-)^d$ 上为 $\mathcal H(H)$ 值的一次可积函数。前段给
$$
             \int U(x_1,\ldots,x_d)\prod_i\varphi'(h(x_i))
                                  \,d^2x_1\cdots d^2x_d =0 .
$$
对任意有限个互不相交且紧含于负半面的矩形，在其上分别以非负独立常数取值、其余取零，用光滑逼近及支配收敛得到同一结论。$\varphi'(0)=0$，$\varphi'$ 连续且正轴严格正，故各矩形的权值可独立取遍某个非平凡区间。按有限元多项式的系数逐一消去，用对称性知 $U$ 在任意这些矩形的 $d$ 重直积上的积分为零。矩形可以重复。细分后即得 $U=0$ 几乎处处。

最后用同一偶光滑概率窗 $\rho_\epsilon$ 磨光 $P_d$ 的每一枚线性窗。所得量按 Fubini 正好是
$$
             \int U(x_1,\ldots,x_d)
                     \prod_i\xi(\rho_\epsilon(\cdot-x_i))
                                      \,d^2x_1\cdots d^2x_d=0.
$$
这里固定 $\epsilon$ 后，逐点各线性窗的 $2d$ 次范数统一有界，$U$ 的一次可积性足够。磨光前后的单窗在二次空间及每个有限阶范数收敛，用零场 Wick 与一次、上确界包络，亦可用[真实方差次高斯](../../20261211-tangent-uniqueness/rigidity/subgaussian.md)。因磨光不增 $\|\cdot\|_*$，由 (1) 和 Hölder 可送 $\epsilon$ 为零，得 $P_d=0$。逐次下降到 $j=1$，剩余项 $Z=C_0$，证毕。
