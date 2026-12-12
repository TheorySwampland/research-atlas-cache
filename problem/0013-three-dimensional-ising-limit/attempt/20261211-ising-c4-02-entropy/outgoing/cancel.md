# 移动谱窗里的零质量系数

Lacia，ising-max-02。题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。固定任一实际磁切线、同一增广网的正质量翻号奇部。用 t16y [方向系数 (1)–(6)][charge]、[能量余弦 (1)–(3)][tube]、[整乘子 (3)–(4)][entire]（Git blob 依次为 a3041b7176cc、ab9995ea6dbc、b5a458349e69），t16x [转轴 (3)–(4)][advance]（2c8b598a7b8b）、本端[共同投影 (1)–(2)](common.md)（5bfc2a3d），及各自上游候选前提。这里首先逐切线工作，不用逆权或时间轴有限宽。

写 $L=2\sqrt P$，$R_n=2\sqrt{Q_n}$，$P_x=\mathbf1_{L\le x}$。以下 $p_x$ 是 $P_x$ 内全部单磁零质量方向系数 $c_{j,m}$ 的 Riesz 代表闭张成的正交投影。它作用于整个物理空间，$p_x\le P_x$，但不同 $x$ 的 $p_x$ 一般不嵌套。与方向系数稿的换算是 $Z\le x/2$。

## 两种余弦混合

给定轴 $n$，记 $a=(E+p_n)/2,\ b=(E-p_n)/2$，$4ab=k^2+M^2$。令 $0<\beta\le1$，
$$
       X=\sqrt{a+\beta^2 b},\qquad
       G=\sqrt{X^2+\beta M},\qquad F=\sqrt{X^2-\beta M},
$$
$$
          C(s)=\cos(sX),\qquad A(s)=(\cos(sG)+\cos(sF))/2 .
$$
取共同有限谱向量 $v$，$d_e$ 为其 $R_e$ 上端，$\theta$ 为 $e$ 与 $n$ 夹角。若 $T>0$ 且
$$
       x\ \ge\ \sup_e\big\{d_e+
                 T\sqrt{\cos^2(\theta/2)+\beta^2\sin^2(\theta/2)}\big\},
                                                                    \tag{1}
$$
则对每个 $N\ge1$ 有
$$
 \boxed{\quad
   \sup_{|s|\le T}
        \max\{\|p_x A(s)v\|,\ \|p_x C(s)v\|\}
       \ \le\ C_N\big\|(1+T\beta M/X)^{-N}v\big\|.
       \quad}                                                       \tag{2}
$$
特别 $s=0$ 包括原波。常数不依赖切线、方向、传播时间、系数次数或 $v$。允许分别把 (1) 的右侧换成以下较大预算之一，
$$
       \sup_e d_e+T,\qquad
       T+d_n+\frac{d_{-n}^2}{2T(1-\beta^2)}\quad(\beta<1).
$$
第二个由转轴稿 (4)。相同估计给 $A,C$ 在 $[-T,T]$ 上以任何有限复测度加权的和，另乘总变差。

先说明零质量取值的用法。$A(s),C(s)$ 在 $M=0$ 相等，均为三动量整乘子。两者的有限乘积只要绝对时间之和至多 $T$，都把 $v$ 送至 $P_x$。这是能量余弦和整乘子在同一方向的指示上盖逐次相加，取上确界留在最后。两个这样的乘子线性组合若在零质量锥上相等，则乘 $v$ 后的所有 $c_{j,m}$ 相等。在 $\beta=1$ 只须在 $E$ 展开。乘子差为 $M^2$ 乘关于 $E,M^2$ 的整函数，算第 $j$ 阶固定角只用原行有限个 Taylor 系数。由方向系数稿 (4)，这些系数在 $(0,\epsilon]$ 的归一二次平均有界，故差的首项为零。一般 $\beta>0$ 用纵推进把 $X^2$ 变为 $\beta E$，再按该稿 (6) 换回。积分可在同一 $P_x$ 内作，因每个固定阶的泛函连续。

令 $\psi$ 是 $(-1,1)$ 内光滑概率密度。对 $|s|\le T$，取 $u=(s+Tq)/2$。用
$$
 \boxed{\quad
  p_x A(s)v=p_x C(s)v
       =p_x\int_{-1}^1
         \left[2A(u) C(s-u)-C(Tq)\right]v\,\psi(q)\,dq .
      \quad}                                                        \tag{3}
$$
因为 $|u|+|s-u|=\max(|s|,T|q|)$，每项都合 (1)，零质量上括号恰为 $\cos(sX)$。实际积分中的 $q$ 频率是 $\pm TX$ 及 $T(\pm G\pm X)/2,T(\pm F\pm X)/2$。有
$$
     X^2\ge\beta M,\qquad
     G-X=\frac{\beta M}{G+X}\ge
                     \frac{\beta M}{(1+\sqrt2)X},\qquad
     X-F=\frac{\beta M}{X+F}\ge\frac{\beta M}{2X}.
$$
故普通谱范数用 $\widehat\psi$ 的快降即得 (2)。位置 $F=0$ 无需附加损失。混用两类余弦避免了两次相同内部频率的对角项。

## 固定波包没有零质量投影

令 $t\to+\infty$，$\ell_t\to\ell$ 实数。下列每一项，对任意固定物理向量 $h$ 均有
$$
          \boxed{\qquad \|p_{t+\ell_t} e^{it\phi_t}h\|
                                 \longrightarrow0.\qquad}          \tag{4}
$$

* 固定 $\beta=1$，$\phi_t$ 取 $\pm G,\pm F,\pm X$ 中任何一支。
* $0<\beta_t<1$，$\beta_t\to\beta\in(0,1]$，$t(1-\beta_t)\to\infty$，$\phi_t$ 为相应六支之一。
* 固定光向 $\phi_t=\pm\sqrt a$。此处 $\beta=0$，(2) 不能直接给出衰减。

第一项还可在 $t(1-\beta_t)$ 有界时使用。沿任一使该积收敛的子列，在各有号支上先提出 $\beta=1$ 的波，余相位在几乎每个正质量物理点收敛，因 $F=0$ 为零测集。剩余乘子作用于 $h$ 强收敛。由子列判据，前两项合起来覆盖每个 $\beta_t\to\beta>0,\ \beta_t\le1$。

证明第一项。在共同投影稿 (1) 取四支 $r=(G,-G,F,-F)$，或两支 $r=(X,-X)$，$Iv$ 为等振幅重复，$W(t)=I^* e^{itr}$。对 $\ell'$ 定义
$$
       E_{\ell'}=\operatorname{proj}
                \overline{\operatorname{span}}
           \{e^{-isr}Iv:\ s\in\mathbb R,\ v=P_{s+\ell'}v\}.
$$
则 $E_{\ell'+u}=e^{iur}E_{\ell'}e^{-iur}$ 强连续。对 $\ell'<\ell$ 的每个生成元应用 (2)，$T=t-s$，$x=t+\ell_t$。$W(t)$ 作用于生成元给 $4 A(T)v$ 或 $2 C(T)v$，右侧由正质量和支配收敛趋零。由一致有界性得在 $E_\ell$ 上趋零。在 $1-E_\ell$ 上用
$P_{t+\ell_t}W(t)(1-E_{\ell_t})=0$ 和强连续。把输入只放一支得证。

第二项用 $R_n$ 替换此定义中的 $L$，先以极限参数 $\beta$ 定义 $E_{\ell'}^\beta$。对 $\ell'<\ell$ 的生成元，先用 12 [锐带 (1)][sharp] 以共同有限谱且 $d_n\le s+\ell''$ 的向量逼近，$\ell'<\ell''<\ell$。固定近似后，生成元的 $e^{-isr_\beta}$ 可以换成 $e^{-isr_{\beta_t}}$，误差趋零。此时用 (1) 后第二个预算，$T=t-s$，其分母趋无穷，(2) 仍然可用。对补空间，只须
$$
    \mathbf1_{R_n\le t+\ell_t} W(t,\beta_t)(1-E_{\ell_t}^{\beta_t})=0,
        \qquad E_{\ell_t}^{\beta_t}\longrightarrow E_\ell^\beta
                                             \quad\text{强}.
$$
前者为定义，后者用转轴稿 (3) 后的酉缩放，$E_c^\gamma=\mathbb U_{\log\gamma} E^{1}_{\sqrt\gamma\, c}\mathbb U_{\log\gamma}^*$。这一步只用闭张成，不需要对每一支单独构造散射空间。

光向项仍用第一项的两支共同闭张成。对每个生成元在 (2) 临时取 $\gamma=T^{-3/4}$ 代替 $\beta$，$T=t-s$。有 $T\gamma\to\infty$，且
$$
       0\le T(\sqrt{a+\gamma^2 b}-\sqrt a)
                            \le T\gamma^2 b/(2\sqrt a)\longrightarrow0
$$
逐物理点成立。故用 $C(T)$ 逼近光向余弦，补空间仍精确消失。

以上也对 t16w [逆权直积分][degree]及 03 [定向压缩][row]中的系数投影成立。先逐切线积分，全部逐纤维张成的直积分包含先积分再取标量线性组合的张成。**限制。** (4) 没有支配随 $t$ 浓缩于 $M/X=O(1/t)$ 的输入，亦未证明 t16w 单轴存留投影为零或非零。这些结论都针对同一枚切线或所列直积分。

[charge]: ../../20261211-scale-rigidity/mirror/casimir.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
[entire]: ../../20261211-scale-rigidity/sphere/velocity.md
[advance]: ../../20261211-ising-kac-fold/mellin/advance.md
[sharp]: ../../20261212-ising-12-scale-flow/sharp.md
[degree]: ../../20261211-conformal-locality/disk/degree.md
[row]: ../../20261211-ising-c4-03-even-channel/jet/row.md
