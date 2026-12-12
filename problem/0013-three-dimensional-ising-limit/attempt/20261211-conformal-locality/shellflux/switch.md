# 转移平方的异侧比较与严格类空交换

采用[转移平方 (1)–(8)](invariant.md)、t16x [面能量 (1)–(5)](../../20261211-ising-kac-fold/mirror/energy.md)、[高类空差 (1)–(6)](../../20261211-ising-kac-fold/mirror/gap.md)、[全类空稿 (2)–(4)](../light/spacelike.md)的候选输入。单枚实际切线，$g_X(r)=\sqrt{K_X(r)}$，$\delta_+=\beta-1/2$。本页所用的 $A_{R,K}^\sigma(f)$ 始终由[转移平方 (1)](invariant.md)定义，纵向测试为 $\partial_v^n\delta_0$。记
$$
  \ell_n=
       \begin{cases}
            2\beta/(9-2\beta),& n=0,\\
            0,& n\ge1.
       \end{cases}
$$
特别 $\beta+\ell_0<19/20$。下文的任意小正数 $\eta$ 均可先取定，$n$ 只要是任意固定的非负整数。

## 结论

令 $1\le K\le cR$，取 $A,B\ge1$，$AB\le R^{2-\tau}$，$\tau>0$ 固定。设 $P=\mathbf1_{\{a\le A,\ b\le B\}}$。对某个固定整数 $m$，有
$$
 \boxed{\qquad
       \|P(A_{R,K}^+(f)-A_{R,K}^-(f))P\|
            \le C_\eta (1+B)^m
                  \frac{K+\sqrt A}{K^2}\,g_X(1/R) R^{\ell_n+\eta}.
        \qquad}                                                       \tag{1}
$$
对未取偶部的 $B_{R,K}^\sigma$ 亦成立。特别，两槽取充分高次的普通能量图时，可把右边的 $(1+B)^m(K+\sqrt A)/K^2$ 换成 $C/K$，其余因子不动。

取任意固定 $d_*>1/2$ 且 $R^{d_*}\le K\le cR$。$D$ 为光滑紧支时空磁窗的任意固定有限有序积，每一窗与
$\{(0,0,z):z\in\operatorname{supp}f\}$ 逐点严格类空。则
$$
 \boxed{\quad
     |\langle\xi,[A_{R,K}^\sigma(f),D]\psi\rangle|
        \le C_{\eta,d_*}\frac{R^{\beta+\ell_n+\eta}}{K}
                       \|E^{m'}\xi\|\|E^{m'}\psi\| .
       \quad}                                                        \tag{2}
$$
因而在 $d_*>\beta+\ell_n$ 时，整个频率范围都有严格幂。$n=0$ 和 $K=cR$ 时可取任意小于 $1/20$ 的衰减幂。$n=1$ 时已允许 $d_*>\beta$。若在 (2) 中只取两端真空，再平移及作光滑紧支时空测试 $f_0$，令
$$
     C_{R,K}=R^2 K^{-2}(1-\mu(\cos Kx))j_R,\qquad
     W_{R,K}(f_0)=ib(-ib)^n\,\widehat f_0(a,b,k) C_{R,K}.
$$
$D$ 的每枚窗均与 $\operatorname{supp}f_0$ 严格类空，$f_0$ 为实，则
$$
 \boxed{\quad
       |\langle W_{R,K}(f_0),D\Omega\rangle
                  -\langle D^*\Omega,W_{R,K}(f_0)\rangle|
          \le C_{\eta,d_*}\frac{R^{\beta+\ell_n+\eta}}{K}.
       \quad}                                                        \tag{3}
$$

## 跳跃核

在磁转移 $(\alpha,\gamma,k)$ 中，乘子差精确等于
$$
          2\pi i\,\operatorname{sgn}(\alpha)\,
                \omega(k/R)\chi\big((k^2-2\alpha\gamma)/R^2\big).
$$
因 $\operatorname{supp}\chi\Subset(c_2^2,\infty)$ 且 $|k|<c_2R$，该式只读 $-2\alpha\gamma/R^2$ 在固定严格正紧带内的转移。因此 $T_R^\sigma(f,h')$ 在原矩形的两槽间无跳跃，以下取 $R$ 充分大。余下两项都把带调制的跳跃磁型 $\Delta T$ 或其伴随作用到 $P$，再与 $H_{\exp(\pm iK\,\cdot\,)}P$ 配对。中间槽只读 $b\le B$。于是 $\alpha>0,\ \gamma<0$，因 $|\alpha|\gtrsim R^2/B\gg A$。取光滑二幂段 $-\gamma\asymp G\le 2B$，$Q=R^2/G$，中间槽在 $a\asymp Q$。记该段为 $\Delta T_G$。按[高端的半阶](../light/gap.md#高端的半阶)，
$$
      \|\mathbf1_{a\asymp Q} H_{\exp(\pm iK\,\cdot\,)}P\|
             \le C(1+B)^m(K+\sqrt A)\sqrt G/R .                     \tag{4}
$$

对磁型有两个上盖，均在中间槽投影后取值，
$$
 \begin{split}
     \|\Delta T_G P\|&\le C (1+B)^m G^n
             R^{-1/2}g_X(1/R)\max(1,G^{-\delta_+/2}),\\
     \|\Delta T_G P\|&\le C_\eta (1+B)^m G^n
             R^{-1+\eta}g_X(1/R)\max(1,G^{-1/2-\beta/3}).
 \end{split}                                                        \tag{5}
$$
说明与[高类空差 (3)、(6)](../../20261211-ising-kac-fold/mirror/gap.md)的差别。两行均先提走 $G^n$，余下的乘子在 $(\alpha/Q,\gamma/G,k/R)$ 是共同紧支光滑族，含 $\omega$ 与 $\chi$ 在这三变量的光滑合成。故第一行仍可由反变换一次范数乘[异带磁窗 (7)](../marginal/negative.md#任意转移的不同法向带)得到。保留该式证明中长度 $r=Q^{-1/2}$ 的实际磁因子 $r^{1/2}g_X(r)$，横向只付 $\|f\|_2$，由滑动幂在 $G\le1$ 时至多为 $C R^{-1/2}g_X(1/R)G^{-\delta_+/2}$，$G>1$ 的费用并入 $1+B$ 的固定次幂。若 $r$ 在某个固定区间离零，用同一上盖增大常数即可。

第二行换到 $(a/Q,b/G,k/R)$。$\Delta T_G$ 的测试在新单位中为
$$
       \frac{G^n g_X(1/R)}R
             \int f(x/R)e^{\mp iKx/R} T(x)\,dx ,
$$
$T(x)$ 是一枚共同 Schwartz 磁窗的横向平移。$T(x)$ 严格降低 $b/G+c_3 a/Q$，$c_3$ 是固定小常数。$T(x)^*P=0$ 用的是 $A/Q\le2R^{-\tau}$，因转移 $\alpha/Q$ 有严格正下界。按[面能量稿 (5)](../../20261211-ising-kac-fold/mirror/energy.md#磁探测器)，单位输入在 $P$ 时，$T(x)$ 所得向量的模方积分至多 $C(1+B/G)^{1+2\beta/3}$。积分平方中的近区 $|x-x'|\le R^{2\eta}$ 只多付 $C R^{2\eta}$，远区按 $T(x)^*P=0$ 用交换子及其任意次距离逆幂。横窗支撑长度 $O(R)$ 由取足够多次逆幂支付，调制只用模长为一。故开方后得第二行。两行所用 $1+B$ 的指数都与 $A$ 无关。

将 (4) 与 (5) 次行及 $R^2/K^2$ 相乘。$G\le1$ 每段付 $G^{n-\beta/3}$，故 $n\ge1$ 可直接求和。$G\ge1$ 的和以 $1+B$ 固定幂支付。对 $n=0$，取
$$
        \lambda=\frac{1}{1-\delta_++2\beta/3}=\frac{6}{9-2\beta}.
$$
$R^{-\lambda}<G\le1$ 仍用次行，付 $R^{\lambda\beta/3}$。$G\le R^{-\lambda}$ 用首行，付 $R^{1/2-\lambda(1-\delta_+)/2}$。两者相等，均为 $R^{\ell_0}$。这证明 (1)。普通能量图版先在两槽按较大的能带 $L$ 取 $A=B=L\le R^{1/2}$，再对更高带用转移平方稿的粗图上盖，任意提高两端图阶即可。

## 保持固定倾角

按[全类空稿 (3)](../light/spacelike.md#穿过零面的磁窗)，一枚横穿 $u=0$ 的时空磁窗在法向宽度 $r$ 的片上，对 $E\le L$ 输入有 $C(1+L)^m r^{1-\delta_+/2}$ 输出范数。其输出可在 $a\asymp A', b\asymp B'$ 带上再乘任意固定幂的 $(1+r A')(1+B')$，与原带相隔时只付固定阶多项式。先取一枚磁窗 $D$。原两槽截至 $E\le R^\epsilon$，选固定
$$
        1<t<\min(2d_*,2),\qquad
        A=R^t,\qquad B=R^{2\epsilon},\qquad
                   t+2\epsilon<\min(2d_*,2).
$$
于是 $AB\ll K^2$ 且 $AB\le R^{2-\tau}$，某个 $\tau>0$。对 $r\ge1/R$ 的所有片，磁窗作用后均可截到 $P$，在任意固定能量图中差任意逆幂，因 $rA\ge R^{t-1}$ 且 $B/R^\epsilon=R^\epsilon$。这里采用全类空稿[主频带](../light/spacelike.md#主频带)的带差分部，所取逆幂次数可在 $\epsilon$ 之后选。

离开 $u=0$ 的紧区按全类空稿的有限分割。靠近 $u=0$ 时，横距 $|y-z|$ 一致离零。先分横向支撑使其符号固定，在每一侧取一个**固定**的 $s$，使 $s(y-z)$ 与 $u$ 同号且 $|s(y-z)|>2\sup|v|+1$。再取 $r_0$ 充分小，则对 $0<|u|\le r_0$，$v-s(y-z)+s^2u/2$ 与 $u$ 异号。以上可按紧支撑积的有限个矩形作统一选择。因此在 $1/R\lesssim |u|\le r_0$ 各二幂段上只须使用有限枚倾角，适用[转移平方 (3)](invariant.md)，且有任意幂的误差。

每个非中心片以 (1) 换到所需符号，再同号倾转至有侧精确交换的位置。按该片的输出上盖和 $K\ge\sqrt A$，付
$$
               C R^{m_1\epsilon}
                      r^{1-\delta_+/2}\,K^{-1}R^{\beta+\ell_n+\eta}.
$$
与原点相距固定时取 $r=1$。所有这些片可以求和。中心 $|u|\lesssim 1/R$ 一片直接用[转移平方 (4)](invariant.md)，付
$$
          C R^{m_1\epsilon} K^{-1}
                    R^{1+\delta_++\eta}R^{-1+\delta_+/2}.
$$
因 $3\delta_+/2<\beta$，仍更小。先以 $\eta/2$ 替换上面各式中的 $\eta$，再取 $\epsilon$ 足够小。原槽超出 $E\le R^\epsilon$ 时对整枚未分割的交换子用粗图上盖，提高最终两端图阶。故得 (2)。多枚磁窗按乘积法则处理，因每一枚固定时空窗及其伴随都将光滑槽送到光滑槽且只付有限阶图。

最后逐点平移 (2)，用[转移平方 (2)](invariant.md)代入真空波，横频尾在固定负图是任意逆幂。$f_0$ 的各横切片支撑及所需固定阶半范数有共同上盖，故直接积分得 (3)。

**范围**　这里只是有限磁乘积上的交换子和真空差的估计。$C_{R,K}$ 的普通内部范数仍可能按 $R^{\delta_+}$ 增长，尚未得到作为局域场的极限，亦未消去换成 $R^2\Lambda^2 j_R/2$ 时的全部误差。

## 用有限区间估计去掉零阶损耗

再采用[有限区间磁探测器 (1)](clip.md)，则 (1)–(3) 及其全部推论可统一取
$$
                   \boxed{\qquad\ell_n=0,\qquad n\ge0 .\qquad}      \tag{6}
$$
这给纵向零阶点窗和 $K\ge R^d,\ d>\beta$ 时的严格幂类空交换。

只需在 (5) 次行的证明中，对 $R^{-2}\le G\le1$ 用有限区间版本。横窗支撑长 $O(R)$，所以近区的模方积分只付 $C(1+B/G)(1+\log R)^\beta$，另有 $R^{2\eta}$ 来自近区宽度。远区仍直接用原磁窗交换子和 $T(x)^*P=0$。原来的 $(1+B/G)^{2\beta/3}$ 在此处可保留，因 $2\beta/3<1$ 而小于 $1+B/G$，积分中的支撑长度 $O(R)$ 以足够多阶逆幂支付。由此 (5) 次行在该段将 $G^{-1/2-\beta/3}$ 换成 $G^{-1/2}(1+\log R)^{\beta/2}$。乘 (4) 后 $G$ 的幂相消，只剩 $O(1+\log R)$ 个段。$G<R^{-2}$ 用 (5) 首行，余因子至多 $C R^{1/2} R^{-(1-\delta_+)}=C R^{-1/2+\delta_+}$。把有限次对数并入任意小正幂即得 (6)。大于一的 $G$ 沿用原估计。

同理 t16x [高类空差 (1)](../../20261211-ising-kac-fold/mirror/gap.md)在原核及 $K=cR$ 时也可将 $-1/20+\eta$ 换为 $\beta-1+\eta$。其近区同样只需 $O(R)$ 长度，余下取相同的极小频率分界。
