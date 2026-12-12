# 一个固定正磁窗的反向倾斜与单次局部正弦读数

用[任意图样的奇投影](../../../20261211-tangent-uniqueness/higher/signed.md)、[远端磁响应的分离性](../../../20261211-tangent-uniqueness/transport/charge.md)、[相对平滑](../../../20261211-tangent-uniqueness/transport/tree.md)及其全尺度输入。这里不需要多次分支、尺度协变或已知二点极限。固定一枚 $g\in C_c^\infty(\mathbb R^3)$ 非负非零。$X_R,Y_S$ 是两份独立原格场，各用同一个参考窗按自己的方差归一。以 $E_{R,S;t}$ 表在原格施加密度

$$
       \frac{\exp(t X_R(g)-tY_S(g))}
       {E\exp(t X_R(g))\, E\exp(-t Y_S(g))}
$$

以后的期望。两个层保持独立。给定任一非负概率窗 $f\in C_c^\infty$、$0<h\le1$ 和 $b>0$，写 $f_{h,x}(y)=h^{-3}f((y-x)/h)$。只看两份场的和 $Z=X_R+Y_S$，取奇读数

$$
 \begin{aligned}
      T_0(Z)&=Z(g),\\
      T_{h,b,f}(Z)&= b\int g(x)\sin\big(Z(f_{h,x})/b\big)\,dx .
 \end{aligned}
$$

写 $\mathcal T$ 为这些读数的集合，令

$$
          B(t)=\sup_{T\in\mathcal T}
                       \limsup_{\min(R,S)\to\infty}
                                |E_{R,S;t} T(X_R+Y_S)| .
$$

每个 $T$ 在网格极限以前固定。$h$ 和 $b$ 不得随格距变化。两张格无需公度。只需可数稠密的三维窗和参数测试。对每个 $t$ 有 $B(t)<\infty$，见下文。

**二择一。** 令 $1/2<a\le d<3/4$ 为[两场之和稿 (1)](../../../20261211-tangent-uniqueness/transport/sum.md)的滑动幂指数，$a$ 是较小者。恰有以下一种情形。

* Comparator C 成立。于是 $B(t)=0$ 对所有 $t\ge0$ 成立。
* Comparator C 不成立。存在 $c>0$ 使每个 $t\ge1$ 都有
  $$
                          B(t)\ge c\, t^{a/(3-a)} .                    \tag{1}
  $$

因而只须在任一无界的磁源强度序列上，证明 $B(t)=o(t^{a/(3-a)})$。特别地，$O(t^{1/5})$ 已足够。以下推导不证明这个上盖。

## 两个系数

令 $\mathcal K$ 为方差归一的磁切线族，写 $\mathcal L_U$ 为以 $\mathcal L_U(U(f))=\int f$ 为单位的[远端磁泛函](../../../20261211-tangent-uniqueness/transport/charge.md)。对 $\mu\in\mathcal K$ 和 $u\in[0,1]$ 定义

$$
  A(\mu,u;\theta,f)=
       \frac{\mathcal L_U(\sin(\theta u U(f)))}
                       {\theta u\, E\cos(\theta u U(f))},
        \qquad U\sim\mu,
$$

在 $u=0$ 取值一。只用充分小的 $\theta>0$，使分母中的余弦均值至少 $1/2$。这是关于 $u,\mu$ 的连续函数。它是[远端响应](../../../20261211-tangent-uniqueness/transport/charge.md)对源 $i\theta u f$ 的解析延拓再除 $i\theta u$。故若 $\mu\ne\nu$ 且 $\max(u,v)=1$，必可取 $f,\theta$ 使

$$
               A(\mu,u;\theta,f)\ne A(\nu,v;\theta,f).               \tag{2}
$$

确实，两系数正时，否则解析延拓回实源后得到 $uU$ 与 $vV$ 的全部小正源响应一致，因而同律，方差归一又给 $u=v$。某系数为零时用[三近一远四点严格缺口](../../../20261211-tangent-uniqueness/transport/rigidity.md)，非零层的响应不恒为一。固定 $\mu,\nu$ 后，紧集 $\max(u,v)=1$ 上可用有限张 $f,\theta$ 表和共同的正间隙。各 $f$ 的支撑可限于一个固定盒。

对每个 $h\downarrow0$ 取 $X,Y$ 分别为 $\mu,\nu$ 在归一化 $h$ 伸缩下的逆像，仍是实际切线，联合取独立。记 $A_X=\|X(h\,\cdot)(\psi)\|_2$，$A_Y$ 同理，$\psi$ 是参考窗。置 $M=\max(A_X,A_Y)$，$u=A_X/M,v=A_Y/M$。取 (2) 的测试，$b=M/\theta$，$Z=X+Y$。在零场有

$$
 \left\|\frac{T_{h,b,f}(Z)}{C_h}-A_1 X(g)-A_2Y(g)\right\|_2
                         \le C h^\epsilon,                         \tag{3}
$$

其中 $A_1,A_2$ 是 (2) 左右两系数，
$C_h=E\cos(\theta u U(f))E\cos(\theta v V(f))\ge1/4$。
这正是[两层和场平滑 (2)](../../../20261211-tangent-uniqueness/transport/sum.md)的虚源奇部。为核对一致性，在格上对一个局部读数先平均掉第二层，第一层给 $b\,\mathcal L_U(\sin(\theta u U(f)))/A_X$ 再乘第二层余弦均值，除 $C_h$ 即得 $A_1$。另一层相同。每层读数的二次范数在减去只读另一层的条件均值后不超过 $C A_X$ 或 $C A_Y$，因为 $b\sin(z/b)$ 一致为一 Lipschitz。用[相对平滑 (3)](../../../20261211-tangent-uniqueness/transport/tree.md)及对另一层取条件均值的收缩，得到 (3)。这里模板有限，故即使 $u$ 或 $v$ 趋零也没有除小量的损失。

将 (3) 减去 $(A_1+A_2)T_0/2$，再乘 $2/(A_1-A_2)$，得到

$$
       \|c_1 T_{h,b,f}(Z)+c_0 T_0(Z)-[X(g)-Y(g)]\|_2
                                  \le C h^\epsilon,
              \qquad |c_0|+|c_1|\le C .                            \tag{4}
$$

常数可依赖所选的两枚不同切线，不依赖 $t,h$。每份读数本身在零场二次范数一致有界，$T_{h,b,f}$ 对固定支持窗族可由 (3) 或下节的直接比较得到。

## 固定磁场以后再送局部宽度趋零

给任一实际切线 $X$ 写 $m_X(t)=E_{tg} X(g)$。固定 $t$ 以后，两个倾斜密度的二范数乘积对 $X,Y$ 一致有界，由 Wick 上界即可。因此 (4) 在两种相反倾斜下给

$$
                   m_X(t)+m_Y(t)\le C B(t)+C_t h^\epsilon .        \tag{5}
$$

这里对每个固定 $h$ 分别取趋于 $X,Y$ 的两条网格列，线性读数与正弦积分的收敛可逐点配合有界收敛，倾斜由指数矩传递。即使 $h$ 缩小时这两份宏观切线互相逼近，(5) 仍成立。

在 $g$ 严格为正的小立方里排下 $c r^{-3}$ 枚互不相交的平移小窗 $b_0 \varphi((\,\cdot-z)/r)$，取非负紧支 $\varphi$ 和充分小的 $b_0$，使总和不超过 $g$。单窗二阶矩由滑动下幂及固定比例比较至少为 $c r^{6-2a}$。取 $r=t^{-1/(3-a)}$。每枚小窗的对数矩母函数在 $t$ 处至少为一固定正数，因为翻号对称和二阶矩项即可。由正关联，全部小窗的对数矩母函数相加给出整窗下界。故

$$
       t\,m_X(t)\ge \log E e^{t X(g)}
                       \ge c\, t^{3/(3-a)}
                    \qquad(t\ge1),
$$

其中有界 $t$ 区间可只用 $g$ 自己的二阶矩。将此一致下界代入 (5) 并送 $h\downarrow0$ 即得 (1)。若 C 成立，两个层的零场极限相同，交换两层再同时翻号保持倾斜律且把 $Z$ 送到 $-Z$，两种奇读数的均值都为零。

对 $B(t)$ 的有限性也可直接用单调耦合。每层的 $+tg$ 或 $-tg$ 律与其零场律分别可作有序耦合。$\sin$ 读数对输入改动的绝对值由 $g*\check f_h$ 下的绝对质量控制，$T_0$ 用 $g$。每个位置的预期非负变化由 GHS 至多为 $t(K_X*g)(x)$，对所有切线和全空间 $x$ 有共同上盖 $C_g t$，由二点局部可积及远处上盖。故 $B(t)\le C_g t$，这也说明允许任意支撑的概率窗不会使上确界发散。上述比较在网格上做后取极限即可。

## 一致域上的另一种表述

同格同单位时给定 $q_i=\sigma_i\tau_i$，一致域 $q=+1$ 上是无场双倍耦合铁磁，自旋与另一域独立。读数只用一致域上的和，故任何翻号奇的两个递增函数在此倾斜后仍有非负乘积均值。由一 Lipschitz 性，

$$
             \big(Z(g*\check f_h)\pm T_{h,b,f}(Z)\big)/2
$$

都是递增奇函数。因此 $E_t T_{h,b,f}(Z)^2\le E_t Z(g*\check f_h)^2$，后者由两层独立、均值相反及 GHS 有统一上盖。若能在异格对上述平方均值直接给出 $O_g(1)$，甚至 $o(t^{2a/(3-a)})$，亦足以证 C。此处只需网格极限后的界。

重要的单位限制是两张格上各自都先按同一参考窗的方差归一。若将原始自旋未定标相加，即使场律唯一，固定不同格宽的磁振幅仍可能不同，(2) 本身就能分开这两份同形不同振幅的场。不能把同格一致域的逐站翻号对称直接用于不同格距。
