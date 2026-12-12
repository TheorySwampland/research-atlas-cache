# 含噪输入的后验协方差损失是局部迹类

ising-04，Lacia。沿用 [后验局部逼近 (1)–(6)](cusp.md) 的题定三维临界切线 $X$ 及候选输入。固定 $t>0$ 和有界开立方 $D$。模型信号为 $\sqrt t X$，先验二点记为 $\kappa=tK$，在 $D$ 上也是 Hilbert–Schmidt 积分算子。$p_D$ 是白噪声报告密度，$m_D,C_D$ 为后验均值与协方差。输入为白噪声 $Y$，或相对于它有各固定有限次密度矩的输入，特别是同层双重权。对应于确定无噪外场的结论见 [真实磁化稿 (1)](../20261211-tangent-uniqueness/rigidity/conjugate.md)，不能将白噪声当作平方可积外场代入。

## 结论

取 $b\in C_c^\infty(D;\mathbb R)$。有 $\epsilon>0$ 使给定报告后几乎必然
$$
  \boxed{\begin{aligned}
       s_j\big(M_b(C_D-\kappa)\big)&\le L_b j^{-1-\epsilon}
                                                      \quad(j\ge1),\\
       \operatorname{Tr}\big(M_b(C_D-\kappa)\big)
                                &=-\int_D b(x)m_D(x)^2\,dx .
  \end{aligned}}                                                     \tag{1}
$$
$M_b$ 是乘法，$s_j$ 按降序取奇异值。$L_b$ 有各固定有限次矩，常数可依赖 $D$。特别是普通迹，并没有要求有号实场下的协方差损失为半正定算子。对紧支在固定内部的有界可测 $b$ 亦可，先乘一枚等于一的光滑截断再取有界乘子。

记报告的对数增益得分 $B_D(b)=p_D^{-1}d\Gamma(M_b)p_D$。设 $P_n$ 为 $L^2(D)$ 上任意强趋于恒等的有限秩实正交投影，$T_n=P_n M_b P_n$，有
$$
           Y(T_n m_D)-\operatorname{Tr}(T_n\kappa)
                  \longrightarrow B_D(b)                            \tag{2}
$$
在每个固定有限次平均中成立。左边第一项在有限维中逐坐标相乘，第二项为确定数。(2) 允许投影不与先验二点算子交换。

## 先取位置正则性再取噪声导数

以下先取白噪声。令 $Z_D=m_D-\kappa Y$，后项指 Hilbert–Schmidt 核作用于白噪声。对 $D$ 内的固定小盒，[局部线性响应 (1)](cusp.md) 中将截断核换成整个 $\kappa$ 只差一项位置光滑的高斯读数。若靠近观测壁，先将截断支撑取在固定内边距的一半内，(3) 的小盒也据此缩小。故固定光滑内部截断 $b$ 后，对某个 $s_0>3/2$，在包住 $D$ 的固定环面上有
$$
               \|b Z_D\|_{L^p(\gamma_D;H^{s_0})}\le C_{p,b,D,t}
                              \quad(1\le p<\infty).                \tag{3}
$$
可以将 $1/2+\delta$ 换成任何稍小的正 Hölder 指数，通过一阶导数的分数阶差分积分得到 $s_0$。或直接用该稿 (6) 的二幂分解。

取独立白噪声 $Y'$，令 $Y_\theta=Y\cos\theta+Y'\sin\theta$。$Z_D(Y_\theta)$ 在 $L^p(\gamma_D\otimes\gamma_D;L^2(D))$ 中有任意固定阶角导数，范数对 $\theta$ 一致。具体用 [报告展开 (5)–(6)](../20261211-conformal-locality/field/base.md) 的密度和一枚插入。将混沌的每个槽送到两噪声空间的等距嵌入 $v\mapsto(\cos\theta\,v,\sin\theta\,v)$，每次微分一个槽。第 $n$ 项的 $j$ 阶导数只增加 $n^j$ 的二次范数因子。高斯混沌的固定次矩界和任一较大剂量的自配分给出可和性，包括一枚插入的 $L^2(D)$ 值版本。由 [固定盒密度负矩](../20261211-conformal-locality/stress/local.md#微分) 和 Hölder，可取商得到 $m_D$ 的结论。在 $\theta=0$ 处，
$$
    \left.\partial_\theta Z_D(Y_\theta)\right|_0
                                 =(C_D(Y)-\kappa)Y'.               \tag{4}
$$
由一枚插入的混沌导数产生二枚插入，商法则扣去均值张量积。也可先对有限维投影求导，再传上述强极限。

令 $P^{(l)}$ 取环面频率模长在 $[2^l,2^{l+1})$ 的投影，$l\ge0$，并单列常数。对向量函数 $\theta\mapsto P^{(l)}(b Z_D(Y_\theta))$，其本身的 $L^p$ 范数为 $O(2^{-s_0l})$，每个固定 $j$ 阶角导数为 $O_j(1)$。用 $j$ 个间距 $h$ 的角值插值一次导数，代价至多
$$
                  C_j(h^{-1}2^{-s_0l}+h^{j-1}).
$$
取 $h=2^{-s_0 l/j}$，$j$ 固定足够大，使 $s_0(1-1/j)>s>3/2$。按 (4) 给出的 $Y'$ 高斯线性读数先取条件二次范数，$p\ge2$ 时由 Jensen，
$$
        \left\|\,\|M_b(C_D-\kappa)\|_{\mathrm{HS}(L^2(D),H^s)}
                                     \right\|_{L^p(\gamma_D)}<\infty .
                                                                    \tag{5}
$$
这里先对每档取条件二次范数再求和，因 $s<s_0(1-1/j)$ 有严格余量。$p<2$ 由二次界足够。将算子分解为 (5) 和 $H^s$ 到 $L^2$ 的嵌入再限制到 $D$，前者第 $j$ 枚奇异值至多为其 Hilbert–Schmidt 范数乘 $j^{-1/2}$，后者至多为 $C j^{-s/3}$。乘积的第 $2j-1$ 枚奇异值至多为二者各自第 $j$ 枚之积，可由余维至多 $2j-2$ 的限制得到。这证明 (1) 第一行。

## 普通迹与确定扣项

用在 $D$ 上延零再卷积的光滑偶概率窗 $S_h$，支撑直径趋于零。取在 $b$ 邻域等于一的内部截断，(5) 先对它使用。于是
$$
         \operatorname{Tr}\big(S_h^* M_b S_h(C_D-\kappa)\big)
               \longrightarrow\operatorname{Tr}\big(M_b(C_D-\kappa)\big)
$$
在每个有限次平均成立，因有界算子的强逼近乘迹类给迹范数收敛。左边改为 $C_D+m_D\otimes m_D-\kappa$ 后趋于零，按 [接触稿 (1)](affine/contact.md) 的固定盒两点估计，或按 [中心化平方 (3)](../20261211-tangent-uniqueness/rigidity/square.md) 对真实后验再换测度。剩下均值积项强收敛，故 (1) 第二行成立。

任意有限秩对称 $T$ 满足
$$
      p_D^{-1}d\Gamma(T)p_D
        =Y(Tm_D)-\operatorname{Tr} T(C_D+m_D\otimes m_D).
                                                                    \tag{6}
$$
直接对有限坐标的混沌用 $d\Gamma(T)=Y\cdot T\nabla-\operatorname{Tr}(T\nabla^2)$，再用商法则。$T_n$ 一致有界强趋 $M_b$，所以 (6) 左侧按原混沌展开强收敛。然而即使 $b$ 支在内部，任意 $P_n$ 可将它移至边缘。为使用 (1)，还须处理全盒的迹类。下面补上这一点。

## 盒壁的处理

把 $D$ 放入一只更大的固定立方 $D'$，在 $D'$ 内用同一个模型信号，只在 $D$ 读取报告。在外部补纯噪声并将计算剂量置零。$m_D,C_D$ 仍指**未乘掩膜的**信号在 $D'$ 内的后验，两者在 $D$ 内与前文相同。对零一掩膜 $\omega={\bf1}_D$，令
$$
        Z_{D'}^\omega(x)=m_D(x)-Y(\omega(\cdot)\kappa(x-\cdot)).
$$
[局部线性响应](cusp.md) 的小盒揭示证明对该式仍适用。若小盒穿过 $D$ 的壁，只在 $I\cap D$ 揭示白噪声，[该稿 (3)](cusp.md) 中的确定积分和随机常数改正都改在此交集上。(4) 中已经允许带确定掩膜的拼接与跨界小盒。特别 $a_I$ 仍取未乘掩膜的条件均值在整个同心半盒中的平均。改正后在 $I$ 内的空间导数界只微分 $x$，从不微分掩膜。故 (3) 成立于包住 $\overline D$ 的固定内部截断。角微分 (4) 的右侧现在为 $(C_D-\kappa)M_\omega Y'$，同样只要求信号在内盒的全部固定阶插入矩。将 (5) 限制回 $D$，得到 $C_D-\kappa$ 本身是迹类，迹范数有全部固定阶矩，且有 (1) 第一行的同一严格幂。对有界 $b$ 取内区截断再放大，(1) 的迹等式因而也对整盒有界乘子成立。

现在 (6) 中 $\operatorname{Tr} T_n(C_D-\kappa+m_D\otimes m_D)\to0$，得 (2)。所有有限次平均的结果可用 Hölder 传到本页开头的输入。这里没有要求固定盒外壁趋于无穷时，整盒的迹范数保持有界。
