# 一次固定延迟和一次幂尾延迟

沿用[逐层预测](center.md)及其完整前件，把该稿的负谱条件再压成**一个有号标量**。末节给只需原格两层相关的有限截断。这里和该稿一样，仍缺跨格距排除。

## 标量与换序

令 $p=(1-\gamma)/2\in(0,1/2)$，记 $D_{s,l}=A_{s,l}-A_{s,0}$，$c_l=l^{-1-p}$。$c_l$ 除以共同常数就是一份固定的延迟概率。取
$$
 \begin{aligned}
  B(n;\psi,\tau)=\sum_{s,l\ge1}s^{-2-\gamma}c_l
        \sum_{j\in\mathbb Z} 2j\ E\big[
           E[D_{s,n}\mid\mathcal F_j]\,
           E[D_{s,l}\mid\mathcal F_j]\big],\qquad n\ge1 .
 \end{aligned}
$$
记 $b(n)=n^{-p}B(n;\psi,\tau)$。则 $b$ 有界，且
$$
 \boxed{\quad
   \mathrm C\Longleftrightarrow
     \quad\liminf_{n\to\infty} b(n)\ge0\quad\text{或}\quad
           \limsup_{n\to\infty} b(n)\le0
       \quad\text{对每个规定的 }\psi,\tau .
 \quad}                                                            \tag{1}
$$
每对 $\psi,\tau$ 可各选方向，测试集同[逐层稿 (1)](center.md)，$\tau$ 可以只用正整数。若 C 成立，实际 $b(n)\to0$。若 C 失败，则存在一枚固定窗，对除一至多可数集合 $E$ 之外的每个 $\tau>0$，
$$
       \liminf b(n)<0<\limsup b(n),\qquad
                    \sum_{t\in E}\frac{t}{1+t^2}<\infty .          \tag{2}
$$
还可让 $\psi$ 为任意预定小面盘内部的非负窗。下文给出随机选一枚这种窗和一个层距参数即几乎必然见到 (2) 的含义。

## 绝对求和和实际极限

移回零层的 $D_{s,l}$ 的第 $j$ 层预测写为
$$
      U_{s,l,j}=(T^{|l-j|}-T^{|j|})A_s .
$$
有不依赖 $n,l,s$ 的界
$$
       \sum_j |j|\,\|U_{s,n,j}\|\,\|U_{s,l,j}\|
                         \le C_\tau \min(n,l)s .                    \tag{3}
$$
先设 $n\le l$。由[逐层稿 (2)](center.md)有 $\sum_j\|U_{s,l,j}\|^2\le C s$，对 $n$ 亦同。故 $|j|\le2n$ 内成立。在 $|j|>2n$，
$$
         |j|\|U_{s,n,j}\|\le Cn\min(1,s/|j|).
$$
逐谱点对 $q^{|j|-n}(1-q^n)(1-q^{a_s})$ 取上盖即可。对 $j$ 使用 Cauchy 不等式得 (3)。另一种次序交换 $n,l$。这给 $B$ 的绝对收敛，按[逐层稿 (3)](center.md)展开，得
$$
         B(n;\psi,\tau)=\sum_{l\ge1}c_l
              [(n+l)H(|n-l|)-nH(n)-lH(l)].                        \tag{4}
$$
公式允许零层，因该稿的逐对反射等式对零层仍成立。

记 $a_X(u,\tau)$ 为[逐层稿 (5)](center.md)。对 $X$ 的实现列 $R\to\infty$，$n=\lfloor Re^u\rfloor$，有
$$
       b(n)\ \longrightarrow\
           (\mathcal B a_X(\cdot,\tau))(u),                        \tag{5}
$$
其中 $\mathcal B$ 就是[半轴稿 (2)](mellin.md)的 $B$ 算子。具体为
$$
 \mathcal B a(u)=\int_0^\infty
  \big[(1+t)|1-t|^{-\gamma}a(u+\log|1-t|)
           -a(u)-t^{2p}a(u+\log t)\big]\,t^{-1-p}dt .
$$
在 (4) 取 $t=l/n$ 即可。三处尾项可一致消去。$l\le n/2$ 时，由 $H(d)\le C(1+d)^{-\gamma}$ 及 $|H(d+1)-H(d)|\le C(1+d)^{-1-\gamma}$，中括号的绝对值至多 $C(l n^{-\gamma}+l^{1-\gamma})\le C l^{2p}$。$l\ge2n$ 时交换得 $C n^{2p}$。所以 $t<\epsilon$ 或 $t>1/\epsilon$ 的归一误差至多 $C\epsilon^p$。$|l-n|\le\epsilon n$ 按 $Cn(1+|l-n|)^{-\gamma}$ 估计，归一误差至多 $C(\epsilon^{1-\gamma}+n^{\gamma-1})$。剩下部分用局部一致收敛的 Riemann 和。这也证明了 $b$ 的有界性。

## 单向符号的刚性

对任意有界 Lipschitz 函数 $a$，若 $\mathcal B a$ 始终非负或始终非正，则 $\mathcal B a=0$。确实对固定非负紧支光滑窗 $\chi$、$\chi=1$ 于零点邻域，[半轴稿 (3)](mellin.md)给
$$
       \left|\int\chi(x/R)\mathcal B a(x)\,dx\right|
                                      \le C\|a\|_\infty/R .
$$
固定任意紧段即得结论。再由该稿 (5) 得 $a$ 恒定。这里不用预设半轴上的任何正定性。

所以若 (1) 的右边成立，(5) 对每个 $X$、所有 $u$ 给同一个方向，$a_X(\cdot,\tau)$ 恒定。应用[逐层稿 (6)–(7)](center.md)得 C。若 C 成立，全部 $a_X$ 恒定，故由 (5) 和紧性得 $b(n)\to0$。

若 C 失败，按 07 前件某个 $X$ 的伸缩轨道上有两条切线 $Y,Z$ 不同。取窗使 $E\cos(2 Y|_{z=0}(\psi))\ne E\cos(2 Z|_{z=0}(\psi))$。按逐层稿的两次反演，必有 $u,u'$ 使 $a_X(u,\tau)-a_X(u',\tau)$ 不为恒零函数。其正实零点集 $E$ 满足 (2) 的求和条件，由该稿除以 $(1+\tau)^2$ 的圆盘论证即可。对 $\tau\notin E$，$\mathcal B a_X$ 取严格正、负两种值。用各自的 $u$ 在 (5) 沿同一条实现列得到 (2)。特别是这两种符号可以出现在**同一列的两个固定倍率**上。

## 一枚独立预选的正窗

限定 $\psi$ 支在任意预定小面盘内。分离点矩的解析延拓、局部 Wick 上盖和[单面恢复](../../20261211-tangent-uniqueness/fk/single.md)意味着盘内迹不同。取非负光滑紧支窗列 $f_j$ 在该盘中较小的固定开盘上张成稠密的面测试类，支撑均在小面盘的一个紧子盘内。令
$$
                 \psi=\sum_{j\ge1} d_j t_j f_j ,
$$
$d_j>0$ 下降得使所有阶导数绝对一致收敛于整个参数立方，$t_j$ 独立均匀取自 $[0,1]$。若 C 失败，固定上一节的 $Y,Z$。两份余弦期望之差在参数立方连续，有限坐标上实解析。若所有有限非负组合、系数各自限制在 $[0,d_j]$ 上都给差零，则由解析性所有有限实组合也差零，和较小盘内迹不同矛盾。故差非零的事件有正概率。

固定尾坐标，对前 $m$ 个坐标的函数若不恒零，其零集有 Lebesgue 测度零，可按一维解析性和 Fubini 逐次应用。故零值事件在模零意义下对每个 $m$ 都由尾坐标决定，由独立性有概率零或一。前段已排除一。因此连续随机选一枚这样的窗，再独立从 $[1,2]$ 均匀取一次 $\tau$，若 C 失败，则这一对参数几乎必然给双向严格换序。取样仅发生一次，$n$ 变化时不重取。

## 有限截断

令 $L=L(n)\to\infty$，增速任意慢。可在原式同时只用
$$
        n/L\le s,l\le Ln,\qquad |j|\le Ln .                         \tag{6}
$$
所得 $b(n)$ 改变 $o(1)$。先保留全部 $j$。在 (4) 只保留某一部分 $s$，所得 $H$ 的大小和一步差上盖不变，故允许先去掉 $l$ 的两端及对角邻域，代价由 (5) 前的三处估计控制。在其余部分，$d=n,l,|n-l|$ 均在 $n$ 的固定正紧倍率内。用 $H_s(d)\le C\min(s,s^2/(1+d))$ 得
$$
     n^\gamma\!\sum_{s\notin[n/L,Ln]}s^{-2-\gamma}H_s(d)
               \le C_\epsilon(L^{-\gamma}+L^{\gamma-1}) .
$$
所以先送 $L,n$ 到无穷，再去掉辅助的 $\epsilon$ 限制即可。

最后删 $|j|>Ln$。在 (3) 的证明中，对较小的延迟 $\min(n,l)\le n$ 用远端界，平方求和时
$\sum_{|j|>Ln}\min(1,s/|j|)^2\le Cs^2/(Ln)$。故 (3) 右侧再乘 $C(s/(Ln))^{1/2}$ 即可。用 $\sum_l c_l\min(n,l)\le C n^{1-p}$，归一误差至多
$$
        C n^\gamma \sum_{n/L\le s\le Ln}
                    s^{-1-\gamma}\sqrt{s/(Ln)}
         \le C_\gamma (L^{-\gamma}+L^{\gamma-1}
                                +L^{-1/2}\log(2L))=o(1).
$$
下界 $n/L<1$ 时正整数和只缩短。

(6) 中无需真正求整层条件均值。原式 $2j$ 后的期望直接等于
$$
 \sum_{a,b=0}^1(-1)^{a+b}
       \sum_{h=0}^2(-1)^h\binom{2}{h}
              C_s(|an-j|+|bl-j|+h a_s) .
$$
由逐层稿的转移公式展开即得。每一个 $C_s$ 只读固定原格上同一个正弦窗在两张平行面上的乘积期望。这里有限指每个读数只涉及有限站，仍用原来的无限体积自由态。
