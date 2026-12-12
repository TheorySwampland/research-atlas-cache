# 固定法向壳上的反向零旋转

Lacia，`ising-02`。模型为三维最近邻、单位耦合、精确临界、零场、无限体积自由态。用 08 [五分之六阶法向壳 (1)](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md)、[法向局域性 (3)–(5)](../../20261211-ising-c4-08-even-spectrum/normal/local.md)、[二次旋转 (2)–(4)](../../20261211-ising-c4-08-even-spectrum/normal/boost.md)、07 [反向零旋转 (4)–(6)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md)、本端[分离稿 (7)–(13a)](../audit/disjoint.md)、[移权步骤](../audit/mixed.md#带权的旋转导数)及共同候选上游。在这些输入成立的伸缩不变概率或有限中心窗的增广网上工作，取原点推进 Gaussian 测试 $x$。允许核乘固定实指数、固定次数的 Poincaré 导数及有限线性组合。沿用 $2du\,dv-dy^2$、平移生成元 $a,b,-k$、反向零旋转 $N$ 和光面荷 $H_f$，$N$ 与 $a$ 强对易。

## 结论

取 $P_A=\mathbf1_{\{A\le a\le2A\}}$，$A\ge1$，另允许一次取 $P_1=\mathbf1_{\{0\le a\le 2\}}$。对固定 $f\in C_c^\infty(\mathbb R)$，整数 $m\ge2$，
$$
       \boxed{\qquad
         P_A H_f x\in\operatorname{Dom}N,\qquad
          \|N P_A H_f x\|\le C_{m,f,x} A^{1/6+1/(12m)} .
                    \qquad}                                        \tag{1}
$$
特别 $(1+a)^{-\beta}N H_f x$ 在任意 $\beta>1/6$ 时有普通向量代表，改进本端[带权旋转稿 (1)](../audit/mixed.md)中固定紧剖面的 $\beta>1/4$。没有给出 $\beta=1/6$ 的图端点。证明不对局部流逼近的普通误差直接求 $N$ 导数。先固定输出法向壳，再让局部流宽度逐次减半。高次旋转中所有法向导数可移到该壳及原测试，只有纵向高次幂仍需支付变动的宽度。

## 固定壳与变动纵窗

取实紧支 Gevrey 窗 $\lambda$，积分一，支撑于 $(-1,1)$，阶数严格在一与二之间。$\lambda_\delta(u)=\delta^{-1}\lambda(u/\delta)$。取实光滑紧窗 $\zeta$，在零附近恒一。先设 $0<\delta\le1/A$，$L=\delta^{-1}$，置
$$
      F_\delta(f)=\int\lambda_\delta(u)\zeta(v/L) f(y)
                               T_{vv}(u,v,y)\,du\,dv\,dy,\qquad
      W_A=(1+b+a/A)^{-1}.
$$
下文只需 $\delta$ 小于某一固定正数，可以从 $\delta=c_*/A$ 开始。由本端[局部流 (13)](../audit/disjoint.md#局部流的交换)及 08 [移回原点测试 (5)](../../20261211-ising-c4-08-even-spectrum/normal/local.md#小尺度的局部流)，
$$
 \begin{aligned}
    \|F_\delta(f)x-\widehat\lambda(\delta a)H_fx\|&\le C_{x,f}\delta,\\
    \|P_A F_\delta(f)x\|&\le C_{x,f}A^{-5/6},\\
    \|P_A(F_\delta(f)-F_{\delta/2}(f))x\|
                     &\le C_{x,f}A^{-5/6}(A\delta).
 \end{aligned}                                                       \tag{2}
$$
第一行不需消矩。具体 (13) 对积分一的核成立，内平移由 $\|b(e^{-iua}-1)x\|\le |u|\|ba x\|$ 去掉。原点和扩楔推进的替换按 08 所引步骤，在各个平移图以任意固定阶 Taylor 展开作回代，局部流的粗能量代价是固定的 $\delta$ 逆幂。其余两行用五分之六壳，末行还用 $\widehat\lambda$ 的 Lipschitz 界和 $\delta\le A^{-5/6}(A\delta)$。

关键的一致上盖为
$$
 \boxed{\quad
       \|W_A N^m P_A F_\delta(f)x\|
                  \le C_{m,f,x}\, A^{m-3/4}
                                  (A\delta)^{-(m-5/4)}
                    \qquad (m\ge2).
       \quad}                                                       \tag{3}
$$

## 高次微分项的分类

每个固定 $\delta$ 时先在群光滑域上计算。$i\operatorname{ad}_N$ 对紧流作微分，涂抹函数的作用为 $-(y\partial_u+v\partial_y)$，指标替换为 $v\mapsto y\mapsto u\mapsto0$，见 08 [二次旋转 (3)](../../20261211-ising-c4-08-even-spectrum/normal/boost.md#二次旋转的上盖)。逐次应用，除原测试本身的群导数外，所得项均形如
$$
      \int \partial_u^h\lambda_\delta\,\zeta(v/L)\,v^j
                                     g(y)T_{\alpha\beta}(u,v,y),
                  \qquad h+j+p\le m .                              \tag{4}
$$
这里 $g$ 是固定光滑紧剖面，指标级数 $p$ 是两个指标中每枚 $y$ 计一，每枚 $u$ 计二，故 $0\le p\le4$。导数落在已有 $y$ 因子上仍符合这个计数。没有 $v$ 导数落到纵窗。对紧流的每个 $u$ 导数用法向平移协变性移到输出或原测试。由 $P_A$ 截断只付 $C_m A^h$，另允许把原测试换成固定次数的平移及群导数。以下只估 $h=0$ 的基项。

两项单独处理。

* $p=j=0$，用 (2) 第二行得 $O(A^{-5/6})$。
* $p=1,j=0$，取有界原函数 $l'=g$，可用 07 [局部通量 (4)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md#两种截断)把该项换为带符号的 $K_{l,\delta}x$，普通误差 $O(1)$。说明这一步对任意 $g$ 的使用。该式中只用原函数的有界性和 $l'$ 的紧支撑，参见本端[有界原函数](../audit/mixed.md#有界原函数)与 08 [一次旋转 (4) 后](../../20261211-ising-c4-08-even-spectrum/normal/axis.md#小横窗上的一阶估计)。先令 $l$ 的大横截断趋于无穷，导数在二次范数收敛。远端真空误差为 $O((\delta L)^{-3/4})=O(1)$，推进替换仍用 (2) 首行的 Taylor 回代，$K_{l,\delta}$ 的 $b$ 图代价为 $O(\delta^{-1})$。去内平移有
$$
     K_{l,\delta}x=i a\,\widehat\lambda(\delta a)H_l x+O_{x,l}(1) .
$$
    由 08 [固定剖面壳 (4)](../../20261211-ising-c4-08-even-spectrum/normal/local.md#只付二阶横向导数)对导数紧支的有界剖面使用 $A^{-3/4}$，故总上盖为 $O(A^{1/4})$。此项复原 $A^h$ 后至多 $O(A^{m-3/4})$。

## 把固定壳送到真空槽

剩下 $p+j\ge1$ 且 $(p,j)\ne(1,0)$。按 08 二次旋转稿的分片方法，在纵向用宽 $O(\delta)$ 的阶跃分为两半。每一份 (4) 的基项作用于 $x$，可换成有限份
$$
                 B_\delta u_\pm+O_K(\delta^K),                      \tag{5}
$$
其中 $u_\pm$ 为相应半片真空波，$B_\delta$ 为分离稿 (13a) 的有界代表。这里 $K$ 可任意固定。更明确地，扩楔测试与原点测试的变换可另带非负次的 $\delta$ 幂和固定次数的测试导数。因为每个固定 $m$ 下 (4) 是固定有限次幂的紧流，支在 $|v|\le C/\delta$，粗能量界只付固定的 $\delta$ 逆幂。按 08 [局域性 (5) 的 Taylor 展开](../../20261211-ising-c4-08-even-spectrum/normal/local.md#小尺度的局部流)先取充分高阶回代。正半片与相应对楔代表交换，负半片按[分离稿 (8)、(13a)](../audit/disjoint.md#局部流的交换)截去推进的远尾后再交换。$v^j$ 及指标改变不影响支撑论证。

$B_\delta$ 对 $a,b$ 的任意固定阶混合交换子有一致算子上盖。原局域测试平移光滑，穿过推进只付固定指数，虚移的 Gaussian 也支付相同的因子。对楔代表用模反射的几何作用，见[带权旋转稿](../audit/mixed.md#带权的旋转导数)。所以对任意固定整数 $K\ge1$，
$$
      \|W_A P_A B_\delta u_\pm\|
         \le C_K\|(1+b)^{-1}(1+a/A)^{-K}u_\pm\| .                   \tag{6}
$$
确实在有限平移谱上把 $(1+b)(1+a/A)^K$ 放在 $B_\delta$ 右侧，逐项交换至左侧。一次 $b$ 由 $W_A$ 支付，各次 $a/A$ 在 $P_A$ 上有界，交换子项一致有界。再由有界延拓解除截断。这里并未把锐 $P_A$ 直接移过局域算子。

真空极化权至多 $C a^{p/2} b^{2-p/2}$，因为每个 $v,y,u$ 指标分别至多付 $b,\sqrt{ab},a$。可从 08 [三类质量波](../../20261211-ising-c4-08-even-spectrum/parabola.md#三类独立的质量波)的静止横投影读出，例如 $M$ 乘横向轴投影的长度为 $\sqrt{M^2+k^2}$，而 $M$ 乘零向投影长度分别为 $b,a$。纵窗 $v^j\zeta(v/L)$ 乘任一半片的变换模至多 $C_j\min(L^{j+1},b^{-j-1})$。前者用一次范数，后者用 $j+1$ 次分部，阶跃导数只在 $v=O(\delta)$，该段由 $v^j$ 的幂抵消。横窗保留 $|\widehat g(k)|$，法向窗只用统一上盖。

用真空质量测度的 $dM$ 上盖，按 $db\,dk\,dM/b$ 积分。取 $K$ 充分大，由 $M=\sqrt{b A}\,r$ 和 $a=(M^2+k^2)/(2b)$，(6) 右端平方至多
$$
   C A^{p+1/2}\int_0^\infty
       \frac{b^{4-p}}{\sqrt b\,(1+b)^2}
                      \min(L^{2j+2},b^{-2j-2})\,db .
$$
在 $1/L,1$ 处分开即得普通范数上盖
$$
               C A^{p/2+1/4}\,
                         L^{\max(0,j-5/4+p/2)} .                    \tag{7}
$$
无对数，因为幂次不遇临界的 $-1$。大端可积性用到已经单独处理的两项。

把 $A^h$ 复原。若 $j-5/4+p/2>0$，(7) 变成
$C A^{h+j+p-1}(A\delta)^{-(j-5/4+p/2)}$，而 $h+j+p\le m$。若该指数为负，则 $j+p/2\ge1$ 给 $h+p/2+1/4\le m-3/4$。故所有项满足 (3)。此处保留 $5/4$，因为它严格大于一，下一步才有可和增益。

## 对宽度差插值

令 $\delta_j=c_* 2^{-j}/A$。置 $w_0=P_A F_{\delta_0}(f)x$，$w_j=P_A(F_{\delta_j}(f)-F_{\delta_{j-1}}(f))x$，$j\ge1$。由 (2)–(3)，
$$
       \|w_j\|\le C A^{-5/6}2^{-j},\qquad
        \|W_A N^m w_j\|\le
                  C_m A^{m-3/4}2^{j(m-5/4)} .                      \tag{8}
$$
在 $|s|\le C_m/\sqrt A$ 时，$\|W_A e^{isN}z\|\le C'_m\|W_A z\|$。确实 $a$ 不变，$b$ 换成 $b\pm sk+s^2a/2$，$k^2\le2ab$ 给 $1+b+a/A$ 在两个方向均可比。用 $0,t,\ldots,(m-1)t$ 的插值差商取 $e^{isN}w_j$ 在零点的一阶导数。余项用第 $m$ 阶导数的积分式，得
$$
       \|W_A Nw_j\|\le C_m\big(t^{-1}\|w_j\|
                                  +t^{m-1}\|W_A N^m w_j\|\big)
                         \qquad(0<t\le A^{-1/2}).
$$
取 $t=A^{-1-1/(12m)}2^{-j(1-1/(4m))}$，得到
$$
          \|W_A N w_j\|
               \le C_m A^{1/6+1/(12m)}2^{-j/(4m)} .                \tag{9}
$$
每枚 $w_j$ 所需的 $N$ 域由固定紧流的群光滑性及 $P_A$ 与 $N$ 的强对易保证。由 (2) 的普通收敛，$\sum_j w_j=P_A H_f x$。按 (9) 求和，用群光滑测试先按分布识别 $W_A N P_A H_f x$，得 (1) 的带权版。

## 解除纵向权

上述带权版也用于 $(1+b)x$，仍为同一类测试。在 $P_A$ 上，$(1+b)^{-1}\le3W_A$。因 $b$ 与 $H_f$ 对易且 $[N,b]=ik$，按本端[带权反向旋转末段](../audit/mixed.md#去掉纵向权)得到
$$
          \|N P_A H_f x\|\le C A^{1/6+1/(12m)}
                                   +\|k H_f x\| .
$$
可在光滑群核上把 $(1+b)^{-1}$ 先乘测试，交换 $N$ 仅多 $k(1+b)^{-2}$，$P_A$ 与 $N$ 强对易。$k H_f x=H_f kx-i H_{f'}x$ 普通。由 $N$ 的算子核判据得到 (1) 的真实定义域。最后固定 $\beta>1/6$，取 $m$ 大至 $1/6+1/(12m)<\beta$，对二幂壳平方求和即得开头所述结论。

**范围。** (1) 以五分之六壳的统一版本及局部流替换为候选输入。$m$ 任取固定值，未跟踪 $C_m$ 随阶数的增长，也没有在原点推进 Gaussian 族以外宣称同一常数。
