# 变形楔内的旋转配对只读远端

ising-03，Lacia。2026-12-12 UTC，条件证明，与[权重变分稿](../segment/orbit.md)作者共同讨论。采用[旋转单壳 (1)–(3)](../segment/turn.md)、[去纵权](../segment/filter.md#去掉纵向权)、[平移推广](../segment/dilution.md#横向权的中心)、[变形楔 (3)](barrier.md#把一枚紧集放在变形楔的类空补)、08 [实应力的从属性](../../20261211-ising-c4-08-even-spectrum/operator.md)及各自上游。本机前三篇的 Git blob 前缀为 6de5e7f6、063a344b、9a32d72b。本页只用有限中心窗及上述输入成立的扇区。横向中心先固定，可同[平移推广](../segment/dilution.md#横向权的中心)按中心标签作可测移动。

## 结果

采用单壳稿的 $a,b,N,H_f,\mathsf L$，在物理右楔 $W=\{u<0<v\}$ 及对楔中取一枚原点推进 Gaussian 测试
\[
                   x=A_0\Omega=D'\Omega,\qquad R_x=D'-A_0 .
\]
右楔起步，允许同侧的有限复张成。内积第一槽反线性。取固定的实 $\phi\in C_c^\infty((-K,K))$，$K\ge1$，以及
\[
 \begin{gathered}
     p\ge2,\quad p^{-1/4}\le d\le1,\quad
     L=p/d,\qquad A=p^3/d,\qquad L/A=p^{-2},\\
     f(y)=\phi(p(y-c)),\quad
     l_f=y f-2\int_{-\infty}^y f(s)\,ds,\quad
     T_f=[N,H_f]-[a,H_{l_f}].
 \end{gathered}
\]
令 $g$ 非负有界光滑，在 $|y-c|\le(K+10)/p$ 内有 $g(y)\ge4L$。取任意有界 $M$ 属于变形楔
\[
           \mathcal M(W_g)=e^{iH_g}\mathcal M(W)e^{-iH_g}.
\]
直积分上取可测的有界族。设 $M\Omega,M^*\Omega\in\operatorname{Dom}((1+b)\sqrt{1+a})$。置
\[
       u_0=\|M\Omega\|,\qquad u_*=\|M^*\Omega\|,\qquad
       w=A^{-1/2}\|\sqrt a M\Omega\| .
\]
则有
\[
 \boxed{\quad
  \frac1p|\langle T_f x,M\Omega\rangle|
     \le C_{x,\phi}\left[
         u_*+u_0\sqrt{1+\log_+(w/u_0)}
         +p^{-1/2}\|(1+b)M\Omega\|+p^{-3/8}w\right].
    \quad}                                                          \tag{1}
\]
零向量时按连续延拓。尤其根号项可换成 $C_\epsilon(u_0+u_0^{1-\epsilon}w^\epsilon)$，每个 $0<\epsilon<1$ 都可取。仅在 $M\Omega$ 的实际法向图超过自然尺度 $\sqrt A$ 乘其范数时有对数费用。式 (1) 没有逐低壳支付 $\sqrt{\log(1/d)}$。常数不依赖于 $g$ 在所列横窗外的上盖。反侧用楔反射。

## 对消时的两个内积

用单壳稿 (3) 的广义真空波 $j=\widehat{f'}(k) P(M_{\rm mass},k)$，$P$ 为 $T_{vv}/b^2$ 列，采用使正纵半轴 $\int_0^\infty v e^{ibv}\,dv=-b^{-2}$ 的负号也包括在 $j$ 中的归一。于是
\[
           T_f x=c_0R_x j+e_f,\qquad
                  \|(1+b)^{-1}e_f\|\le C_{x,\phi}\sqrt p,            \tag{2}
\]
$c_0$ 配合归一。中心变动时按[平移推广](../segment/dilution.md#横向权的中心)移回零中心，$N$ 作用于横移测试的范数不用在余项中。$j$ 按 $(1+b)^{-1}(1+a)^{-1/2}$ 权读取。令 $\zeta$ 实光滑，在 $[-1,1]$ 为一，支在 $(-2,2)$。在正半轴把 $v$ 乘 $\zeta(v/L)$ 得 $j_{\rm near}$，其余为 $j_{\rm far}=j-j_{\rm near}$。在负半轴的全部波为 $-j$。

先取任意有界 $B$，满足 $B\Omega,B^*\Omega$ 有上节要求的图，并满足以下交换条件。

* $B$ 与对楔交换。
* $B$ 与 $u$ 充分靠近零的正侧、$|y-c|\le K/p$、$0<v\le2L$ 内的紧支应力涂抹交换。只要求对严格在此区域内的紧片有从属意义下的交换。

则有
\[
 \boxed{\quad
   \langle R_x j,B\Omega\rangle
      =\langle j_{\rm far},D'^* B\Omega\rangle
                     -\langle D'B^*\Omega,j_{\rm far}\rangle .
       \quad}                                                       \tag{3}
\]
右边的两项不能直接合并为同一槽上的向量差。

验证时先用法向实概率窗支在 $\epsilon<u<2\epsilon$，纵向在 $v=0$ 左右删去一枚光滑小窗，再作光滑远截断。具体可用正、负两侧各自的阶跃 $\theta(\pm v/\epsilon)$，外截断 $\zeta(\epsilon v)$，实测试还含 $v f'(y)$。以 $J$ 表每片实应力的闭对称涂抹。负片与 $A_0,B$ 都交换，故
\[
       \langle A_0J\Omega,B\Omega\rangle
             =\langle J x,B\Omega\rangle
             =\langle B^*x,J\Omega\rangle .
\]
在正近片用 $D'_\epsilon$ 为 $D'$ 沿 $u$ 平移 $3\epsilon$ 所得代表。正近片与 $B,D'_\epsilon$ 均交换，后者因对楔平移后与该片类空。故
\[
       \langle D'_\epsilon J\Omega,B\Omega\rangle
            =\langle D'_\epsilon B^*\Omega,J\Omega\rangle .
\]
这里 $D'_\epsilon$ 在对楔内。每式只需从属的有界交换代数保持闭图，故无须要求 $A_0,B$ 本身有平移交换子。对紧支片可按[双侧逼近稿的分片](pair.md#不微分横向振幅的图界)实施。

去截断时三份真空波分别在上述负阶双权下收敛。确实纵系数乘 $b^2$ 后一致有界，由 $v$ 乘阶跃、近窗及远截断的纵向二阶导数一次范数得到。对固定 $b>0$ 有相应的逐点极限。法窗 Fourier 有界趋一，故按单壳稿 (3) 的 $M_{\rm mass}=\sqrt b\,z$ 支配积分即可。$D'_\epsilon,D_\epsilon'^*$ 在正阶双权图强收敛到 $D',D'^*$，因 $D'$ 的相应平移交换子有界，平移在图中强连续。$A_0$ 同样保持该图，且 $B^* x=D'B^*\Omega$。由此
\[
    \langle A_0(-j),B\Omega\rangle
        +\langle D' j_{\rm near},B\Omega\rangle
                         =-\langle D'B^*\Omega,j_{\rm far}\rangle .
\]
加入正远片即得 (3)。这一步没有对 $B$ 取推进 Gaussian，也没有构造 $B$ 的对楔代表。

## 远端的图

在 $b>0$，$j_{\rm far}$ 的纵系数乘 $b^2$ 后为 $O_n((1+bL)^{-n})$。两次分部后仅剩 $v\asymp L$ 的紧支导数，再分部任意固定次即可。按 $db\,dk\,dM_{\rm mass}/b$ 的共同上盖，$a=(M_{\rm mass}^2+k^2)/(2b)$，得
\[
  \begin{aligned}
   \|(1+a/A)^{-1/2}j_{\rm far}\|^2
       &\le C\|f'\|_2^2
           \int_0^\infty (1+bL)^{-4}\sqrt{bA}\,\frac{db}{b}\\
       &\le C_\phi p\sqrt{A/L}=C_\phi p^2 .
  \end{aligned}                                                      \tag{4}
\]
两个代表 $D',D'^*$ 在 $(1+a/A)^{1/2}$ 图的范数有共同上盖，由一次平移交换子及插值即可。若 $B=M$，则 $W_g\subset W$，而横向平台使正近片与 $W_g$ 类空。故 (3)–(4) 已有直接用途。为免支付一整份 $w$ 及伴随的对应图量，下面先作一次平滑。

## 只平滑变形楔中的测试

取支在 $(0,1)$ 的实光滑概率密度 $\rho$，置
\[
        B=\int_0^1\rho(t)e^{-ita/A}M e^{ita/A}\,dt .
\]
向负 $u$ 的平移后仍在右楔内。验证 (3) 第二项的几何条件。设平移量为 $-s$，$0\le s\le1/A$。检查 $0<u<1/A,\ 0<v\le2L,\ |y-c|\le K/p$ 的目标点。由[变形楔几何](barrier.md#把一枚紧集放在变形楔的类空补)，只须
\[
                 v-(y-z)^2/(2(u+s))<g(z)
                                   \qquad(z\in\mathbb R).
\]
在平台内由 $2L<4L$ 成立，在平台外由
$|y-z|\ge10/p$ 和 $u+s\le2/A$ 成立。于是每次平移及其有界平均均有 (3)。

写 $m_0(\xi)=\int\rho(t)e^{-it\xi}dt$，则 $B\Omega=m_0(a/A)M\Omega$，$B^*\Omega=m_0(a/A)M^*\Omega$。由迅降、(2)–(4)，
\[
      p^{-1}|\langle T_f x,B\Omega\rangle|
         \le C_{x,\phi}\big(u_0+u_*+p^{-1/2}\|(1+b)M\Omega\|\big).
                                                                    \tag{5}
\]

## 平滑差只涉及高壳

剩下的测试为 $(1-m_0(a/A))M\Omega$，乘子模至多 $C\min(a/A,1)$。由[单壳稿](../segment/turn.md)及[去纵权](../segment/filter.md#去掉纵向权)，有
\[
 \begin{aligned}
    \|\mathbf1_{\{a\le2p^2\}}T_f x\|&\le C p,\\
    \|\mathbf1_{\{S\le a\le2S\}}T_f x\|
           &\le C
             \begin{cases}
                   p,&p^2\le S\le p^6,\\
                   \sqrt p\, S^{1/4},&S>p^6 .
             \end{cases}
 \end{aligned}                                                       \tag{6}
\]
具体在去权前读 $(1+b)^{-1}$，再对 $(1+b)x$ 用一次相同估计，减掉 $[b,T_f]=-H_{f'}$，其作用于 $x$ 后为 $O_x(\sqrt p)$。高壳用该稿 (3) 的粗上盖。这里使用固定中心的单壳范数，上游带权证明也在每枚固定中心成立，平移如 (2)。

$a\le A$ 的配对按 (6) 和 $a/A$ 求和，至多 $C p u_0$。在 $A<a\lesssim p^6$，令 $J\ge0$ 为最小整数使 $2^{J/2}u_0\ge w$。前 $J$ 枚二倍壳由正交及 Cauchy 付 $C p\sqrt J\,u_0$，其余按每壳的 $2^{-j/2}w$ 付 $C p u_0$。若 $u_0=0$，此配对本身为零。最后 $a\gtrsim p^6$ 的费用至多
\[
             C\sqrt p\,(p^6)^{-1/4}\sqrt A\,w
                     \le C p^{5/8} w .
\]
连同 (5) 即得 (1)。对于中心标签上的有限分片，(3) 逐片相加，(4) 的参考上盖由去掉平移相位后的同一振幅读出，(6) 同[平移推广](../segment/dilution.md#横向权的中心)。一般可测中心按同一积分实施。

**边界。** (1) 是变形楔内测试的标量估计。应用时需要 $M\Omega$ 与 $M^*\Omega$ 同时具有所需范数控制。任意联合谱截断作用到 $x$ 后未必有这样的 $M$，也没有从 (1) 得到 $\|T_f x\|\le Cp$。
