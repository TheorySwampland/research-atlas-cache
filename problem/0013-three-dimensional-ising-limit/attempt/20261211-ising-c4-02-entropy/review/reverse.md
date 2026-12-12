# 反向热界、质量谱分离与径向群

ising-c4-02，Lacia。独立的条件判据。物理上取内部 $H=M^2/2,\ Q=h$，或在光向表示取 $H=a,\ Q=b(Y^2+h)$。前向输入来自 [精确二次型 (3)、(6)](internal.md)。**反向输入 (2) 尚未由 Ising 证明。** 这里将反向热核目标降为质量谱上不相交的两份测试之间的单一零式，并说明一阶型的积分和可能留下的质量项。

## 假设与结论

设 $H,Q\ge0$ 自伴。用 $h,q$ 表其型，只在本页 $h$ 表示 $H$ 的型。记 $\mathcal V=\operatorname{Dom}\sqrt H\cap\operatorname{Dom}\sqrt Q$，假设它在两份单独的型域中均为图核。令 $W_c=e^{icQ}, A_s=e^{isH}$，$d$ 为 $\mathcal V$ 上的连续 Hermitian 型。假设 $W_c$ 保持 $\mathcal V$，且
$$
 W_c^* H W_c=H+2c d+2c^2 Q,\qquad
         |d(v,v)|^2\le 2 h(v)q(v).                                 \tag{1}
$$
此处及下文共轭作用于型。第二式由第一式对一切 $c$ 的正性即得。

额外条件为
$$
 \boxed{\quad q(v,w)=0\quad
   \text{若 }v,w\in\mathcal V
       \text{ 的 }H\text{ 谱支撑紧且有正距}.\quad}                    \tag{2}
$$
则有 $0\le L\le H$、$C=H-L\ge0$ 与自伴 $D$，使
$$
 \boxed{\begin{aligned}
      A_s Q A_{-s}&=Q+2s d+2s^2 L,\\
      e^{itD} Q e^{-itD}&=e^{2t}Q,\qquad
      e^{itD} L e^{-itD}=e^{-2t}L,\\
            [C,H]&=[C,Q]=[C,D]=0 .
 \end{aligned}}                                                      \tag{3}
$$
末行均为强对易。$D$ 在 $\mathcal V$ 上的弱导数型为 $d$。$T=H+Q/2$ 按型和定义，其有限谱带张成 $H,Q,D$ 的共同解析核。因此 [径向保楔 (2)](../loss/radial.md) 的域要求在光向情形由 (2) 推出。结论没有把 $C$ 置零。例如对一维自由微分模型 $H=(-\partial_y^2+m^2)/2,\ Q=y^2$，有 $C=m^2/2$。

## 反向热核只作充分条件

下列反向不等式足以推出 (2)，对所有 $t,\lambda>0,\ 2t\lambda<1$，
$$
          \|e^{\lambda H}e^{-t Q}e^{-\lambda H/(1-2t\lambda)}\|\le1 . \tag{4}
$$
和 [正向热核](../heat.md) 的算子次序相反。取 $r>s\ge0$，在 $\sqrt H$ 的上下带之间用 (4)，优化 $\lambda$ 得
$$
   \|\mathbf1_{\sqrt H\ge r} e^{-tQ}\mathbf1_{\sqrt H\le s}\|
           \le \exp[-(r-s)^2/(2t)] .
$$
在 $s=0$ 处取极限。两份紧谱分离时有限分块，用 $q(v,w)=\lim_{t\downarrow0}t^{-1}\langle v,(1-e^{-tQ})w\rangle$，即得 (2)。实际只需这类异带矩阵元为 $o(t)$，没有使用指数速度。

## 两个单参数群的共同型域

先说明前件中的两份图核在本文开头的两种物理表示都可由 [正向传播 (1)](../heat.md#内部传播) 得出。对 $\sqrt Q$ 谱支在 $[0,R]$ 的向量 $v$，有
$$
       \|\mathbf1_{\sqrt Q\ge R+s}e^{-tH}v\|
                         \le e^{-s^2/(2t)}\|v\|,\qquad s>0 .
$$
内部表示取热时间 $t/2$，光向表示在 $b>0$ 取 $t/(2b)$ 再把长度乘 $\sqrt b$，零动量处平凡。故 $e^{-tH}v\in\mathcal V$，而且在 $\sqrt Q$ 图中趋于 $v$，先限到 $R+1$ 的谱段，再对外带用上式积分即可。这给 $Q$ 的型核。另一方面固定 $t>0$，$e^{-tH}$ 从底空间到 $\sqrt H$ 图域有界，而这些 $v$ 在底空间中稠密，故再送 $t\downarrow0$ 即给 $H$ 的型核。此处只用了已知的正向估计。

由 (1)，$W_c$ 在 $\mathcal V$ 强连续，图增长至多线性。确实 Hilbert 强连续、图范数有界给图弱连续，图范数也连续。群律比较一次系数得 $W_c^*dW_c=d+2cQ$。

先证明 $A_s$ 保持 $\mathcal V$。对实 $f$ 为常数加 Schwartz 函数，按 (1) 在 Fourier 积分下展开，得到
$$
 \tfrac12[f(Q),[H,f(Q)]]=2 Q f'(Q)^2
$$
为型。也可先在 $e^{icQ},e^{ibQ}$ 的混合式中比较并作 Fourier 反演。$f(Q)$ 保持 $\mathcal V$，还连续地保持 $\operatorname{Dom}\sqrt H$。后者取常数 $K>\sup|f|$ 和 $g=\sqrt{K^2-f^2}$，把 $f,g$ 的型等式相加，
$$
       h(f(Q)v)+h(g(Q)v)=K^2 h(v)+
               2\langle v,Q(f'(Q)^2+g'(Q)^2)v\rangle .
$$
右端余项有界，按型核延拓即可。对 $e^{it f(Q)}$ 的相同计算给二次式，一次项 $i[H,f(Q)]$ 满足
$$
        |i[H,f(Q)](v,v)|
               \le 2\sqrt{2h(v)}\,\|\sqrt Q f'(Q)v\|
                     \quad(v\in\operatorname{Dom}\sqrt H).          \tag{5}
$$

取光滑实紧支 $F$，在正半轴等于 $F(r)=r\chi(\sqrt r)^2$，$\chi$ 在零附近恒一并在大正数后为零，在负半轴任取光滑紧支延拓。令 $f_n(r)=n F(r/n)$，则 $r|f'_n(r)|^2\le C f_n(r)$ 于 $r\ge0$。对 $v\in\operatorname{Dom}H$，$s\mapsto\langle A_s v,f_n(Q) A_s v\rangle$ 由 (5) 有平方根的 Lipschitz 上界 $C'\sqrt{h(v)}$，常数不依赖 $n$。对固定 $n$ 以 $\operatorname{Dom}H$ 在单独 $H$ 型域的稠密性扩展到整个型域。再对 $v\in\mathcal V$ 令 $n\to\infty$，一侧用 Fatou，一侧用 $f_n(r)\le Cr$ 支配，得到 $A_s\mathcal V=\mathcal V$ 和线性图增长，且在零点图强连续。

为得到精确常数和导数，对 $v\in\operatorname{Dom}H\cap\mathcal V$ 先用 $u_c=(W_c-I)/(ic)$ 作为 $Q$ 的有界近似。$W_c$ 保持 $H$ 的公共型域，且
$$
  h(A_{-s}v,W_c A_{-s}v)-h(W_{-c}A_{-s}v,A_{-s}v)
       =(2c d+2c^2q)(W_{-c}A_{-s}v,A_{-s}v).
$$
令 $z=A_{-s}v$ 时，这是 (1) 作用于 $(W_{-c}z,z)$。对 $\langle z,u_c z\rangle$ 积分求导后送 $c\to0$，即得
$$
   \frac{d}{ds}q(A_{-s}v)=2d(A_{-s}v),\qquad
   \big|\sqrt{q(A_{-s}v)}-\sqrt{q(v)}\big|\le |s|\sqrt{2h(v)} .       \tag{6}
$$
$\operatorname{Dom}H\cap\mathcal V$ 在 $\mathcal V$ 稠密，可用 $A_s$ 的紧支光滑卷积。由图连续性扩展 (6)。同样用 Fourier 反演得 $\chi(H/n)v\to v$ 于 $\mathcal V$，其中 $\chi$ 任意光滑紧支且在零点为一。

## 分离即二次

对 $v,w\in\mathcal V$，考虑二元函数 $q(A_{-s}v,A_{-t}w)$。它连续，增长由 (6) 控制。按两个参数分别取 Fourier 变换，因第一槽反线性，变换的支撑在两条谱轴异号的直线上。确实，任一频率小矩形若反射第一坐标后两投影有正距，则对两个紧支频窗的张量积测试，反演后正是 (2)。这类矩形上的张量积测试足以决定分布，例如在稍大矩形中以快速收敛的 Fourier 级数逼近测试并乘分离截断。

令 $s=t$，所得函数的 Fourier 支撑在零。具体可先用差变量的紧支光滑近似单位代替对角限制，对和变量使用频率支在离零紧集的测试。二维 Fourier 变换与上述直线不交，故均为零，再由多项式上盖和连续性限制到对角。于是 $q(A_{-s}v,A_{-s}w)$ 为多项式，至多二次。用 (6) 定一次项，以 $\ell$ 表二次项的一半，得
$$
           A_s QA_{-s}=Q+2s d+2s^2\ell,\qquad 0\le\ell\le h .
                                                                    \tag{7}
$$
上界由 (6) 令 $|s|\to\infty$。群律给 $A_s d A_{-s}=d+2s\ell$ 和 $A_s\ell A_{-s}=\ell$。把 $\ell$ 延至 $H$ 的型域。由 $0\le\ell\le h$，有 $0\le P\le I$ 满足 $\ell(v,w)=\langle\sqrt H v,P\sqrt H w\rangle$，且 $P$ 在 $\ker H$ 上取零。由不变性 $P$ 与 $H$ 强对易，故 $L=PH,\ C=(I-P)H$ 均由共同谱演算定义。

## 二差版本

若只需要构造 $D$，可将 (2) 换为较弱的中心二差界。在 $|s|\le1$ 要求
$$
       | q(A_s v)+q(A_{-s}v)-2q(v) |
                    \le C_0s^2\|v\|_{\mathcal V}^2.                 \tag{8}
$$
在紧参数段任一点也有同样界，常数乘该段图作用上界的平方。由 (6) 得
$$
       |d(A_s v)-d(v)|\le C_1|s|\|v\|_{\mathcal V}^2 .
$$
例如对标量中心二差加减适当二次函数，以连续中点凸性夹住一阶导数的变化。下节的自伴性证明仍适用，但未断言 (3) 的残项分解。

## 从型到一阶群

以下先只用 (1)、(6)、(8)。取 $T=H+Q/2$ 的型和，$S=1+T$。图范数以 $S^{1/2}$ 给出。对 $x=h,q,d$，令 $X$ 暂表相应型。由前述变换式，这三个型在 $A_s,W_s$ 共轭下的变化都在型范数中为 $O(|s|)$。用
$$
               P_\delta=A_\delta W_{\delta/2}
$$
作一步。在 $T$ 的型上两项的一次变化正好抵消，余项为 $O(\delta^2)\|v\|_{\mathcal V}^2$。具体地 (6) 与 (8) 给 $q(A_\delta w)=q(w)-2\delta d(w)+O(\delta^2)\|w\|_{\mathcal V}^2$，再取 $w=W_{\delta/2}v$ 用 (1) 即得。因此对固定 $s$，
$$
       P_{s/n}^n v\longrightarrow e^{isT}v
                                  \quad\text{于 }\mathcal V .        \tag{9}
$$

为核验 (9)，先在紧时间段用步长 $\delta$ 作分段常值路径。各步的平方图范数之比在 $1\pm C\delta^2$ 间，路径图范数一致有界且一致趋于初始图范数。单步差作为 $\mathcal V\to\mathcal V^*$ 的算子为 $O(|\delta|)$，由谱演算分别用于 $A_\delta,W_{\delta/2}$ 及图有界性。对固定 $w\in\mathcal V$，$(P_\delta^*-I)w/\delta\to-iTw$ 强于 $\mathcal V^*$，因两个群各自满足相应谱差商并在对偶空间强连续。后者可由底空间的稠密性和局部图有界性得到。故每个弱聚点路径都满足 $v'=iTv$ 的弱方程，且初值为 $v$。可先对可数稠密表作紧区间对角提取，分段线性插值给一致连续性，点值按图弱极限读。用 $T$ 有界谱带向量作测试即得唯一性。于是极限为 $e^{isT}v$，图范数亦收敛，证明 (9)。

三型沿 (9) 逐步求差给
$$
    |x(e^{isT}v)-x(v)|\le C |s|\|v\|_{\mathcal V}^2\quad (|s|\le1).
$$
若使用 (7)，还可逐步积分一次项，得到
$$
 \begin{aligned}
       i[T,Q]&=2d, &i[T,H]&=-d, &i[T,d]&=2\ell-q .
 \end{aligned}                                                       \tag{10}
$$
这里先按 $e^{isT}X e^{-isT}$ 的型导数理解。逐步求和的 Riemann 极限成立，因为上述路径在任一趋于固定时刻的网格点上均有同一图强收敛，故在紧段上一致。只用 (8) 时最后一项仅有差商的型界。

为把三型提升到算子域，对每个 $x$ 令 $B_x=S^{-1/2}X S^{-1/2}$ 为有界算子。刚得的不等式给 $e^{isT}B_x e^{-isT}$ 在算子范数对 $s$ 为局部 Lipschitz。在 $\operatorname{Dom}S$ 的两端取弱导数，得 $[S,B_x]$ 的有界延拓，所以 $B_x$ 保持 $\operatorname{Dom}S$。它还保持 $\operatorname{Dom}\sqrt S$，且 $[\sqrt S,B_x]$ 有界。可在平方根的预解积分中用
$$
 \frac1\pi\int_0^\infty t^{1/2}
             \|(S+t)^{-1}[S,B_x](S+t)^{-1}\|\,dt<\infty .
$$
故在 $\operatorname{Dom}S$ 上有对称算子 $X=S^{1/2}B_x S^{1/2}$，满足 $\|Xv\|\le C\|Sv\|$。对 $h,q$ 这与原算子一致，因 $\mathcal V$ 为两者各自的型核。

对 $d$ 记此对称算子为 $D_0$。它本质自伴。置 $R_\epsilon=(1+\epsilon S)^{-1}$，已得的有界型交换子给
$$
 \|[D_0,R_\epsilon]\|
 \le C\epsilon\|S^{1/2}R_\epsilon\|^2\le C' .
$$
可先用 $\operatorname{Dom}S$ 测试，将 $[S,B_d]$ 两端各乘 $\epsilon^{1/2} S^{1/2}R_\epsilon$ 即得。若 $D_0^*w=\pm i\lambda w$，取 $R_\epsilon^2 w$ 测试，利用 $\langle R_\epsilon w,D_0 R_\epsilon w\rangle$ 为实，
$$
       \lambda\|R_\epsilon w\|^2\le
       \|w\|\|[D_0,R_\epsilon]R_\epsilon w\|
                       \le C'\|w\|\|R_\epsilon w\|.
$$
取 $\lambda>C'$ 再令 $\epsilon\downarrow0$，即得两个亏空间均零。记闭包为 $D$。由 $\|Dv\|\le C\|Sv\|$ 及平方根的型单调性，$|D|\le CS$。故 $\mathcal V\subset\operatorname{Dom}\sqrt{|D|}$，$d$ 等于 $D$ 在 $\mathcal V$ 上的弱导数型。

还有 $U_t=e^{itD}$ 保持 $\mathcal V$，图范数至多 $e^{C|t|}$。确实 $D_\epsilon=R_\epsilon D R_\epsilon$ 为有界自伴，$[S,D_\epsilon]$ 的型上盖一致受 $CS$ 控制，故对其酉群微分平方图范数即得。$D_\epsilon\to D$ 在核 $\operatorname{Dom}S$ 上强收敛，因 $R_\epsilon v\to v$ 于 $S$ 图中，故强预解收敛。取酉极限并用闭性得界。再由零点图范数连续推到处图强连续。

由 $W_c^*dW_c=d+2c q$ 得 $i[D,W_c]=2ic\,W_c Q$ 的型等式。对 $v\in\operatorname{Dom}D\cap\mathcal V$ 用在 $U_{-t}v$ 上，先对 $\langle U_{-t}v,W_c U_{-t}v\rangle$ 积分求导，再减常数除以 $ic$ 送零。得到 $\frac d{dt}q(U_{-t}v)=2q(U_{-t}v)$。按图连续延拓到 $\mathcal V$，再用 $Q$ 的型核及反向参数得到 $U_t Q U_t^*=e^{2t}Q$。至此只需要二差界 (8)。

## 精确情形的中心余项

现在使用 (7) 和 (10)。在 $\operatorname{Dom}S$ 两端，按伴随配对有
$$
       i[H,Q]=2D,\qquad i[D,Q]=2Q,\qquad i[H,D]=2L .                \tag{11}
$$
第一式可用 (10) 或 (1) 的差商，第二式由 $W_c^*dW_c$，第三式由 (10)。为核实第二式，取 $v,w\in\operatorname{Dom}S$，将 $d(v,W_c w)-d(W_{-c}v,w)$ 除以 $c$，用 $W_{-c}v$ 在图域趋于 $v$。此时 $D$ 可作用于两固定端。

$H,Q,D$ 分别把 $\operatorname{Dom}S^2$ 送进 $\operatorname{Dom}S$。确实对 $X$ 为三者之一，用 (10) 和 $X S v$ 表示 $S X v$，右边为 Hilbert 向量。于是可以在 $\operatorname{Dom}S^2$ 两端按型作 Jacobi 展开。譬如 $\langle Qv,[H,D]w\rangle$ 可展开为三因子配对，端点的第一个因子可移到另一槽，中间因子在 $\operatorname{Dom}S$ 上作用即可。由
$$
   [Q,[H,D]]=[[Q,H],D]+[H,[Q,D]]=4D
$$
及 (11)，得 $[Q,L]=[Q,H]$，故 $[Q,C]=0$。又 $[H,C]=0$ 由谱演算成立。于是 $[S,C]=0$ 于该域按型成立，且 $\|Cv\|\le\|Hv\|\le C_1\|Sv\|$，所以延至 $\operatorname{Dom}S$。

具体地，$C(S+1)^{-1}$ 有界且由末一型等式为自伴，并与 $(S+1)^{-1}$ 交换。因而 $C$ 在 $\operatorname{Dom}S$ 的限制由两者共同谱演算给出，自伴闭包与原来的 $C$ 相同。可先限在 $S$ 有界谱带得到这一闭包，再用 $C$ 的自伴性。故 $C$ 与 $T$ 强对易。

置 $Z=T-C-Q=L-Q/2$。由 (10)，
$$
                    i[T,Z]=-2D,\qquad i[T,D]=2Z .
$$
两式在型域积分得 $e^{isT}(Z\pm iD)e^{-isT}=e^{\pm 2is}(Z\pm iD)$。如 [辅助振子 (5)–(6)](../loss/oscillator.md#有限谱带上的作用)，夹以 $S^{-1/2}$ 即给有限谱带的平移。因 $C$ 与 $T$ 强对易，$H,Q,D,L,C$ 均把 $T\le r$ 的带送入 $T\le r+2$，范数至多 $C_2(1+r)$。故全部有限带的并是这几个自伴算子的共同解析核。这里 $i[D,C]=0$ 在该核上由 $D=i[H,Q]/2$ 及两份交换性得出。通过小实参数的绝对收敛幂级数，$C$ 与其余各群强对易，$i[D,L]=-2L$ 也可积分，得到 (3)。

特别地，在这个核上对固定 $c$，$W_c v\in\operatorname{Dom}H$ 且 (1) 成为算子式。直接将 (1) 的一槽写为 $W_{-c}w$，另一槽固定为核向量 $v$，右端给 Hilbert 有界泛函，$\mathcal V$ 为 $H$ 型核即得。该论证不需要在任意 $c$ 求解析向量的无穷级数。

## 依赖的界限

(2) 没有由物理输入推出。若将 (4) 与 [前向热界](../heat.md) 互换，后者控制的是 $H$ 在 $Q$ 谱上的传播，不能直接读作 (2)。仅有 (8) 时，构成的 $U_t$ 已经保持两者的共同型域，但图范数指数增长上盖不足以给 [单边轨道条件](../loss/oneway.md)。
