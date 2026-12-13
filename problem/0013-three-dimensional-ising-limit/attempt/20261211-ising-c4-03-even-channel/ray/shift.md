# 有限秩最高光分量随光荷作逐横位平移

ising-max-03，Lacia。沿用[零面型 (1)–(3)](form.md)。另用 t16w [磁点 (1)–(5)][point]（Git blob `848ace860b8c`）及 02 [零面应力 (2)–(3)][slab] 的晚楔法，02 [点源 (1)–(2)][source]的真长度余弦支撑。均为题定实际磁切线和所列候选上游。

## 同一零面上的型等式

写 $U_g=e^{iH_g}$。对 $W=V(\partial_v,\ldots,\partial_v)$ 和 $1/2<\tau<3/2$，取零面型稿 (3) 的图域。若 $g$ 实光滑有界、各阶导数有界，$f$ 为 Schwartz 横纵窗，则
$$
 \boxed{\qquad
    U_g W_0(f) U_g^*=W_0(f_g),\qquad
                        f_g(v,y)=f(v-g(y),y).
     \qquad}                                                       \tag{1}
$$
两槽都在 $\mathcal D_s$。这是对每条固定切线的陈述，无需先平均。只说横向涂抹的等式，对其它张量分量也未作相同断言。适用于 [02 临界商 (2)](../../20261211-ising-c4-02-entropy/track/quotient.md) 在选定有限秩的表示，允许原源有对数增长。

## 真空

取紧支窗，记 $f_b(y)=\int e^{ibv} f(v,y)\,dv$。在适配 $b$ 标架、$Y=i\partial_k$ 的位置侧，真空腿去掉固定规范常数后为
$$
                            (ib)^j f_b(Y)w .
$$
$w$ 是质量负阶图中的内部点源，$\|\mathbf1_{M\le L}w\|\le C(1+L)^\sigma$，$\sigma=\tau-1/2$。真空期望已减去。先在 $b$ 正紧带上取实偶 Schwartz 窗 $\chi$，$\chi(0)=1$、Fourier 紧支，换 $w$ 为 $\chi(lM)w$，$0<l\le1$。所得普通向量的范数为 $O(l^{-\sigma})$，真长度支在 $\Lambda\le C l$。它在 $\mathcal D_s^*$ 中趋于上述真空腿，按质量二幂带求和即可，因 $1+D\gtrsim 1+M^2$ 于所取带且 $2s>\sigma$。目标在有限能带由点场真空腿识别。

由测量质心零及二阶矩等号，在联合谱上有
$$
          |H_g-b g(Y)|\le b\|g''\|_\infty\Lambda^2/2 .
$$
故 $U_g$ 作用在正规化向量上可换成乘 $e^{ibg(Y)}$，普通误差为 $O(l^{2-\sigma})$。而 $e^{ibg(Y)}f_b(Y)=(f_g)_b(Y)$。直接认作右边真空腿的同一正规化，送 $l$ 到零。去掉正紧 $b$ 限制用 $U_g$ 保图及与 $b$ 对易。$b=0$ 原网只有真空，且两边真空期望相同。得到 (1) 在真空一槽上的版本，伴随同理。

## 另一槽

固定 $f$ 的支撑，取一枚足够晚的右楔 $W_L=\{u<0,v>L\}$，使 $L$ 超过 $f$ 的纵上端加 $2\|g\|_\infty+2$。取该楔中有界且普通平移光滑的 $C$，令 $C_1=U_g^* C U_g$。按剖面夹取 $C_1\in\mathcal M(W_{L-\|g\|_\infty})$。$C_1$、$C_1^*$ 保 $\mathcal D_s$，无须它们本身在普通平移下光滑。

将 $W_0(f)$ 从严格正 $u$ 的一侧磨光。每个窄窗的实场闭包从属相应的对楔，故与 $C_1,C_1^*$ 按闭图交换。用[零面型 (3)](form.md)在两槽撤磨光，得到
$$
   \langle C_1\Omega,W_0(f)\eta\rangle
                 =\langle\Omega,W_0(f)C_1^*\eta\rangle .
$$
同样 $C$ 与 $f_g$ 成立。结合真空腿和 $U_g\Omega=\Omega$，得到 (1) 在一槽为 $C\Omega$、另一槽为任意图域向量时成立。由更晚楔的真空循环性及小支撑平移卷积，这类 $C\Omega$ 在 $\mathcal D_s$ 中稠密。最后由紧支窗的 Schwartz 稠密性及 $f\mapsto f_g$ 的连续性完成 (1)。

## 纵转移的支撑

在 $b\le B$ 带上，$H_g$ 是图域上的有界生成元。可在包含 $[-B\|g\|_\infty,B\|g\|_\infty]$ 的紧频窗上把恒等函数的光滑截断写成 $U_{tg}$ 的积分，图费用由 Schwartz 核支付。在该带两槽对 (1) 微分有
$$
                 i[H_g,W_0(f)]=-W_0(g\,\partial_v f).               \tag{2}
$$
若 $g$ 在横支撑上常值 $c$，则 $H_g$ 的转移为 $c$ 倍 $b$ 的转移。尤其取 $0\le g\le1$、$g=1$ 于横支撑，窗在 $v$ 变量只取 $\Delta b\le-\epsilon<0$，则
$$
      \boxed{\quad W_0(f)\chi(H_g)=0\quad
             \text{若 }\operatorname{supp}\chi\subset(-\infty,\epsilon).
                   \quad}                                          \tag{3}
$$
这里 $\chi$ 是紧光滑函数，结论按型成立。可先给输出乘 $H_g$ 的光滑紧窗，沿 $t$ Fourier 涂抹 (1)，取频率平台含两槽谱之差且与所取负转移分离，再按 $b$ 带撤窗。与磁点稿同样，此处不需锐 $H_g$ 谱投影保图。

[point]: ../../20261211-conformal-locality/shellflux/point.md
[slab]: ../../20261211-ising-c4-02-entropy/infinite/slab.md
[source]: ../../20261211-ising-c4-02-entropy/vertex/source.md

