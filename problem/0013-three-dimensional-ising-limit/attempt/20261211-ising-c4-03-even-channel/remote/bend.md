# 有界法向厚度的远横片可同时覆盖二次纵宽

ising-max-03，Lacia。用[单向远楔 (1)–(4)](half.md)的模型、条件和符号。另用 08 [有号剖面代数 (1)–(2)][profile]和[区域判据 (1)][geometry]、02 [逐切线真实剖面 (1)][orbit]和 t16w [远横余量][hidden]。均为候选。保留 $A=a-a_0,\ D=Q-Q_0$。设单位 $z=[z_i]$ 满足
$$
              z\in\mathcal E:=\mathcal T\cap\ker A\cap\ker D .
$$
因为 $A,D$ 从属 $\mathfrak B'$，$\mathcal E$ 约化 $\mathfrak B$。尤其 $\exp(ita)z=\exp(ita_0)z\in\mathcal E$。这里用的是 $D$ 与 $a_0$ 对易，不是假设 $D$ 与 $A$ 对易。

## 任意多横环

设 $d,C>0$ 满足 $2d C<1$，取固定实数 $c$。任意 $Y_i\to_\omega\infty$，考虑区域
$$
         O_i=\{c-d<u<c,\quad |y|>Y_i,\quad v>-C y^2\}.
$$
有
$$
       \boxed{\qquad
        \lim_\omega \|\omega_{z_i}-\omega_{\Omega_i}\|_{
                                            \mathcal M_i(O_i)_*}=0 .
           \qquad}                                                 \tag{1}
$$
可反射成 $c<u<c+d,\ v<Cy^2$，或把两侧的 $y$ 同时读入。尤其 $|v|<Cy^2$ 内两半空间的**联合**收缩可以同时使用，无须给横向半径上盖。这里付了两个余量为零的前提，相比 t16w [有限厚度 (2)][film]，从次二次宽度放到二次，且一次覆盖任意多环。本文不靠逐环误差求和。

## 弯曲远楔

取 $V_i\to_\omega\infty$，$V_i/Y_i^2\to_\omega0$。令 $g_i\ge0$ 为各项分别光滑有界的剖面，零于 $|y|\le R_i$，$R_i\to_\omega\infty$，$g_i(y)\le L y^2$，$L$ 共同有限。记
$$
       U_i=e^{ica_i} e^{-iH_{n,g_i}}e^{-ica_i}.
$$
在 $z$ 上有 $[U_i]z=z$。确实在 $e^{-ica_i}z_i$ 上对 $g_i$ 用上盖
$$
       H_{n,g_i}\le 4L H_{n,(|y|-R)_+^2}\qquad(R_i\ge 2R).
$$
各荷与 $Q_i$ 强对易。先按 $Q_i$ 截到固定带，用连续谱窗，右边传递后随 $R\to\infty$ 强降至 $4LD$，在 $e^{-ica}z$ 上为零。以 $|1-e^{-ix}|^2\le 2x$ 及谱紧性撤掉 $Q$ 截断，得所称等式。此论证不要求 $Q_i$ 的一阶矩一致可积。

由有号剖面共轭及单向远楔 (1)，
$$
   \lim_\omega\|\omega_{z_i}-\omega_{\Omega_i}\|_{
             \operatorname{Ad}(U_i)\mathcal M_i(\{u<c,\ v>V_i\})}=0 .
                                                                    \tag{2}
$$
左边为限制态的范数。这个代数包含如下开条件内的菱形代数，
$$
       u<c,\qquad v+\frac{(y-y')^2}{2(c-u)}
                                      >V_i-g_i(y')\quad(\forall y').
                                                                    \tag{3}
$$
对紧含菱形使用严格几何余量。对一般不有界的区域只需处理有限多枚紧含菱形生成的收缩，最后在同一张网以有界强闭包读出向量态。故在 (3) 中允许 $g_i$ 的有界截断半径依赖所取收缩，只要 $R_i,L$ 相同。也可先按 $i$ 取近极大收缩和有限菱形中的逼近再选截断半径。

## 包含关系

取 $0<\theta<1$ 足够小使 $(1-\theta)^2/(2d)>C$，取 $L$ 足够大使 $L\theta^2>C$，两式均留固定余量。令 $R_i=\theta Y_i/2$。给定有限个测试菱形，令 $g_i$ 在 $\theta Y_i\le|y'|\le B_i$ 为 $L y'^2$，外加光滑截平，保留前述上盖。$B_i$ 充分大，使 $|y'|>B_i$ 时对全部测试点均有 $|y-y'|\ge (1-\theta)|y|$。在 $|y'|<\theta |y|$ 或 $|y'|>B_i$ 时由几何项支付 $C y^2+V_i$，其余由 $g_i(y')$ 支付。这给出 (3)，于是 (2) 推出 (1)。反向使用左楔和正参数酉。

**局部版本。** 若另要求 $Y_i<|y|<K Y_i$，只需所用固定 $c$ 位置的所有环窗
$H_{n,Y_i^2 g(\cdot/Y_i)}$ 在 $e^{-ica}z$ 上为零，$g\ge0$ 光滑紧支离零，便可代替 $D=0$。确实 $B_i$ 可取为 $Y_i$ 的一个固定倍数。该结论仍要求 $A z=0$。未控制 $d$ 与 $C$ 的乘积大于等于 $1/2$ 时的整份无限区域。

[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/algebra.md
[geometry]: ../../20261211-ising-c4-08-even-spectrum/cut.md
[orbit]: ../../20261211-ising-c4-02-entropy/review/orbit.md
[hidden]: ../../20261211-conformal-locality/midpoint/hidden.md
[film]: ../../20261211-conformal-locality/marginal/film.md
