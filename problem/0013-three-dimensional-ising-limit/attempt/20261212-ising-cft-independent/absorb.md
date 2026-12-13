# 有质量升温态没有奇异连续质量谱

取[全部阈值 (1)–(5)](mass-threshold.md)、[逐动量质量谱类](all-fiber.md)及前述全部候选输入，限定同列、真实、严格升温、零外场和欧氏重构。记 $\mathfrak m=(H^2-|\mathbf P|^2)^{1/2}$。在磁翻号 $\sigma$ 的非真空部分，

$$
 \boxed{\qquad
     d\Pi_{\mathfrak m} =
         \sum_{\mu\in\mathcal L_\sigma} \Pi_{\{\mu\}}\delta_\mu
                       + \text{对 Lebesgue 绝对连续的谱} .
                \qquad}
 \tag{1}
$$

此式按标量谱测度读，也在每一真实动量处成立。特别**无奇异连续质量谱**。$\mathcal L_\sigma$ 和它的各组和给[闭可数的 $\mathcal T_\sigma$](mass-threshold.md)。离开此集，有任意指定有限阶的加权极限吸收估计。这里不推断连续部分的多重度，也没有由 (1) 得到所有时间渐近粒子态的完备性。

方法上用正对易子作谱分析，参见 [Mourre 估计在色散多体系统中的用法](https://www.numdam.org/item/AIHPA_1991__54_1_59_0.pdf)和[相对论能动量谱的讨论](https://link.springer.com/article/10.1007/s11005-024-01859-z)。以下给出所用抽象论证，不从一般量子场公理引入多粒子质量谱的正则性假设。

## 保留一块真实动量上的原质量

固定 $\lambda_0\ge m$ 不属 $\mathcal T_\sigma$。单用时间能量的绝对连续性不能推出 (1)，因为平移时一枚质量原子也会扫出一段连续能量。取光滑非减 $w(x)$，在 $x\le1$ 为零，$x>1$ 严格正导且趋向无穷。令
$$
             F=b\big(\mathfrak m+w(|\mathbf P|^2)\big)
$$
其中 $b$ 平滑非减，在 $\lambda_0+1$ 以下恒等，在 $\lambda_0+2$ 以上恒定为 $b_\infty$，在中间只取 $\lambda_0+1$ 以上的值。在真实空间，$F-b_\infty$ 是紧能量支撑的平滑联合谱函数，因为锥内 $\mathfrak m\ge m$，可在锥外平滑延拓。可在冗余零谱空间将 $F$ 定为 $b_\infty$。选[伸缩算子 (3)](dilation.md)的 $U$ 覆盖此支撑及所用邻域。对任意指定阶数 $j_0$ 可选取 $A$ 使 $\mathcal D^j F$ 有界至该阶。

存在 $\lambda_0$ 的开邻域 $J$ 及 $c>0$，令 $Q_J=1_J(F)$，则
$$
              \boxed{\qquad Q_J[F,iA]Q_J\ \ge\ c Q_J .\qquad}
 \tag{2}
$$
在真实动量分解中，$[F,iA]$ 保持每一支，因[对易 (1)](commute.md)及纤维连续性。这也可在每一支附近用光滑动量分隔函数先在两边插入验证。若 (2) 失败，取窗逐渐收缩到 $\lambda_0$，在相应真动量 $p_i$ 上取单位向量使期望的下极限至多零。能动量落在共同紧集，取子列 $p_i\to p$。在每个真动量上，能量窗宽度趋零，因为固定动量后质量与能量严格单调。设极限质量为 $\mu$，能量为 $E$，则 $\mu+w(|p|^2)=\lambda_0$。由[链式法则 (2)](mass-virial.md)，期望等于
$$
        \frac E\mu\left(\langle B\rangle_i-\frac{|p|^2}E\right)
                      +2 |p|^2w'(|p|^2)+o(1).
$$
[$B$ 的下盖 (2)](mass-threshold.md)使第一项下极限非负。$|p|>1$ 时第二项严格正，否则 $\mu=\lambda_0$，第一项严格正。矛盾。若根本没有谱，同样可取 (2)。

## 加权边缘值的直接证明

以下只用有界自伴 $F$、自伴 $A$、(2) 及有限次有界对易。固定 $s\ge 0$ 整数，取 $h\ge s+2$，$j_0\ge h+1$。以 $N=1+\max_{i\in I}|i|_\infty/D$ 为[种子位置权](word.md)。在任意紧内段 $J_0\Subset J$，有
$$
 \boxed{\qquad
    N^{-h-1}(F-z)^{-1}N^{-h-1}
       \quad\text{在 }\operatorname{Re}z\in J_0,\quad
                 0<\pm\operatorname{Im}z\le1
          \text{ 各自延至边界为范数 } C^s .
                \qquad}
 \tag{3}
$$
取磁奇偶相应空间即可，$N$ 与翻号对易。除 (2) 外，权只需满足 $A^a N^{-h-1}$ 在 $a\le h+1$ 有界，这由[乘积 (2)](word.md)给出。

先取上半平面。对 $0<\epsilon\ll1$ 作有限 Taylor 多项式
$$
    F_\epsilon=\sum_{j=0}^{h}\frac{(-i\epsilon)^j}{j!}
                      \mathcal D^j F,\qquad
        G_\epsilon=(F_\epsilon-z)^{-1}.
$$
证明 $\|G_\epsilon\|\le C/\epsilon$ 可把 $F_\epsilon-z$ 按 $Q_J$ 及其补作两块。补块由间隙在小 $\epsilon$ 可逆，逆范数有界。两枚交叉块 $O(\epsilon)$。$Q_J$ 的对角块虚部至多 $-c\epsilon+O(\epsilon^2)-\operatorname{Im}z$，消去补块的修正为 $O(\epsilon^2)$。故该块修正后及其伴随都有 $c\epsilon/2$ 的模下界，得到整个逆及所述上盖。

记 $V_\pm(\epsilon)=\sum_{a=0}^h(\pm\epsilon A)^a/a!$。各多项式仅在外部权上使用。则
$$
      \partial_\epsilon F_\epsilon=[F_\epsilon,A]+O(\epsilon^h),
       \qquad
      \partial_\epsilon G_\epsilon=[G_\epsilon,A]
                          +G_\epsilon\,O(\epsilon^h)\,G_\epsilon .
$$
$F_\epsilon$ 有有界的一次对易，逆矩阵的对易可对其酉共轭族微分得到。对
$$
        Y_\epsilon(z)=N^{-h-1}V_+(\epsilon)
                      G_\epsilon V_-(\epsilon)N^{-h-1}
$$
求导，左右多项式的导数主项正好抵消逆的对易子，余项从多项式求导最多付 $C\epsilon^h$ 乘一次逆，从中间项最多付 $C\epsilon^h$ 乘两次逆。逐次对 $z$ 求导只增加逆的次数，故
$$
                  \|\partial_z^a \partial_\epsilon Y_\epsilon(z)\|
                           \le C_a \epsilon^{h-2-a},
                              \qquad a\le s.
$$
在 $\epsilon=0$ 可积且对闭半带一致。由大到小积分，所有这些导数在边界连续，开半带内极限恰为 (3) 左端及其导数。下半平面由伴随即得。此处的有限 Taylor 展开只用有界对易，没有要求实际的指数 $e^{\epsilon A}$ 有界。

## 从边缘值读质量谱

对任意紧内段，(3) 及谱反演给 $N^{-h-1}$ 值域中的向量在该段内有连续谱密度。其值域稠密，故 $F$ 在这段上纯绝对连续。将此结论限制在 $|\mathbf P|<1$ 的子空间，得到原质量同样的绝对连续性。若在某个 Lebesgue 零测质量集合上原空间有非零投影，则由[每个真动量的同一测度类](all-fiber.md)可在此开动量球内得到非零投影，矛盾。取可数个这样的内段覆盖 $\mathcal T_\sigma$ 的补。余下闭可数集只可能带原子，故 (1) 成立。

此外若 $g(H,\mathbf P)$ 光滑紧支，真实动量支在 $|\mathbf P|<1$ 且所读质量在上述恒等区以内，则可在 (3) 读
$$
        N^{-h-1}\overline g(H,\mathbf P)
              (\mathfrak m-z)^{-1}g(H,\mathbf P)N^{-h-1}
 \tag{4}
$$
及至 $s$ 阶的边界导数。只需将多项式的外侧权改为 $g N^{-h-1}$，按[局部乘子 (2)](word.md)仍有同样的 $A$ 幂上盖。任意给定紧动量球可在起初扩大 $w=0$ 的范围。 (4) 是全空间的位置加权估计，尚未直接给出固定总动量的边界算子。
