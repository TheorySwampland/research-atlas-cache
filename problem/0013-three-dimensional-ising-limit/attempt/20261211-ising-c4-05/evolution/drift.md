# 单磁径向频率不能集中在有界长度的集合

**ising-05 子研究，Lacia 的条件证明。** 采用[标记能量的检测 (1)–(6)](lift.md)、[固定幂费用 (2)–(3)](../sector/power.md)、t16x [移动纵带 (1)–(8)](../../20261211-ising-kac-fold/path/strip.md)、[单磁径向频率 (3)–(5)](../speed/escape.md)及所列全部前件。固定一枚题定实际切线。这里只讨论具备所列输入的单磁扇区。同端[任意小方片 (1)](../sector/sparse.md)以对数换元和对偶测试给出平行的原子部分证明，可处理总片数约束。本页先用线性换元保留带标记的叠加，再转到单磁的动量射线。

## 结论

沿用[单磁稿](../speed/escape.md)的磁质量测度 $\rho$、内部嵌入 $J$、单点梯度等距 $W_p$。设 $f\in L^2(ds\,d\rho)$，$s>0$，
$$
          T_R f(s)=W_{Rs} f(s,\cdot),\quad R\to\infty .
$$
在 $s\le0$ 补零，帽为 $s$ 的酉 Fourier 变换。内部位置概率写 $\mu$，$\mu_{\rm df}$ 为其无原子部分，$w_u=\mu(\{u\})$。有共同常数 $0<c\le1$ 和正整数 $P$，令
$$
     D_*(\mu)=\mu_{\rm df}(\mathbb R)+c\sum_{u:w_u>0}w_u^{P+1},
       \qquad d_*(f)=\int_0^\infty
                       \langle J f(s),D_*(\mu)J f(s)\rangle ds .
$$
存在同一切线上与 $f$ 无关的 $M_R\to\infty$，使
$$
 \boxed{\quad
    \liminf_{R\to\infty}\,
       \inf_{\substack{E\subset\mathbb R\ {\rm measurable}\\ |E|\le M_R}}
              \int_{\mathbb R\setminus E}
                       \|\widehat{T_R f}(\xi)\|^2d\xi
                \ge d_*(f)>0\qquad(f\ne0).
    \quad}                                                        \tag{1}
$$
允许 $E$ 随 $R,f$ 选择，既无中心限制也无连通分量个数限制。$M_R$ 无定量速度。左边 $f$ 还可换成任意 $f_R\to f$ 于该二次空间。不要求 $D_*$ 有正的常数下盖，$c,P$ 也不要求与单磁稿完全相同。

特别对 $0<p<2$，$\int\|\widehat{T_R f_R}\|^p d\xi\to\infty$，允许单次取值无穷。若 $f_R$ 都支在同一有界 $s$ 段，则概率密度
$$
                       p_R(\xi)=
                \|\widehat{T_R f_R}(\xi)\|^2/\|f_R\|^2
$$
的微分熵 $-\int p_R\log p_R$ 也趋正无穷。另一种表述是，任意固定数目、中心任意移动的调制项，只要各自去掉调制后的 Fourier 尾一致紧，就不能在二次范数任意逼近 $T_R f_R$。

## 有限个移动纵窗

先回到真面。记 $\delta=1/(\sqrt2 R)$，$v=x/(\sqrt2\delta)=R x$。固定整数 $n\ge1$，任取 $n$ 个中心 $v_i(\delta)$，允许与 $\delta$ 有任意关系。取
$$
        S_{\delta,L}=\bigcup_{i=1}^n
                             [v_i(\delta)-L,v_i(\delta)+L].
$$
在[标记空间](lift.md#记号)按任意自由超滤取极限，定义正收缩 $Q_L$，
$$
   \langle F,Q_L F\rangle
     =\lim_{\mathcal U}
          \|\mathbf1_{S_{\delta,L}}(v)\mathcal J_\delta F\|^2 .
$$
先在带标记的有限和上用渐近等距，再延拓至全部 $\mathcal K$。这里允许 $b$ 的任意正紧带，采用递增穷尽。令 $Q_\infty=\mathrm{s}\lim_{L\to\infty}Q_L$，由正收缩递增存在。则
$$
 \boxed{\quad
        1-Q_\infty
            \ \ge\ \mathbf1_{\{w_y=0\}}+c\,w_y^P .
    \quad}                                                        \tag{2}
$$
$w_y=\lambda(\{y\})$ 为加回中心后的标记原子权。常数与中心、$n$、超滤无关。

先对无原子部分。t16x [固定倍窗 (1)](../../20261211-ising-kac-fold/path/strip.md)对每一份窗口给出的算子值测度上盖为 $\lambda_{\rm at}(dy)$。该上盖能提升到标记扩张上的 $\mathbf1_{\{w_y>0\}}$。确实对非负横窗和任意固定向量先取超极限，给出测度序。将所有乘子换成同一横分割上的阶梯函数，逐片将标量系数组合到源槽，得到对任意有限和的上盖，再按测度二次逼近。对并集求和至多 $n\mathbf1_{\{w_y>0\}}$，故 $Q_L$ 消去 $\{w_y=0\}$。再用 $0\le Q_L\le1$ 和单调极限，得 $Q_\infty\le\mathbf1_{\{w_y>0\}}$，没有在无原子结论中付 $n$ 倍。

再取 $1\le b\le2$。每个固定 $L$ 的并集满足[移动纵窗 (6)](lift.md#可删掉的集合)的假设，因为加厚后每条横片中的长度至多 $2n(L+\sqrt{l_\delta})\le l_\delta$，对充分小 $\delta$ 成立。去掉剩余区域的外端限制只会增加正能量。该式遂给
$$
       1-Q_\infty\ \ge\
             c_0\eta^m w_y\mathbf1_{\{w_y\ge\eta\}},
                       \qquad 0<\eta\le1,                         \tag{3}
$$
在该带夹取，某个整数 $m\ge0$。说明幂次。按[转移片](../sector/power.md#转移片)选固定正横频窗，设 $q\in[q_0,q_1]$、$k\in[k_0,k_1]$ 且 $0<k_0<k_1<q_0$。此段仅以 $m_{\rm phys}$ 记目标质量。在模型支撑、$w_y\ge\eta$ 时有 $a=q^2/(2b w_y)$、$m_{\rm phys}^2=q^2(1/w_y-1)$，故 $a\in[c_1,C_1/\eta]$，且
$$
     k_0^2/q_1^2 \le (k_0^2+m_{\rm phys}^2)/(2a)
                \le (k_1^2+m_{\rm phys}^2)/(2a)\le 2 .
$$
令[整轴公式](clock.md)的输出窗 $P(a,m_{\rm phys}^2)$ 在上述盒上为一，支在将各下限减半、上限加倍的盒内。这枚窗不依赖 $k$，同时将 $b_{\rm new}=(k^2+m_{\rm phys}^2)/(2a)$ 限在固定正紧段。所需转移仍在
$$
           c\le\Delta a\le C/\eta,\qquad
        c\eta\le-\Delta b\le C,\qquad |\Delta k|\le C .
$$
探测器到真面能量的比较费由[固定幂 (2)–(3)](../sector/power.md#共同截断的费用)至多是 $\eta^{-1}$ 的固定幂。在线性频率换元中，乘好缓变窗后再按 Plancherel 估卷积，算子费至多为 $C\sup_z\|M_j(z)\|\le C\eta^{-1/2}$，见[整轴实频率式 (3)](clock.md#先在实频率上换元)。$L_j$ 的绝对矩只用于固定 $\eta$ 时趋零的交换误差。各项均不依赖允许的 $n,L$，这证明 (3)。

对 $0<\eta<1$ 积 (3)，得到 $c_0 w_y^{m+2}/(m+1)$。在无原子子空间 $1-Q_\infty$ 恰为单位，且该投影约化 $Q_\infty$，故能加上 $\mathbf1_{\{w_y=0\}}$。选 $P\ge m+2$ 为整数，缩小常数即可。这个积分步骤避免要求移动窗的极限已与 $w_y$ 强交换。

最后核对 $b$ 带。$Q_\infty$ 与 $b$ 强交换，尽管 $Q_L$ 可以不交换。对带标记有限和在源作 $e^{it(b-\delta^2a)}$，它与 $e^{itb}$ 的差在每槽趋零，横位置乘子与这次真面纵移相容。得到的窗口整体平移 $\pm t$，故夹在 $L-|t|$ 和 $L+|t|$ 两者之间，送 $L\to\infty$ 即得交换。按[纵带稿的光动量换元](../sector/operator.md#光动量)，平行推进 $V(r)$ 在标记空间保留 $w_y$，并令 $\mathcal J_\delta V(r)=\mathcal J_{\delta e^r}$。把固定二幂 $b$ 带搬到 $[1,2]$，中心和宽度只按固定比例变化，仍属任意有限数目中心。超滤也允许更换，(3) 及所得 $c,P$ 不变。用 $b$ 的谱交换按半开段相加，证 (2)。

## 单磁的射线

对[单磁稿](../speed/escape.md#纵向带能量)的 $\psi(b,k,m)=\sqrt b\,\chi(k) f(b,m)$，$\|\chi\|_2=1$，取常横槽 $\iota\psi$。将 (2) 的右侧对位置标记积分，恰为 $d_*(f)$。确实无原子权给 $\mu_{\rm df}(\mathbb R)$，$w_y^P$ 再乘抽样的一份 $w_y$，加回中心只平移所有位置。$D_*$ 逐谱点严格正，因为 $\mu$ 为概率。由超滤任意性，任意固定 $n,L$ 和随 $\delta$ 移动的中心均有
$$
        \liminf_{\delta\downarrow0}
         \|\mathbf1_{\{v\notin S_{\delta,L}\}}\mathcal J_\delta
                                       \iota\psi\|^2\ge d_*(f).
$$
对每个固定 $\chi$ 先用[单磁稿 (4)](../speed/escape.md#取回一条动量射线)的真实动量换元，再用其 (5) 使 $\chi$ 的支撑收窄向零。两次误差都是**整个**二次空间的误差，故乘任意随 $R$ 移动的频带投影不增加。$s$ 的对偶变量是 $\pm R x$，换号可以吸收到中心。于是
$$
 \boxed{\quad
     \liminf_{R\to\infty}
        \inf_{\xi_1,\ldots,\xi_n\in\mathbb R}
          \int_{\min_i|\xi-\xi_i|>L}\|\widehat{T_R f}(\xi)\|^2d\xi
                                      \ge d_*(f).
   \quad}                                                         \tag{4}
$$
若下确界下盖失败，取近最小中心的违例列，即与上述允许任意中心的结论矛盾。宽度、个数在这一步仍都固定。

## 可测集合

先令 $f$ 在有界 $s$ 段有支撑。$V_R=\widehat{T_R f}$ 满足
$$
     \|V_R\|_2^2+\|V_R'\|_2^2
                 =\int(1+s^2)\|f(s,\cdot)\|^2\,ds=:C_f .
$$
对 $|E|\le M$ 和固定 $0<\alpha<1$，把 $\mathbb R$ 分成单位半开段。$|E\cap I|>\alpha$ 的段至多 $M/\alpha$ 枚。在其余段上，一维 Hilbert 值 Sobolev 不等式给
$$
   \sum_{I:\,|E\cap I|\le\alpha}\int_{E\cap I}\|V_R\|^2
          \le C\alpha\sum_I\int_I (\|V_R\|^2+\|V_R'\|^2)
          \le C\alpha C_f .
$$
应用 (4) 于占比大的所有段，再令 $\alpha\downarrow0$。于是对任意固定 $M$，(1) 的下盖成立。一般 $f$ 在二次范数内截断，$\|\mathbf1_{E^c}\widehat{T_R f}\|_2$ 关于 $f$ 一致一阶 Lipschitz，$d_*^{1/2}$ 也如此。

在 $L^2(ds\,d\rho)$ 的一列可数稠密波上，给每个整数 $j$ 选递增阈值 $R_j\to\infty$，使 $R\ge R_j$ 时前 $j$ 枚波的 $M=j$ 版本平方下盖误差至多 $1/j$。置 $M_R=j$ 于 $[R_j,R_{j+1})$。仍按上述范数连续性得 (1)，同时允许 $f_R\to f$。

## 离开所有有限频簇

令 $f_R\to f\ne0$，$C_0$ 为充分大 $R$ 时 $\|f_R\|^2$ 的一个正上盖。取
$$
          E_R=\{\xi:\|\widehat{T_R f_R}(\xi)\|^2>C_0/M_R\}.
$$
其长度至多 $M_R$。在补集上，$p<2$ 次方积分至少为 $(M_R/C_0)^{1-p/2}$ 乘该处二次质量，故发散。同样取 $E_R=\{p_R>1/M_R\}$，补集给出的熵至少是 $\log M_R$ 乘该处概率。共同有界 $s$ 支撑给 $p_R$ 一致的无穷范数上盖，故熵的负贡献一致有界。最后若候选逼近为固定 $n$ 个调制项之和，每项的去调制 Fourier 尾一致紧，先选 $L$ 使它们在各自中心外的二次范数之和小于 $\sqrt{d_*(f)}/2$，用 (4) 得逼近误差的下极限仍至少为 $\sqrt{d_*(f)}/2$。

**限制**　(1) 允许其余 Fourier 质量集中于固定或移动的集合。这里没有对 $M_R$ 给显式增长率，也未排除整个分散部分处在一次对数带内。
