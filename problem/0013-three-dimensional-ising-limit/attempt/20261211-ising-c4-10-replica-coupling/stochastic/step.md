# 单步磁荷与确定斜率校正

设定同[跳转稿](kernel.md)与[质量稿](mass.md)。以 $i=X,Y$ 表两层，$j,l,k$ 均表整数标签。这里的 $k$ 与固定原格倍率无关。各标签只读一张表上两层自旋之和。实际表上旧奇递增读数为 $V_j$，预定的两层磁荷满足
$$
        (\ell_X(V_j),\lambda\ell_Y(V_j))=m_j c_j,\qquad
               c_j=(1-p_j,p_j).
$$
本页这些等式及全部矩均按逐次极限写。$b_{\rm old}$ 是旧表的真实体窗标准差。定义
$$
 S_{jl}=\frac{\delta E V_jV_l}{b_{\rm old}^2m_jm_l},\qquad
 B=S/q,\qquad q=1+\delta,\qquad \varepsilon=\sqrt\delta .
$$
假设
$$
        S\succeq(1-C_*\delta)cD_*c^{\mathsf T},\qquad
                  S_{jj}\le d_j+\varepsilon .                     \tag{1}
$$
$c$ 的第 $j$ 行为 $c_j$，半正定序只在有限支撑上使用。$C_*$ 为固定大数。

## 极限输入

由 t16v [规则中心的联合极限](../../20261211-tangent-uniqueness/transport/skeleton/fisher.md#同一规则表上的历史分解)，下一步空间读数为
$$
       y_j=\xi_j+\sqrt\delta Z_j,\qquad
             Z_j=\sum_i c_{ji} Z_i^{\rm field},\qquad
             E[\xi_j\otimes\xi_l]=B_{jl} I_V .                     \tag{2}
$$
$Z_i^{\rm field}$ 是相应立方拉回在小区常数空间 $V$ 上的投影，彼此独立，并独立于中心联合高斯 $\xi$。$y_j$ 对 $w\in V$ 的配对在原表上取
$$
            \frac{\sqrt\delta}{N b_R m_j}
                       \sum_{a=1}^N w(z_a)T_a V_j .
$$
这里 $z_a$ 是规则位置，$T_a$ 是同步平移。小区权与可数标签的极限说明见[原表实现](attain.md)。取[延拓稿 (4)](flux.md)的 $F_k$，新读数设为 $b_R F_k(y)/\sqrt\delta$。其两种磁荷按上述单位是 $\mathcal L_i F_k(y)/\sqrt\delta$，$\mathcal L_i$ 表插入第 $i$ 层的归一远端泛函。记
$$
       D_{jl}^{\rm G}=B_{jj}+B_{ll}-2B_{jl},\qquad
        b_k^2=\sum_l (\tau/2)^{|l-k|} D_{lk}^{\rm G}.
$$
$b_k$ 在本页仅指此噪声离差。由 (1) 扣去半正定下盖，再用对角界，
$$
 D_{jl}^{\rm G}\le C(\varepsilon+\delta^2|j-l|^2),\quad
 |B_{jj}-d_j|\le C\varepsilon,\qquad b_k=O(\sqrt\varepsilon).       \tag{3}
$$

## 分解到各行

存在行和为一的两张转移表 $P^i$，满足
$$
 \begin{aligned}
 \mathcal L_i F_k(y)/\sqrt\delta&=\sum_l m_l c_{li}P^i_{lk},\\
 P^i_{lk}
   &=E\langle\theta_{lk}(y)\rangle
    -\frac\delta6\sum_{u,v} c_{ui}c_{vi}\widehat T_i:
                      E[D_uD_v\theta_{lk}(\xi)]
                       +O(\delta^2 g_k\omega^{|l-k|}).
 \end{aligned}                                                       \tag{4}
$$
冒号在正交基下缩并三个空间槽，$\theta_{lk}=m_l^{-1}\nabla_l F_k$。$\omega$ 可在[延拓稿 (3)](flux.md)预选得任意小。给 $F_k$ 加 $m_l a_{lk}\langle y_l\rangle$ 时，$P^i_{lk}$ 两者同加 $a_{lk}$，其余项不变。

证明时令 $t=\sqrt\delta$。在 $\xi$ 处对 $F_k(\xi+t Z)$ 展开到四次，减去
$$
              t\sum_l m_l c_{li} E\langle\theta_{lk}(\xi+tZ)\rangle
$$
（第一项取 $\mathcal L_i$）。偶次项由场的对称性消失，一次项相消。三次项中混合场矩与第二项的二次展开相消，剩下的三阶张量为
$$
  \mathcal L_i[(Z_i^{\rm field})^{\otimes3}]
       -3\operatorname{Sym}(\mathbf1\otimes E[(Z_i^{\rm field})^{\otimes2}])
                       =-\widehat T_i .
$$
令第一槽归于行 $l$，即得 (4)。为把五次余项精确分行，可先在第一项中用
$$
   \mathcal L_i F_k(\xi+tZ)
    =t\sum_l m_l c_{li}\int_0^1
       \mathcal L_i \langle\theta_{lk}(\xi+t Z^{(u)}),
                                    Z_i^{\rm field}\rangle_{L^2}\,du ,
$$
$Z^{(u)}$ 只把第 $i$ 层乘 $u$。在积分中展开到三次，纯 $i$ 层二阶项带 $\int u^2 du=1/3$，另一层的纯二阶项不带该系数，得到同一式。此积分本身定义 $P^i_{lk}$，行和由 $\sum_k\theta_{lk}=1$ 精确成立。有界磁荷代表、固定阶矩与延拓稿 (3) 给所示余项。各级交换绝对可积。

## 匹配跳转

令 $D_{lk}=P^Y_{lk}-P^X_{lk}$。则
$$
 \begin{aligned}
 P^i_{l,l+r}&=P^*_r(s_l)+o(1)\tau^{|r|},\\
 D_{l,l+r}&=\delta g_l\big[K_r(s_l)+o(1)\tau^{|r|}\big].
 \end{aligned}                                                       \tag{5}
$$
所有误差一致。第一式中，用 $\xi_l$ 替换所有输入，再用 $\sqrt{d_l}W$ 替换 $\xi_l$，(3) 与延拓稿 (2)–(3) 使误差为 $o(1)\tau^{|r|}$。第二式中，(4) 的普通梯度精确相消。在二阶导数中做同样替换，并把 $c_{ui},c_{vi}$ 都换成 $c_{li}$，误差中额外保留 $g_l$，因 $g_{l+r}/g_l\le e^{Ch|r|}$。对所有 $u,v$ 求和即共同输入的二阶导数。对 $\sqrt{d_l}W$ 做两次高斯分部积分，剩下的主项为
$$
    \delta g_l\frac{(1-p_l)^2\widehat T_X-p_l^2\widehat T_Y}{6}:
            E[\nabla^2 P^{1,s_l}_r(\sqrt{d_l}W)]
                       =\delta g_l K_r(s_l),
$$
第一槽为小区输出，后两槽为导数。符号与[跳转稿 (2)](kernel.md)一致。

对每个固定的 $k$，还可用同一个 $\xi_k$ 替换所有 $\xi_u$，把参数全换为 $s_k$，而保留实际 $B_{kk}$。定义
$$
 \widetilde K_r=
      \frac{(1-p_k)^2\widehat T_X-p_k^2\widehat T_Y}{6}:
             E[\nabla^2 P^{1,s_k}_r(\xi_k)] .
$$
所得误差满足[质量稿 (8)](mass.md)，其中 $A=(2/\tau)^{1/2}$，$b_k$ 如 (3)。细节是 $\|\xi_u-\xi_k\|_2\le C A^{|u-k|} b_k$，参数误差至多 $C h|u-k|$，相对 $g$ 的误差至多 $Ch|u-k|e^{Ch|u-k|}$。对 (4) 中每一阶导数用延拓稿 (3)，可先令 $\omega$ 小到 $\omega A^4<\tau^2/16$。以 $l+r$ 为中心求 $u,v$ 及替换输入的第三个指标的几何和，至多再付 $C A^{|l+r-k|}$，而 $g_{l+r}/g_l$ 的代价只依赖 $|r|$。在共同输入处作延拓稿 (2) 的替换只有固定有限个 $r$，因余处导数恒零。故可取 $\tau_1<1/A$。

由[质量稿 (3)–(9)](mass.md)，可加确定的线性校正 $m_l a_{lk}\langle y_l\rangle$，$\sum_k a_{lk}=0$，$|a_{lk}|\le o(1)\tau^{|l-k|}$。仍用原符号，校正后 $F_k$ 保持奇性、梯度正下盖及和，满足
$$
 \begin{aligned}
 (\mathcal L_X F_k,\mathcal L_Y F_k)/\sqrt\delta&=m'_k c_k,\\
 w_{lk}&=\frac{m_l}{m'_k}[(1-p_l)P^X_{lk}+p_l P^Y_{lk}],
   \quad \sum_l w_{lk}=1,\quad \left|\sum_l w_{lk}(l-k)\right|
                                                 \le C(\delta+b_k),\\
      c'(\tau/2)^{|l-k|}&\le w_{lk}\le C'(\sqrt\tau)^{|l-k|}.
 \end{aligned}                                                       \tag{6}
$$
此处 $m'$ 由预定链 (1) 运行一步。校正后[延拓稿 (2)](flux.md)末式的零阶误差只保留 $o(1)\tau^{|l-k|}$，所有正阶导数估计不变。
