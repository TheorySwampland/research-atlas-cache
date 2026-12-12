# 两端趋于单个重原子时的有限传播下界

采用[短长度逃逸 (1)](escape.md)、[热传播 (1)](../../20261211-ising-c4-02-entropy/heat.md)及 07 [余弦有限传播 (1)–(4)](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md)的候选前提。后者只用前稿已有的单切线热界推到余弦。仍假设一枚实际切线的线段内部缺陷不恒为零，且一个相应盒的同号环带上盖满足 $A(d)\le C d^a$，$a>4\delta$，$\delta=\beta-1/2$。本页不设极点系数条件。

## 一次传播

取[固定输出 (1)](escape.md#一份固定内部向量)的 $v,g,\zeta$，在翻号奇内部空间记
$$
             P_h=\mathbf1_{\{\Lambda\le h,\ W_*>1-h^\zeta\}},
                  \qquad W_*=\sup_x\mu(\{x\}).
$$
$c>0$，$B$ 为实偶 Schwartz 函数，$B(0)=1$，整线 Fourier 原像支在 $[-c,c]$。则
$$
 \boxed{\quad
       \limsup_{h\downarrow0}
              \|P_h B(hM) P_{(1+c)h}\|\ \ge\ (1+c)^{-\delta}.
   \quad}                                                           \tag{1}
$$
同一结论对在下文的传播乘积中使用不同的 $B$ 也成立。两端都要求位置谱有一个趋于满权的原子。特别若每枚非零缺陷的候选切线都给出上述环带上盖并有一枚传播窗违反 (1)，即由[线段选择](../light/selection.md)得到完整 Comparator C。尚未从实际切线得到这样的上盖。

先固定 $\delta<s<1-\beta$，$v\in\operatorname{Dom} M^s$。因 $|1-B(t)|\le C_s |t|^s$，有 $\|(1-B(hM))v\|\le C h^s$。又由有限传播，$P_h B(hM)$ 在右端只见 $\Lambda\le(1+c)h$，无需对原子权重有传播控制。用短长度逃逸稿 (1) 第二行，
$$
           P_h v=P_h B(hM)P_{(1+c)h} v+O(h^{\delta+\eta})
                        \quad\text{于普通范数},                     \tag{2}
$$
其中 $\eta>0$ 取到不超过 $s-\delta$ 和该稿的 $\epsilon$。若窗的光滑半范数有共同上盖且半径固定，误差一致。

若 (1) 不成立，取 $A=1+c$，存在 $\theta<A^{-\delta}$ 使对所有充分小 $h$ 有
$$
               \|P_hv\|\le\theta\|P_{Ah}v\|+C h^{\delta+\eta}.
$$
取 $0<\eta'<\eta$ 使 $\theta A^{\delta+\eta'}<1$，除以 $h^{\delta+\eta'}$ 后迭代至 $A^n h$ 落在一个固定小区间。由几何求和得 $\|P_hv\|=O(h^{\delta+\eta'})$。故 $g(h)=O(h^{\delta+\eta'})$，违反 $m(h)g(h)\to\infty$ 和 $m(h)\le C h^{-\delta}$。证得 (1)。这个论证也说明可以让每个 $h$ 选不同的同半径窗，只要 $B(0)=1$ 及 $\|B\|_\infty$、$\sup_{t\ne0}|1-B(t)|/|t|^s$ 有共同上盖。

## 多次传播与实际磁幂

给定固定整数 $n\ge1$，令 $r_0=1,\ r_i=(1+c_i)r_{i-1}$，$c_i>0$，取相应半径 $c_i$ 的窗 $B_i$。按从左到右指标递增写
$$
           T_h=P_h\prod_{i=1}^n
                              \left(B_i(r_{i-1}hM)P_{r_i h}\right).
$$
则
$$
 \boxed{\quad
        \limsup_{h\downarrow0}\|T_h\|\ge r_n^{-\delta},
        \qquad
        \limsup_{h\downarrow0}
                 \frac{m(h)}{m(r_n h)}\|T_h\|\ge1 .
       \quad}                                                       \tag{3}
$$
第一条将 (2) 连续代入 $n$ 次，所有固定次数上盖均与 $h$ 无关。用 $A=r_n$ 重复同一迭代即得。第二条若不成立，则对某个 $\theta<1$，
$$
       m(h)\|P_h v\|
          \le \theta\,m(r_n h)\|P_{r_n h}v\|+C h^\eta .
$$
相同迭代得到左边在小 $h$ 上有界，与短长度逃逸稿矛盾。此处两份下界不要求同一列达到。所有 $P_{r_i h}$ 均在传播之间保留，无须在整份奇空间检验 $\Lambda$ 与质量的投影乘积。

## 用一端的低质量投影检验

在 (1) 选择 $B$ 为支在 $[-1,1]$ 的偶光滑概率密度的 Fourier 变换，半径 $c=1$，$|B|\le1$。将其换成 $B(L\,\cdot)$，传播半径 $L$。对任意 $L>0$ 与 $T>0$，
$$
 \boxed{\quad
       \limsup_{h\downarrow0}\|P_h\mathbf1_{\{M\le T/h\}}\|
               \ \ge\ (1+L)^{-\delta}-\sup_{t>LT}|B(t)|.
    \quad}                                                          \tag{4}
$$
确实只需在 $B(LhM)$ 内按该质量带拆开，右端传播前的 $P_{(1+L)h}$ 可去掉。因而对每个 $\sigma>\delta$，在 $0<T<1$ 充分小时，
$$
       \limsup_{h\downarrow0}\|P_h\mathbf1_{\{M\le T/h\}}\|
                                              \ge c_\sigma T^\sigma .
$$
取 $L=T^{-\sigma/\delta}$，尾按任意幂下降。这是翻号奇空间中同时具有重原子与短长度的低质量重叠下界。没有表明这些向量在磁标量循环空间中，也未把强收敛测试上的小量改成算子范数小量。
