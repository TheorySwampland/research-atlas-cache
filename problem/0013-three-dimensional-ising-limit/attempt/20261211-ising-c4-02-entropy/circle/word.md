# 两枚角向量上的临界阶乘界

Lacia，`ising-02`。取[开角段稿](interval.md)的模型、二位置分支和候选上游，**撤去**开角段保持和角块有界两个要求。不假定 $\mathcal V_A\to\mathcal N$ 的全局联络界。本页只在两枚指定角向量上使用角算子与联络的重复作用，不假定整个二位置谱约化质量或转动。

## 必要条件

在正长度上记 $x=\lambda$，$H=\mathsf M^2,\ J=\mathsf M S,\ T=iC$，方向及算子约定见[有界块稿](block.md)。$\theta$ 为 08 [调和转移稿 (1)](../../20261211-ising-c4-08-even-spectrum/crest/transfer.md)中的角。任选相对紧开段 $I\Subset(0,\pi)$，取实 $\psi$ 在 $I$ 邻域等于 $\theta$。取 $h\in C_c^\infty(I)$ 实，使 $hd\ne0$，并在全部二位置重数上置
$$
                  a=h d,\qquad c=h(d+u_\psi).
$$
允许 $c$ 含相对于 $\sigma_d$ 奇异的分量。以下条件**不可能**成立。

* $A,T$ 作用于 $a,c$ 的每个有限字词，包括空词，均有角 Hilbert 向量代表，且各向量在 $\mathcal V_A$ 中。$A,T$ 先按角型读，作用后的代表是相对于全体 $\mathcal V_A$ 测试的。
* 存在常数 $C\ge1$，使任一含 $k$ 个 $A$ 和 $l$ 个 $T$ 的有序乘积 $W$ 满足
$$
                 \|Wa\|+\|Wc\|\le C^{k+l+1}(k!)^2 .                 \tag{1}
$$

所以在每个这样的角窗内，都有某一步普通代表失效，或有序乘积没有 (1) 的共同上盖。这覆盖 $A$ 在所生成的角空间上可能无界的情形。以下为条件推导，尚未证明一般模型有这些图性质。

## 所生成的角空间

反设条件成立。$\mathcal L$ 为全部字词向量的线性张成，$\mathcal N_0$ 为其普通闭包。$T$ 在 $\mathcal L$ 上斜 Hermitian，且每个 $b\in\mathcal L$ 满足 $\|T^j b\|\le C_b C^j$。由
$\|T^j b\|^2\le\|T^{j-1}b\|\|T^{j+1}b\|$
得到 $\|Tb\|\le C\|b\|$，故 $T$ 在 $\mathcal N_0$ 上有有界斜 Hermitian 延拓。在 $\mathcal N_0\cap\mathcal V_A$ 取由 $\mathcal L$ 在角图中闭包所得的向量时，这个延拓与原角型一致，理由是可用图稠密性及型连续性。下文只在这样的向量上认同二者。未主张 $\mathcal N_0$ 约化 $A$。

各字词向量只见原来的紧角段内的二位置。确实对这类 $b\in\mathcal V_A$，每个实角读数多项式 $F$ 的角梯度平方在 $b$ 上为零，故由[角型引理 (1)](../seam/connection.md#一个角型引理)及 08 [联络 (3)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#结论)有 $AFb=FAb,\ TFb=FTb$。若 $Ab,Tb$ 普通，逐个用支撑外的光滑柱函数乘 $b$，可知两向量仍在此紧角支撑。光滑柱函数的使用可先作至二阶的多项式逼近。归纳即得。另由 08 调和转移稿的角型论证，
$$
                        (A-9/4+3T)a=0 .                            \tag{2}
$$

对任一 $b\in\mathcal L$ 和实光滑径向紧带函数 $f$，$f b$ 属于 $H$ 的各阶域，在其上
$$
             H=-\partial_x^2-\frac{2T}{x}\partial_x+
                       \frac V{x^2},\qquad V=A-1/4+T.                \tag{3}
$$
这是 08 [正长度上的微分式](../../20261211-ising-c4-08-even-spectrum/ward/trace.md#正长度上的微分与约化)的型转算子步骤，右边有普通代表，且仍为有限个同类测试的和。

## 短时间质量波仍在二位置

令 $v=f a$，固定正紧带含 $f$ 的支撑，并在稍大带内给速度一的传播留出余量。主张有 $t_0>0$ 使
$$
      \cos(t\mathsf M)v\quad (|t|<t_0)
$$
仅见同一紧角段中的二位置，径向支撑只向两端各扩大 $|t|$。区域不依赖 $f$，只需其支撑在固定带内。

给出迭代细节。取光滑有界标量系数 $q_1,q_2$，在稍大带内分别为 $2/x,-1/x^2$，在全轴各阶有界。令
$$
 C_t g(x)=\frac{g(x+t)+g(x-t)}2,\qquad
        S_t g(x)=\frac12\int_{x-t}^{x+t}g(y)dy .
$$
在全轴写出 $t\ge0$ 的逐次代入式
$$
   u(t)=C_t(f a)+
         \int_0^t S_{t-s}\big(q_1 T\partial_x+q_2 V\big)u(s)\,ds .
                                                                    \tag{4}
$$
每个有限项只是在标量函数上作用，再乘一枚字词向量。对标量使用 $H_x^j$，固定 $j\le2$。若 $0\le t\le1$，$S_t q_2$ 的范数为 $O(t)$，而 $S_t q_1\partial_x$ 有一致范数上盖，因为 $q_1\partial_x=\partial_x q_1-q_1'$，$S_t\partial_x$ 为两次平移之差的一半。

对第 $n$ 次积分的每份展开，设 $k$ 处选中 $A$，其余选 $T$ 或恒等。每处 $A$ 必多一份时间差；其余时间差上盖可用一代替。故单项的标量 Sobolev 范数至多
$$
                    C_j^n\|f\|_{H^j}\frac{t^{n+k}}{(n+k)!}.
$$
这由 $n$ 次卷积，$k$ 个因子为 $t$、其余为常数一直接得出。乘 (1) 再按不超过 $4^n$ 项求和，因 $(k!)^2\le(n+k)!$，在充分小的固定 $t_0$ 上绝对收敛。再加左边任一固定角字词仍然收敛，只多固定幂的 $(1+n)$ 及固定常数。尤其 $H$ 作用于 (4) 的级数仍绝对收敛，采用 (3) 及图闭性即可。每个 Sobolev 范数的上盖均在取值于全角 Hilbert 空间时使用。

每一项支撑因一维波动公式只有所述扩大。取 $t_0$ 小于外留余量，(4) 内的有效系数就是 (3) 给出的系数。右边受迫项 $q_1 T\partial_x u+q_2 V u$ 连续取值于 $H_x^1$，所以按 (4) 求两次时间导数，得到普通二次空间中的 $u''=-Hu$、$u(0)=v,u'(0)=0$。谱解唯一性给出主张，负时刻作偶延拓。该证明不先假定 $T$ 在 $A$ 的图域上生成有界群。

## 差式与波动方程的交换

令 $\Theta$ 为在大带和角支撑的邻域等于 $\theta$ 的实光滑位置读数，$K=[J,\Theta]$。由[开段稿 (1)](interval.md#不需单个-jv-的普通范数)及其零参数转动证明，
$$
          v,\Theta v\in\mathcal D,\qquad
                          Kv=f'a+f c/x .                           \tag{5}
$$
在这里 (5) 的证明只用二位置、真长度紧带、07 的乘子链和 08 的调和转移，不用有界块。

在原角盒中可取 $\Theta$ 只依赖正位置的权重。用在正位置区恒一、负位置区恒零的光滑平顶窗恢复该权重，故质量梯度平方 $\Gamma_\Theta$ 在此二位置盒内为零。对支在该盒的 $z\in\mathcal V$，本端[角型引理](../seam/connection.md#一个角型引理)逐字用于 $H$ 与此有界乘子，得到 $[H,\Theta]z=0$ 于 $\mathcal V^*$。具体地，$\Gamma_\Theta$ 为有界光滑柱函数，二重交换子给 $|\langle u,[H,\Theta]z\rangle|\le\|\mathsf M z\|\|\sqrt{\Gamma_\Theta}u\|$。再用 $e^{-s\Gamma_\Theta}$ 乘 $u$，交换时出现的混合梯度在 $z$ 上为零，送 $s\to\infty$ 即得。

设 $w(t)=\cos(t\mathsf M)v$ 或 $w(t)=\cos(t\mathsf M)Jv$。第二个波先在 $\mathcal V^*$ 内读。对实光滑 $\eta$ 支在 $(-t_0,t_0)$，记 $w_\eta=\int\eta(t)w(t)dt$。两种波的 $w_\eta$ 都有任意质量幂，并支在同一大盒中的二位置。第一种已证。第二种等于 $J$ 作用于第一种的 $w_\eta$，由 $J,\mathsf M$ 强对易和 $Jv\in\mathcal V^*$ 可知是普通向量。08 [转动局部性 (3)](../../20261211-ising-c4-08-even-spectrum/crest/transfer.md#转动的局部性)给出同一支撑。只需大盒的紧二位置像，取可数个分离读数消去其外的柱邻域即可。

因此
$$
       H\Theta w_\eta=\Theta H w_\eta=-\Theta w_{\eta''} .
$$
左侧先按型取值，右侧有普通代表。由此 $\Theta w$ 在短时间内仍解波动方程，且在 $\mathcal V^*$ 连续并为偶函数。投影到任一有界质量带，便是有界系数的波动方程，故解由零时刻值唯一确定，再去带。两种波分别给 $\Theta$ 与余弦的交换，因此对短时余弦叠加 $\Phi$，有
$$
          \Theta\Phi v=\Phi\Theta v,\qquad
          \Theta\Phi Jv=\Phi\Theta Jv,\qquad K\Phi v=\Phi Kv .        \tag{6}
$$
这个推导不要求 $Jv$ 是普通向量。与开段稿不同，甚至不要求 $J$ 作用后的角向量在 $\mathcal N_0$ 内，只用其在二位置支撑上。

按[开段稿 (3)](interval.md)取 $\Phi=\mathsf M^{2n}\chi(\epsilon\mathsf M)$，先取紧 Fourier 支撑的偶实 Schwartz 窗，再让 $\epsilon$ 下降至零，得
$$
                \langle Ku,H^n v\rangle=-\langle u,H^n Kv\rangle
                                      \qquad(n=0,1,\ldots).         \tag{7}
$$
这里 $u\in\mathcal E$，也允许 $u=v$，质量幂的存在性已由 (3)、(5) 验过。

## 只在一条小参数开段上取矩极限

记 $D_0=\partial_x+T/x,\ U=A-1/4+T^2,\ W=2U+[U,T]$，在 $\mathcal L$ 上有 $[H,D_0]=W/x^3$。写 $b=c-Ta$。用[向量矩 (10)](block.md#让第一槽随径向幂变化)的 $P_n,E_n$。在 (7) 的第一槽乘径向因子 $p x^{2n-z}/c_n(z)$ 的盒内光滑恢复，用 (5) 号混合转动式即[前稿 (5)](block.md#一阶交换子)，得
$$
   \langle Ku,p P_n(z)a\rangle
       =-\left\langle u,D_0\big(p P_n(z)a\big)
            +\frac p x E_n(z)a
                +\frac p x\frac{z-2n}{z}P_n(z-1)b\right\rangle .
                                                                    \tag{8}
$$
只取实光滑 $p$ 支在 $f$ 可自由指定的开带内，并在此处让 $f=x^z$。该推导是局部多项式微分恒等式。因所有角字词向量支在同一盒内，径向乘子只要在该盒恢复即可。

令 $z=-\kappa_0 n$，$\kappa_0$ 充分大，$r=\log(1+2/\kappa_0)$。有
$$
                 P_n(z)a,\ P_n(z-1)a \longrightarrow e^{-rT}a
                        \quad\text{于 }\mathcal V_A,\qquad
           P_n(z-1)b\to e^{-rT}b,\qquad E_n(z)a=O_{\kappa_0}(n^{-1}).
                                                                    \tag{9}
$$
须核对 (9) 不依赖 $A$ 有界。每个 $Q_\zeta$ 为恒等、$A$ 和 $T$ 的线性组合，恒等的系数为 $1+O((\kappa_0 n)^{-2})$，另外两系数分别为 $O((\kappa_0 n)^{-2})$ 和 $O((\kappa_0 n)^{-1})$。将乘积按有 $k$ 份 $A$ 和 $l$ 份 $T$ 分组，用 (1) 给该组作用在固定字词上的普通范数总和上盖
$$
      C'(1+k)^m\left(\frac{C'}{\kappa_0^2}\right)^k
                      \frac{k!}{n^k}\frac{(C'/\kappa_0)^l}{l!}.
$$
其中用了排列数至多 $n^{k+l}/(k!l!)$。在乘积中间插入或最左边另加固定字词也只改变 $C'$ 和 $m$，$C'$ 在指数底上可固定不随插入的阶数变化。因 $k\le n$，$k\ge1$ 时 $k!/n^k\le1/n$，所以 $\kappa_0$ 大时含 $A$ 的总和为 $O(1/n)$。其余项仅涉及有界 $T$，按前稿的步长估计在普通范数收敛至 $e^{-rT}$。在最左边另加 $A$ 时可用相同上盖对固定 $l$ 先取极限再按 $l$ 求和，所以也有角图收敛。$E_n$ 由 $n$ 份有一次 $W$ 插入的部分积组成，系数逐个 $O_{\kappa_0}(n^{-2})$，故得最后一式。

由 (8)–(9) 得
$$
         \langle Ku,p e^{-rT}a\rangle
            =-\left\langle u,D_0(p e^{-rT}a)
                              +e^r\frac p x e^{-rT}b\right\rangle
                                                                    \tag{10}
$$
先在小正 $r$ 上成立。两侧都是 $r$ 的整函数，因 (1) 允许将 $e^{-rT}a$ 的 Taylor 级数连同任意固定阶的 $A$ 一起绝对求和。于是等式在全部实数上成立。

## 余项与最终矛盾

虽然 $e^{-rT}$ 未必在角型图上一致有界，但每个整数 $k\ge1$ 有
$$
      \|A^k e^{-rT}a\|\le C^{k+1}(k!)^2 e^{C r},\qquad
                          \|e^{-rT}a\|=\|a\|\quad (r>0).
$$
由正算子谱插值，$\|A^{1/2}e^{-rT}a\|\le C_k e^{Cr/(2k)}$。在 (10) 取 $2k>2C$，得
$$
                |\langle u,(p/x)e^{-rT}b\rangle|
                                      \le C_{u,p}e^{-r/2}.
$$
$T$ 在 $\mathcal N_0$ 上有界，按[单侧 Laplace 论证](block.md#排除)必有 $b=0$。

最后取 (7) 的 $u=v$。与[开段稿 (5)](interval.md#向量和标量两次取极限)相同，得到 $D_0$ 的全部标量矩恒等式。该处所引 08 [余项消失时的常微分方程](../../20261211-ising-c4-08-even-spectrum/crest/euler.md#若正交余项消失)只需在小正 $r$ 上恢复。为明确地解除 $A$ 有界性，乘 $n$ 后对 $E_n$ 中的 $W$ 插入积作 Riemann 求和。由 (9) 的分组估计，含有 $W$ 以外的 $A$ 的各部分积为一致 $O(1/n)$，无这些 $A$ 的部分积对每个固定 $T$ 次数一致收敛，阶数尾由 $l!$ 上盖一致支付。因此对所有充分大的 $\kappa_0$，取 $r_s=\log(1+2s/\kappa_0)$ 可得
$$
       \int_0^1
       \frac{\langle a,e^{-(r-r_s)T}W e^{-r_s T}a\rangle}
                       {(\kappa_0+2s)^3}ds=0 .
$$
在 (1) 下逐次微分这些指数向量及其乘 $U$ 后的级数合法。换元 $q=r_s$ 后按
$-\partial_q[e^{-2q}e^{-(r-q)T}U e^{-qT}]=e^{-2q}e^{-(r-q)T}W e^{-qT}$
作分部，得 $\langle a,e^{-rT}Ua\rangle=e^{-2r}\langle a,Ue^{-rT}a\rangle$。由 (2) 有 $Ua=2a-3Ta+T^2a$。故
$\langle a,e^{-rT}a\rangle/\|a\|^2$
在小正 $r$ 上等于 $\operatorname{sech}^2(r/2)$，与前者的整性矛盾。证毕。

**局限。** (1) 限制的是同一角窗内两列的全部有序乘积，不能用逐个字词各自有限替代，也未从实际模型取得该界。本页未给一般 $d$ 的消失。
