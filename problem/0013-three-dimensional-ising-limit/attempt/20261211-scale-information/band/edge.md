# 有限枚平板磁窗的局部中心极限展开

ising-04，Lacia。取 [窄平板窗 (1)](packet.md) 的 $h,U,d,a_j,\varphi,\epsilon$ 及题定磁切线 $Z$。只用该稿 (2) 的前提，另用 [任意边界下的单盒估计 (2)–(3)](../../20261211-tangent-uniqueness/field/density.md)。记 $Y=Y_{Z,\epsilon}$，$\Gamma_r=\kappa_r(Y)$ 是其 $r$ 阶累积量对称张量，$\gamma_d$ 为标准高斯密度。记
$$
       \mathsf H_m(x)=(-1)^m\gamma_d(x)^{-1}\nabla^m\gamma_d(x)
$$
为 Hermite 张量，冒号为全部指标收缩。下面的结论对 $Z$ 一致，取 $\epsilon$ 充分小。窗组和维数 $d$ 固定。

## 任意固定阶的展开

$Y$ 有光滑密度 $p_\epsilon$。对每个整数 $L\ge1$，
$$
 \boxed{\quad
      p_\epsilon(x)=\gamma_d(x)
                   \left(1+\sum_{l=1}^L Q_{l,\epsilon}(x)\right)
                       +O_L(\epsilon^{L+1}),
                         \qquad x\in\mathbb R^d ,
         \quad}                                                     \tag{1}
$$
其中
$$
 Q_{l,\epsilon}(x)=
      \sum_{k=1}^{l}\frac{1}{k!}
        \sum_{\substack{r_1,\ldots,r_k\ge4\ \mathrm{even}\\
                               \sum_j (r_j/2-1)=l}}
           \frac{\Gamma_{r_1}\otimes\cdots\otimes\Gamma_{r_k}
                         :\mathsf H_{r_1+\cdots+r_k}(x)}
                          {\prod_j r_j!}.
$$
误差在任意固定阶空间导数下同样成立。$Q_{l,\epsilon}$ 次数至多 $4l$，系数 $O_l(\epsilon^l)$。这是用**实际**累积量的 Edgeworth 展开，未主张每个累积量对 $\epsilon$ 都有整幂 Taylor 级数。取 $1<\theta<4a-1$，首阶为
$$
    Q_{1,\epsilon}(x)=\epsilon P_Z(x)
              +O\big(\epsilon^{1+\theta}(1+|x|)^4\big),\qquad
     P_Z(x)=\frac{T_Z:\mathsf H_4(x)}{4!},\quad T_Z=\mathcal T_Z^{(4)}
                                                                    \tag{2}
$$
这里 $T_Z$ 取给定 $d$ 枚横向窗上的四阶张量。例外横向和均已在 [时间差积分 (3)](packet.md) 处理。

## 对长条支撑一致的特征函数上盖

对 $\xi\in\mathbb R^d$ 写 $R=|\xi|$。有
$$
     \left|E e^{i\xi\cdot Y}\right|
         \le
       \begin{cases}
          \exp(-c R^2),& R\sqrt\epsilon\le1,\\[2pt]
          \exp\big[-c\epsilon^{-1}(R\sqrt\epsilon)^{3/(3-a)}\big],
                        &R\sqrt\epsilon\ge1 .
       \end{cases}                                                 \tag{3}
$$
先看任一实单位方向 $e$ 的三维窗 $F^Z_{\epsilon,e}=\sum_j e_j F^Z_{j,\epsilon}$。由 [频谱的局部导数界](odd.md#窗的高阶尾) 与 Fourier 反演，
$$
       \epsilon^{-1/2}F^Z_{\epsilon,e}(x,t)
          =2\Re\!\left(e^{iht}b_{Z,e}(x)\right)\psi(\epsilon t)
                  +O(\epsilon),\qquad
       \widehat b_{Z,e}(q)
              =\frac{\sum_j e_j a_j(q)}{\sqrt{k_Z(q,h)}}.           \tag{4}
$$
误差对 $(x,t)$ 一致。$\{b_{Z,e}\}$ 在二维 Schwartz 拓扑预紧，二次范数有正下界。因此在某个有界区内的固定小圆盘上，$b_{Z,e}$ 距某一非零复数小于其模的四分之一，模有一致正下界，圆盘位置和复数可随 $Z,e$ 改变。用 $\psi$ 的一个离零实区间，在相应长度 $\asymp\epsilon^{-1}$ 的时间段中逐个周期选取相位合适的固定短区间，得到至少 $c/\epsilon$ 枚相互分开的固定小立方，每个立方内 (4) 左端同号且绝对值在统一的正紧段。立方边长可取同一小常数 $s_0$。

以下先固定 $\epsilon,\xi,Z$，在实现 $Z$ 的原格列上用这些立方。格距分母记 $P\to\infty$。在原格上边长为 $rP$ 的小盒，权除去 $\sqrt\epsilon$ 和整盒统一的正负号后落于固定正紧段，故 [单盒估计 (3)](../../20261211-tangent-uniqueness/field/density.md) 的相位参数绝对值为
$$
        R\sqrt\epsilon\, A_{\lfloor rP\rfloor}/A_P
                     \asymp R\sqrt\epsilon\, r^3 g_Z(r).
$$
$A_P$ 是原格高斯窗标准差，另一固定探针只需有界单位比。这里的比较用于固定 $r$ 再令 $P\to\infty$，所有 $r$ 的比较常数共用。可先用站点采样，取整后小盒仍在选定立方内。$R\sqrt\epsilon\le1$ 时取充分小的固定 $r_0\ll s_0$ 使该参数小于单盒阈值，模有 $cR\sqrt\epsilon$ 下界。在每个立方内取至少一只盒。给定盒并以外自旋，盒内相互独立，得到 (3) 第一行。

$R\sqrt\epsilon\ge1$ 时取 $0<r\le r_0$ 使 $R\sqrt\epsilon\,r^3g_Z(r)$ 位于某固定充分小的正紧段。可沿二幂减小 $r$ 取第一次低于固定阈值的宽度，因相邻比有共同正下界。若 $r_0$ 已满足上界，用 $R\sqrt\epsilon\ge1$ 保证下界。由滑动幂 $g_Z(r)\gtrsim r^{-a}$，有
$$
                  r^{-3}\gtrsim(R\sqrt\epsilon)^{3/(3-a)}.
$$
在各立方内放至少 $c r^{-3}$ 枚不相邻小盒，条件于其外自旋，各盒特征函数模至多一个小于一的统一常数。得到 (3) 第二行。以上只用一层磁场候选，原格限制不含无限频率的一致网格条件，先固定每一实频再沿格距列传递即可。$R=0$ 直接成立。因而 (3) 给光滑密度与任意固定阶导数的一致上盖。

## 控制低频 Taylor 尾

记 $\mathcal A(\xi)=E e^{i\xi\cdot Y}$。取任意指定的 $L$ 与空间导数阶数 $m$。令
$$
        b_\epsilon=\sqrt{A\log(1/\epsilon)},\qquad
        N=\lceil B\log(1/\epsilon)\rceil .
$$
先取 $A$ 足够大。由 (3)，$|\xi|>b_\epsilon$ 的 $(1+|\xi|)^m|\mathcal A(\xi)|$ 积分为 $O(\epsilon^{L+2})$。有限个高斯乘多项式的尾同理。现只取 $|\xi|\le b_\epsilon$。对复参数 $z$，置
$$
          G(z)=\sum_{r=2}^{N}\frac{(iz)^r}{r!}
                                      \Gamma_r:\xi^{\otimes r}.
$$
[窄平板 (2)](packet.md) 适用于所有 $r\le N$，因为 $B$ 固定。对 $|z|\le2$，
$$
      G(z)=-z^2|\xi|^2/2+O\big(\epsilon(1+|\xi|)^4\big)
                          +O(\epsilon^{6/5}).
$$
具体地 $r\ge6$ 时每项由 $(Cr)^{Cr}(1+|\xi|)^r\epsilon^{r/2-1}$ 上盖。$r\le N$ 使每个固定幂的 $r$ 及 $b_\epsilon$ 都只花对数的固定次幂，因此对所有充分小 $\epsilon$，这份上盖至多 $\epsilon^{r/5}$，对 $6\le r\le N$ 同时成立。四阶单列，奇阶为零。

在 $|z|\le2$ 上，$e^{G(z)}$ 和 $\mathcal A(z\xi)$ 的模均至多 $C\exp(C|\xi|^2)$，后者用次高斯。它们在零的前 $N$ 阶 Taylor 系数连同常数项相同，按累积量的定义逐项成立。即使 $\mathcal A$ 在复盘内有零，也没有对它在整个盘内取对数。由 Cauchy 在 $z=1$ 得
$$
        |\mathcal A(\xi)-e^{G(1)}|
                            \le C\,2^{-N}\exp(C|\xi|^2).
$$
现在把 $B$ 取为仅依前述常数、$A,L,m,d$ 的充分大固定数，令误差在此球上乘 $(1+|\xi|)^m$ 积分仍为 $O(\epsilon^{L+2})$。

## 逐项反演

从 $G(1)$ 去掉二次项。其余和中 $r>10(L+2)$ 的尾由上面的几何级数界至多 $C\epsilon^{2(L+2)}$。其余只有固定有限项。将这些项的指数按权 $r/2-1$ 展开到总权 $L$。余项在当前频球上受 $C_L\epsilon^{L+1}(1+|\xi|)^{C_L}$ 上盖，因为这有限和在球上一致趋零；可先在普通指数函数中取 $L$ 阶 Taylor 多项式，再删去总权超限部分。乘回 $e^{-|\xi|^2/2}$ 后，余项的任意固定阶带权一次积分为 $O_L(\epsilon^{L+1})$。余下每项的 $(i\xi)^{\otimes r}$ 作 Fourier 反演正给 $\gamma_d\mathsf H_r$。得到 (1)–(2)。用的是 $\gamma_d$ 上的光滑 Hermite 多项式，未调用不同窗口间独立性。
