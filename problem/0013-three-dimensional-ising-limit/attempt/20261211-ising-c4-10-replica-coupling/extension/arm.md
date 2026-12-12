# 同一无号图中两条异色连接受到的压低

ising-10，Lacia。沿用[三站截断](site.md)的模型和候选输入。下面的检验只读同一张正权图中的三个连接事件，**没有给任何端指定正负号**，也无需场归一化。两条待比较的连接有同一起点，终点是两组同数目、同尺寸的立方分别接出的自由端。

## 一张无号图

在第一轴站镜的正半空间指定两组互离立方 $D_a,D_b$。同组内也相互分离。将这两组站强制放入[折叠图](../../20261211-tangent-uniqueness/defect/mirror-cone.md)的异色域 $O$，将每组分别识别为一枚自由端 $a,b$。镜面仍全在同色域。在半格上按两色各自的零场配分乘积取域标，再在两色中分别独立取零场 FK 键。接线包括各端内部的识别。可在有限镜对称自由盒中先作全部计算再自由耗尽。

用[三站稿](site.md)的几何，设
$$
  U=\{0\longleftrightarrow y\text{ 同色}\},\qquad
  F_x=\{i\longleftrightarrow x\text{ 异色}\},\quad x=a,b .
$$
若 $i$ 不在异色域，则两个 $F_x$ 都不发生。记
$$
   D_x^*=P(F_x)-P(F_x\mid U),\qquad
     I_R=\frac{D_a^*-D_b^*}{D_a^*+D_b^*}.                           \tag{1}
$$
这里 $R$ 是所有坐标共用的缩放倍数。两差都非负。只在分母正时读其比。

在所用候选输入下，完整 C 等价于**不能**在某一组固定有理几何上同时出现
$$
 \boxed{\quad
    \liminf_R P(U)(D_a^*+D_b^*)/g_R^3>0,\qquad
       \liminf_R I_R<0<\limsup_R I_R .
 \quad}                                                          \tag{2}
$$
第一项可由下文规定的充分分离布置保证，此时检验只需事件概率构成的 $I_R$。判据仍允许预设任意窄开角。比较的是两条异色连接概率受同一枚同色连接压低的**相对大小**。这两条连接不要求互斥。

## 无号恒等式

记 $K=P(U\mid O)$，$J_{ix}=P(F_x\mid O)$，$J_{ab}=P(a\leftrightarrow b\mid O)$。令
$$
        \bar k=E K,\qquad p=E J_{ab},\qquad
        A_{vw}=-\operatorname{Cov}(K,J_{vw}).
$$
域标权对数超模。事实上固定两组必须入 $O$ 后，异色图把各组收缩即可对诱导键用 GKS，同色图取补集。$K$ 随 $O$ 增大而非增，$J$ 非减，故 $A_{vw}\ge0$。由两色条件独立，
$$
                D_x^*=A_{ix}/\bar k .
$$

仅为证明，在异色图恢复零场符号，并条件到 $a$ 正、$b$ 为 $\epsilon=\pm1$。该条件律在原格正好是[三站稿](site.md)的反号硬钉律 $\nu_\epsilon$。写
$$
      m_\epsilon=E_{\nu_\epsilon}\sigma_i,\qquad
      k_\epsilon=E_{\nu_\epsilon}\sigma_0\sigma_y,\qquad
      H_\epsilon=\operatorname{Cov}_{\nu_\epsilon}(\sigma_0\sigma_y,\sigma_i).
$$
这里 $H_\epsilon$ 未除以 $g_R^3$。给定域标后，两色独立，异色图中两端取上述符号的概率是 $(1+\epsilon J_{ab})/4$，站 $i$ 的自旋乘该事件指标的条件均值为 $(J_{ia}+\epsilon J_{ib})/4$。若 $i$ 属同色域，该式为零，另乘 $\sigma_0\sigma_y$ 时也由同色翻号得零。于是
$$
 \begin{aligned}
     \bar k&=\tfrac12[(1+p)k_++(1-p)k_-],\\
     A_{ab}&=\tfrac12(1-p^2)(k_--k_+),\\
     \boxed{\quad A_{ia}+\epsilon A_{ib}
                      =-(1+\epsilon p)H_\epsilon
                                  +\epsilon m_\epsilon A_{ab}.\quad}
 \end{aligned}                                                    \tag{3}
$$
最后一项是条件化域标的代价，不宜直接略去。

## 先拉开探针，再移远镜面

若 C 失败，按[三站稿](site.md)选两组，使仅在一侧将 $D_a$ 钉正、$D_b$ 钉负所得归一磁荷在两列上有严格异号极限。两组可取同数目、同边长的立方。以下使用该稿记号 $h=\lfloor sR\rfloor$、$i=h e_1$、$y=K_0 h e_3$，固定充分大整数 $K_0$。把两组整体移到距 $i$ 为 $TR$ 左右的地方，再选 $s$ 远大于 $T$。原图样的大小保持固定。令
$$
                  \Lambda=G(0,y)g_R q_h/q_R .
$$
可依次定 $T,s$ 充分大，使
$$
 \begin{aligned}
     -H_+ &\asymp \Lambda,\qquad
     |H_-|\lesssim\Lambda,\qquad |k_+-k_-|\lesssim\Lambda/g_R,\\
     |m_\pm|&\lesssim T^{-\alpha}g_R,\\
     |H_-|&\gtrsim \Lambda\qquad\text{在选中两列，符号相反}.
 \end{aligned}                                                    \tag{4}
$$
这些比较常数可不依赖 $T$，其中 $s$ 的下限允许依赖 $T$。

具体地，[三站稿 (3)–(4)](site.md#两团配对)中两种单团磁荷的上界 $C/g_R$ 不受刚性平移影响，同号单团有单盒给出的正下界 $c/g_R$。异号单团只有在两列上取所选下界。探针的传递系数均在 $[1/2,1]$。四个缓冲的展开误差含依赖 $T$ 的常数，但对每个固定 $T$ 可再增大 $s$ 消掉。该展开同样给
$$
   k_\epsilon/G(0,y)=1-C_{K_0}(h)L_\epsilon^2
                         +O_{T,D_a,D_b}((q_h/q_R)s^{-\eta}),
$$
其中 $L_\epsilon$ 为只钉单团的格磁荷。这给 (4) 第一行，并使 $\bar k\asymp G(0,y)$。$i$ 周围半径 $TR/2$ 的盒清洁，单站正边界估计给第二行。

代回 (3)，有
$$
          |m_\pm A_{ab}|\lesssim (1-p^2)T^{-\alpha}\Lambda .
$$
先取 $T$ 使右侧远小于两列上的 $(1-p)|H_-|$，再取 $s$。于是 $A_{ia}-A_{ib}$ 在两列严格异号，绝对值至少 $c(1-p)\Lambda$。而 $A_{ia}+A_{ib}\asymp\Lambda$ 在全部充分大 $R$ 上成立。对固定布置，$1-p$ 有统一正下界，下段说明。因 $\Lambda\asymp_{K_0,s} g_R^3$，即得 (2)。

## 固定布置的传递

本图只钉两组为异色并分别同号，允许各自翻号。故精确有
$$
          \frac{1-p}{1+p}
                 =\frac{P_{\rm 原格}(W_-)}{P_{\rm 原格}(W_+)},
$$
$W_\pm$ 为刚才 $\nu_\pm$ 的全部立方硬钉事件，含镜像。每个概率除以各立方单独钉成所给符号的概率乘积，两边除数相同。每个归一比在正有限常数间，且沿实际切线收敛。确实在互离立方上逐枚用[硬钉替换 (1)](../../20261211-tangent-uniqueness/box/fixed.md)，替换一枚已归一的硬钉权为对应已归一的软权时，对其余立方的任意非负权，期望之比在 $\exp(\pm C\lambda^{-\eta})$ 内。固定有限剂量的归一软权乘积期望有正有限切线极限。剂量再趋无穷即可。故 $1-p$ 有下界，且 $p$ 的切线极限由该场决定。

若 C 成立，按[三站稿末段](site.md#两个方向的推论)，$m_\pm/g_R,k_\pm/g_R^2,H_\pm/g_R^3$ 全部有唯一极限。故按 (3)，$(A_{ia}\pm A_{ib})/g_R^3$ 都有唯一极限。若 (2) 第一项成立，和式的极限严格正，$I_R$ 也有唯一极限，与 (2) 后一项矛盾。

[整格拉伸](geometry.md)不保第一轴物理镜。若改用第三轴，仍可做域标正性与上述无号恒等式，但图样不再是同一立方排布。这里的核心缺口是对真正相同的两组立方排布，如何比较 (1) 两项随尺度的压低幅度。单独的 FKG 只给出各项非负。
