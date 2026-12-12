# 切楔与大盘的模差在稠密磁波域上的导数

本端 ising-03，Lacia。2026-12-12 UTC。沿用[盘缘稿 (1)–(8)](limb.md)及各自候选输入。固定一枚实际切线，在内菱形增广网上工作。$H_{\rm time}$ 是物理能量，$Q,\widetilde Q=\mathcal T Q\mathcal T$ 为两方向抛物线生成元，$\mathcal T$ 为时间反射。$W=\{u<0<v\}$，$u=t-x,v=t+x$。写 $\Psi(u,v,w)$ 为允许实横移 $w$ 的单磁点真空波。

## 结论

设 $\mathcal P$ 为下列向量的有限复线性张成，
$$
       \psi(r,y,w)=\frac{\Psi(i r e^{-y},i r e^y,w)}
                                      {\sqrt{K_X(2r)}} ,
          \qquad r>0,\quad y,w\in\mathbb R .
$$
$\mathcal P$ 在单磁闭空间中稠密。用 $0<a\le1$，$\alpha=\log(1/a)$，$W_a,D_a,B_a$ 如盘缘稿。则在 $\mathcal P$ 的任意两个向量之间有
$$
 \boxed{\quad
     \lim_{a\downarrow0}\frac{K(W_a)-K(D_a)}a=Q+\widetilde Q,\qquad
     \lim_{a\downarrow0}\frac{K(D_a)-K(W)}a
                                      =H_{\rm time}-Q-\widetilde Q .
       \quad}                                                       \tag{1}
$$
式子表示全部矩阵元收敛。对每个固定 $h\in\mathbb R$，在整个单磁闭空间输入上有强极限
$$
 \boxed{\qquad
   B_a(\alpha+h)\longrightarrow e^{-i e^h\widetilde Q},\qquad
   B_a(-\alpha-h)\longrightarrow e^{i e^h Q}.
       \qquad}                                                      \tag{2}
$$
在 $-\pi<\Im z<0$ 的紧子集上一致，仍按 $\mathcal P$ 上的矩阵元，
$$
 \boxed{\qquad
     \lim_{a\downarrow0}\frac{1-B_a(z)}a
          =i\big[(e^z-1)\widetilde Q+(1-e^{-z})Q\big] .
       \qquad}                                                      \tag{3}
$$
此处 $B_a(z)$ 表盘缘稿 (3) 后延拓的收缩。这些公式未将模差本身当作有界算子，也未断言 (3) 在实边上逐点成立。

稠密性可在单磁动量谱上看。两正参数 $r e^{-y},r e^y$ 独立，横移给全部 Fourier 相位。对正交补向量，先乘一份固定的正虚时阻尼得到有限复测度，再用任意两份附加正阻尼及横移。按两变量 Laplace 和单变量 Fourier 唯一性，此测度为零，故正交补为零。每枚所用波都在 $Q,\widetilde Q$ 域。零横移用推进、物理尺度换元及盘缘稿中的指数域，横移把 $Q=b(Y^2+\kappa)$ 换成 $b((Y+w)^2+\kappa)$，其中 $b=P_v$ 与 $Q$ 强对易，故交叉项在相同向量上存在，另一方向用时间反射。

## 两端质量的普遍下界

记 $C_a=K(W_a)-K(D_a)$，在共同域上是非负型。对任意固定的共同域向量 $\xi$，先假定 $\langle C_a\rangle_\xi=O(a)$，其中 $\langle A\rangle_\xi=\langle\xi,A\xi\rangle$。还假定 $\xi$ 在各自模生成元上有小的双侧指数矩。盘缘稿 (3) 首行中以 $\xi$ 换 $\phi$，积分中心也用 $\xi$，同样成立，因两条边值范数都是 $\|\xi\|$。重复盘缘稿 (4)–(5) 中的初值估计，在正端得到 (2) 第一式对 $\xi$ 成立，在负端对 $\mathcal T\xi$ 使用再反射得到第二式。$\mathcal T$ 保持盘和楔，故假设对它的像也成立。

在底边相应的算子是 $I_a B_a J_a$。为处理任意复输入，此处可先要求 $J_W\xi$ 同样满足两项假设。于是由 $I_a,J_a\to J_W$ 强及 $J_W QJ_W=Q,\ J_W\widetilde Q J_W=\widetilde Q$，底边在两个端点分别趋于 $e^{i e^h\widetilde Q}\xi$ 与 $e^{-i e^h Q}\xi$。盘缘稿 (8) 分左右两端取 Fatou 得
$$
      \liminf_{a\downarrow0}\frac{\langle C_a\rangle_\xi}{a}
                             \ \ge\ \langle Q+\widetilde Q\rangle_\xi .
                                                                    \tag{4}
$$
其中正端单独给 $\langle\widetilde Q\rangle_\xi$，负端单独给 $\langle Q\rangle_\xi$。在下文 $\mathcal P$ 上，$J_W$ 按所列点波逐枚固定，复系数取共轭。若输入为 $\xi_a\to\xi$ 且 $\|\xi_a-\xi\|=O(a)$，两者族在两个模生成元上的指数尾共同受控，则
$$
        \langle C_a\rangle_{\xi_a-\xi}=O(a^2\log(2/a)).
                                                                    \tag{5}
$$
确实对两个模生成元都在 $C\log(2/a)$ 处截开，尾部用充分大的 $C$。因此 $\xi_a,\xi$ 任一份读数是 $O(a)$ 时，可用非负型的 Cauchy 交换两者而不改一阶系数。

统一模尾在这里对局部紧参数的磁点成立，包括实部固定紧段、虚部在开未来锥紧集的族。把虚部按有界推进转成纯时间，再用盘缘稿的两枚共同小菱形，经推进后均可含一枚统一半径、中心有界的小菱形。故仍可用 02 共同域的点逼近。点波在上述开管中也局部强 Lipschitz。

## 考察轨道上任意固定时刻

取 $r=1,w=0$，固定 $y_0\in\mathbb R$。沿用盘缘稿的 $Z_a,T_a,V_a,U_a$。令
$$
     \xi_a=Z_a(y_0),\qquad \xi=U_W(y_0)\phi=\psi(1,y_0,0),
            \qquad \widehat Z_a(y)=V_a(-y)Z_a(y).
$$
由盘缘稿 (6) 前的光向坐标，$\|\xi_a-\xi\|=O(a)$。取
$$
          g_a=-i\langle\xi_a,Z_a'(y_0)\rangle .
$$
盘缘稿 (3) 第二式对条带函数 $T_a$ 以 $y_0$ 为新原点，包括积分中心用 $T_a(y_0)$，即给非负式
$$
 \begin{aligned}
    \langle K(D_a)\rangle_{\xi_a}-g_a
       =\frac1{8\pi}\int_{\mathbb R}\left(
          \frac{\|T_a(y)-T_a(y_0)\|^2}{\sinh^2((y-y_0)/2)}
        + \frac{\|J_a T_a(y)-T_a(y_0)\|^2}{\cosh^2((y-y_0)/2)}
                                               \right)dy .
 \end{aligned}                                                       \tag{6}
$$
沿内法向求导时配对 $T_a(y_0)=U_a(-y_0)\xi_a$，实模酉可先相消，因而只需 $\xi_a$ 的小指数域。

把 (6) 左侧和 $\langle C_a\rangle_{\xi_a}$ 相加，恰为 $i\langle\widehat Z_a(y_0),\widehat Z_a'(y_0)\rangle$。固定实紧段上，搬回的两个坐标和归一因子为
$$
 \begin{aligned}
  \widehat u &=i+a(1-e^{-y})+O(a^2),&
  \widehat v &=i+a(e^y-1)+O(a^2),\\
  \sqrt{A(y)}/O(\varepsilon_a\sinh y)
                  &=1-i a(1+2c)\sinh y+O(a^2).
 \end{aligned}
$$
余项一阶导数也有相同上盖，由局部全纯性。用盘缘稿 (2) 的 $c,D_*$ 得
$$
       \langle K(W_a)\rangle_{\xi_a}-g_a
                    =a(p-2D_*)\cosh y_0+O(a^2).
                                                                    \tag{7}
$$
所以 $\langle C_a\rangle_{\xi_a}=O(a)$，按 (5) $\xi$ 也满足。由 (4) 和楔的推进律，
$$
             \liminf_{a\downarrow0}
                    \frac{\langle C_a\rangle_{\xi_a}}a
                            \ge 2q\cosh y_0 .
$$
另一方面 $T_a(y_0)\to\phi$，因为 $D_a$ 的模酉对固定参数强趋于楔模酉。故 (6) 中平方差在 $y=\pm(\alpha+h)$ 的极限与盘缘稿 (8) 中完全相同。两个核各多出 $e^{y_0}$ 和 $e^{-y_0}$，由 Fatou
$$
   \liminf_{a\downarrow0}
             \frac{\langle K(D_a)\rangle_{\xi_a}-g_a}a
                                  \ge (p-2q-2D_*)\cosh y_0 .
$$
两份下界恰合 (7)，所以 $\langle C_a\rangle_{\xi}/a\to 2q\cosh y_0$。证明未要求交换 $a$ 和实时间导数的极限。

## 任意高度与横移

写 $R=(a^{-1}+a)/2$、$d=\sqrt{R^2-1}$。固定任意 $r>0,w\in\mathbb R$，只用充分大的 $R$。在同一圆盘上选择另一切向。记
$$
    d_r=\sqrt{R^2-r^2},\qquad
    a_r=\frac{r}{R+d_r},\qquad
    n=(\cos\gamma,-\sin\gamma),\quad
    \sin\gamma=w/d_r,\quad \cos\gamma>0 .
$$
空间坐标为纵、横两维，$e_x$ 为原纵向单位向量。圆心为 $d e_x$。新的内向法线是 $n$，新切楔 $W'$ 在零时有切点 $d e_x-Rn$。在新坐标中，以 $x_0=d e_x-d_r n$ 为原点、以 $r$ 为长度单位，则盘和切楔恰为 $D_{a_r},W_{a_r}$，实际切线换成 $\sigma_{\log r}X$。$a_r/a\to r$。

在新坐标中取上一节的 $\psi(1,y,0)$，按协变换元搬回得到 $\xi_a'$。它是起点为 $x_0$、虚部在 $n$ 方向推进 $y$ 的单位磁点，故与 $\psi(r,y,w)$ 的普通距离是 $O(a)$，因为 $x_0=(O(a),w)$、$n=e_x+O(a)$。记
$$
       p_r=\langle H_{\rm time}\rangle_{\psi(r,0,0)},\qquad
       q_r=\langle Q\rangle_{\psi(r,0,0)} .
$$
换单位后 $p$ 变为 $r p_r$，$q$ 变为 $q_r/r$，后者由抛物线切口的逆长度系数或 $b(Y^2+\kappa)$ 换元。上一节因此给
$$
  \lim_{a\downarrow0}
       \frac{\langle K(W')-K(D_a)\rangle_{\xi_a'}}a=2q_r\cosh y.
                                                                    \tag{8}
$$
再把楔换回 $W_a$。相对于圆心，两楔生成元均为各自方向的推进加 $R H_{\rm time}$。新法线的正交方向推进在 $\xi_a'$ 上期望为零，因关于该横向的反射对称。因此
$$
     \langle K(W_a)-K(W')\rangle_{\xi_a'}
        =(1-\cos\gamma)
                 \left(R p_r\cosh y-\langle K(W')\rangle_{\xi_a'}\right).
$$
最后一项 $\langle K(W')\rangle_{\xi_a'}$ 一致有界，因新坐标中楔棱距原点 $a_r$，波固定。$R(1-\cos\gamma)/a\to w^2$。由 (8) 及 (5)
$$
        \lim_{a\downarrow0}
          \frac{\langle C_a\rangle_{\psi(r,y,w)}}a
                     =(2q_r+w^2p_r)\cosh y .
$$
这恰为 $\langle Q+\widetilde Q\rangle_{\psi(r,y,w)}$。横移给 $2wbY$ 的交叉期望由横反射消去，二次项是 $w^2 b$，另一方向为 $w^2P_u$，推进给两份相反的指数因子。

## 全部矩阵元和条带内极限

单枚点波已得 (1) 首式的对角。由非负型 Cauchy，每个有限线性组合和其 $J_W$ 像都有 $O(a)$ 上盖，所以 (4) 与 (2) 对这些组合均成立。(2) 按稠密性和一致酉界延到整个单磁闭空间。对任一固定有限表，取 $C_a/a$ 的矩阵聚点。由 (4) 减去 $Q+\widetilde Q$ 后半正定，且每个对角为零，故矩阵为零。所有聚点唯一，证 (1) 首式。次式由 $K(W_a)=K(W)+aH_{\rm time}$。

固定 $\xi\in\mathcal P$。用 $w=e^z$ 把条带换到下半面，在本节 $w$ 只表该复变量，记
$$
          F_a(w)=\langle\xi,(1-B_a(z))\xi\rangle/a,\qquad
          d\lambda_a(x)=\frac{\Re F_a(x)}{\pi(x-1)^2}\,dx .
$$
每个 $F_a$ 有界全纯，实部非负。按盘缘稿 (3) 第一行，$\lambda_a$ 是非负有限测度，总量 $\langle C_a\rangle_\xi/a$。确实 $x=\pm e^y$ 在两条边上给 $|dx|/(x-1)^2=dy/(4\sinh^2(y/2))$ 或 $dy/(4\cosh^2(y/2))$。上述 (4) 证明对 $\mathcal P$ 取等，因此在加上无穷点的实轴上
$$
             \lambda_a\longrightarrow
                   \langle Q\rangle_\xi\,\delta_0
                       +\langle\widetilde Q\rangle_\xi\,\delta_\infty .
$$
具体先在两个 $h$ 紧段用 (2)，让紧段穷尽即给任意零点及无穷点邻域的质量下界，再用总量取等。

由实部 Poisson 公式和 $F_a(1)=0$，
$$
            F_a(w)=i(w-1)
                       \int\frac{1-x}{w-x}\,d\lambda_a(x) .
$$
右边与左边实部相同，差的纯虚常数沿 $w=1-i\theta$ 送 $\theta\downarrow0$ 确定，此时分式有界且 $\lambda_a$ 有限。分式在紧化实轴上连续，在 $0,\infty$ 分别取 $1/w,1$。因此取得 (3) 的对角式，局部一致由核族在紧参数上的一致连续性。复极化即得全部矩阵元。

**范围。** 只得到稠密单磁波域的矩阵元和强边界渐近，没有得到盘缘模能量的一阶符号，也未据此识别整个角能量测度。2026-12-12 09:31 UTC 所读盘缘稿 SHA256 前缀 ee5cd7114ce0。
