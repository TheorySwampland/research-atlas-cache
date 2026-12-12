# 原格圆盘平方根态的熵按周长增长

Lacia，ising-02。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。采用 t13s [任意实背景交叉比 (3) 后](../../20261211-tangent-uniqueness/box/posterior.md#任意实背景下的两组极端交叉比)、[原格整面分隔与换片](../../20261211-tangent-uniqueness/fk/projection.md#投影可以用一份非负的局部格权插入)和上游候选输入。方法借用 t13v [半壳乘积表示 (5)–(10)](../../20261211-ising-kac-fold/modular/split.md)中的二次支配，在原格直接取两份离散半壳图样相同的事件，并容许先钉住任意零层站。本页的上盖补充 12 [盘缘交换 (1)–(6)](../../20261212-ising-12-scale-flow/exchange/rim.md)对经典互信息和最大特征值的估计。

**同期结果。** 12 端[各正阶 Rényi 熵 (1)–(5)](../../20261212-ising-12-scale-flow/area.md)另以多份斜率不同的半壳给出了更强的全部正阶结论。本页保留单半壳的短证明及任意先前记录条件下的逐块量子态支配 (2)。

## 结论

取零层半径 $R\ge1$ 的圆盘 $A=I_R$ 及其补集 $C$。将零层律写作 $\pi(da,dc)$，令 $H_A$ 取盘内计数空间，$H_C=L^2(\pi_C)$ 取盘外边际二次空间。用真空矩阵及两份密度
$$
         T(a,c)=\sqrt{\pi(a\mid c)},\qquad
           \rho_A=TT^*,\qquad \rho_C=T^*T .
$$
$\rho_A$ 是[原格单盘稿](site.md#原格定义)的 $\rho$，可由换片权的期望直接计算。记 $S(\rho)=-\operatorname{tr}\rho\log\rho$，$0\log0=0$。则
$$
       \boxed{\qquad
          c R\ \le\ S(\rho_A)=S(\rho_C)\ \le\ C_0 R .
          \qquad}                                                  \tag{1}
$$
下盖用 12 的最大特征值估计。上盖不需要模群、伸缩极限或对零层矩阵有一致最小特征值的假设。虽然外记录无限，$T$ 只有有限行，全部条件密度算子也在同一有限维行张成内。

## 一枚半球直接给半阶上盖

用[半球分解 (3)](hemisphere.md#分解与跨键)，写 $T=\sum_b k_b l_b^{\mathsf T}$，标记波 $W=\sum_b m_b k_b l_b^{\mathsf T}$，其中 $k_b$ 为 $K$ 的列，$\|l_b\|=1$，$|m_b|\le1$。迹范数三角不等式和同图样概率给
$$
 \begin{aligned}
     \max(\|T\|_1,\|W\|_1)
         &\le\sum_{b=(\eta,\tau)}\|k_b\|
          =\sum_b\sqrt{\sum_a A_a(b,b)}\\
         &\le 2^{|\partial I_R|/2}
                    \sum_\eta \sqrt{\Pr(S_+=\eta,S_-=\eta)} .
 \end{aligned}
$$
最后一行以 $S_\pm$ 代相应自旋记录，求和用 $\sum_\tau\kappa(\tau\mid a,c)^2\le1$。在正半球上按高度 $h\le x_0<2h$ 分成二幂带。每带可用 $C(1+R/h)$ 个直径 $O(h)$ 的片覆盖。确实 $h<R/4$ 时整带在赤道圆的 $O(h)$ 邻域内，其余只需固定个球。总片数 $O(R)$。每片与负半球距离至少 $h$，即使给定以前各片仍有共同的赔率上盖。逐片相乘及反射给
$$
     \Pr(S_+=\eta,S_-=\eta)\le e^{C R}\Pr(S_+=\eta)^2 .
$$
故 $\|T\|_1,\|W\|_1\le e^{C R}$。这就给出 $S(\rho_A)\le 2\log\|T\|_1\le C'R$ 以及
$$
        \operatorname{tr}(\rho_A\mathbf1_{\{\rho_A<e^{-MR}\}})
                         \le e^{(C-M/2)R}.                         \tag{1a}
$$
此证明只需一个半球，不需要下文的链式估计。

## 一块额外记录的代价

以下在 $C$ 保持不动时，允许已经给定 $A$ 上任意部分记录 $H$，下文各概率都按固定的这份历史条件化。对余下全部盘内记录 $a$，取单位外向量
$$
                 u_a(c)=\sqrt{\frac{d\pi(dc\mid H,a)}{d\pi_C(dc)}} .
$$
参考律 $\pi_C$ 始终用原盘外边际。对任意已见记录 $H$，相应外状态为 $\rho_H=E[|u_a\rangle\langle u_a|\mid H]$。空历史给 $\rho_C$，见完全部盘内站则为纯态。

取尚未揭示的方块 $B$，边长 $\ell$，可含已定站但只揭示其中未定者。设其中心选为块内一站，并且以此站为心的最大范数半径 $8\ell$ 的平面方片完全在 $A$ 中。以 $b$ 表新记录。存在一个可依赖 $H,B$ 但不依赖 $b$ 的外密度算子 $\tau_H$，使
$$
                  \rho_{H,b}\le C_1\tau_H,\qquad
                     \operatorname{tr}\tau_H=1                   \tag{2}
$$
对每份 $b$ 成立，常数共同。

将未定盘内站分成 $m$ 与 $f$。$m$ 在所选中心的最大范数半径 $2\ell$ 内，含 $b$。其余为 $f$。取三维最大范数半径 $4\ell$ 的格立方表面，$y,y'$ 分别读严格正、负半壳，下半按反射标号。表面在零层的腰已由 $f,H$ 读出。固定 $H,f$，写
$$
       k_{m,c}(y)=\Pr(y\mid H,f,m,c),\qquad
                  \mu_f(y)=\Pr(y\mid H,f).
$$
因为给定零层后两半空间独立同律，
$$
 \begin{aligned}
    u_{m,f}(c)^2 k_{m,c}(y)^2
       =\frac{\Pr(dc,y,y'=y\mid H,f,m)}{\pi_C(dc)}
       =\Pr(y,y'=y\mid H,f,m)
              \frac{\Pr(dc\mid H,f,y,y'=y)}{\pi_C(dc)} .
 \end{aligned}                                                     \tag{3}
$$
最后一步是最近邻立方壳分隔，内组 $m$ 与外组 $c$ 在给出整壳后独立。已给的 $H,f$ 可分别按内、外和壳分组，不妨碍分隔。所有壳均为有限格点集，取相同图样合法。

记最右侧密度比的非负平方根为 $z_{f,y}(c)$，其二次范数为一。令 $\ell_m(y)=\sqrt{\Pr(y,y'=y\mid H,f,m)}$。由 (3) 开方再对 $y$ 求和，得到
$$
          u_{m,f}=\sum_y \ell_m(y) z_{f,y},\qquad
          \ell_m(y)\le \operatorname*{ess\,sup}_c k_{m,c}(y)
                              \le C_2\mu_f(y).
$$
末步使用实背景交叉比。$y$ 的直径 $O(\ell)$，到 $m\cup C$ 的距离至少 $2\ell$，共同给定的站只带来删站和实场。对无限 $C$ 先取有限子集再取鞅极限。因而由 Cauchy 不等式，
$$
        |u_{m,f}\rangle\langle u_{m,f}|
              \le C_2^2\sum_y\mu_f(y)|z_{f,y}\rangle\langle z_{f,y}| .
$$
右边不再含 $m$。给定 $H,b$ 后对剩余 $m$ 和 $f$ 平均。因 $B$ 到 $f$ 的距离至少 $\ell$，同一交叉比给
$\Pr(f\mid H,b)\le C_3\Pr(f\mid H)$。故 (2) 成立，$\tau_H$ 取右侧去掉 $C_2^2$ 后按 $\Pr(f\mid H)$ 的平均。若需严格在最初的有限行张成内计算，可先把 $\tau_H$ 压到此空间，迹至多一，再归一化，(2) 仍成立。

## 熵链和分块

按 (2) 和对数的算子单调性，
$$
 \begin{aligned}
      S(\rho_H)-E[S(\rho_{H,b})\mid H]
        &=E[D(\rho_{H,b}\Vert\tau_H)\mid H]-D(\rho_H\Vert\tau_H)\\
        &\le\log C_1 .
 \end{aligned}                                                     \tag{4}
$$
此处 $D$ 为相对熵，有限维支撑的包含由 (2) 自动保证。等号由展开迹，非负性可把两算子各自在自己的本征基展开，取重叠模平方为权，应用 $x\log(x/y)\ge x-y$。奇异支撑可先加正则项再去掉。单个边缘站即使不满足距离条件，也有 $\log 2$ 上盖。确实 $\rho_H\ge\Pr(b\mid H)\rho_{H,b}$，对每个 $b$ 取对 $\rho_H$ 的相对熵后平均即可。

用固定的二幂方块网格把盘切分。由足够大的方块起步，不交盘者略去，满足半径 $8\ell$ 条件的块就停止，其余继续四分，直到单站。可用块内指定角点作中心。每个被保留的边长 $\ell$ 的方块因其父块未通过，全部站距盘外至多 $C\ell$。故此层方块数至多 $C'(1+R/\ell)$，按二幂层相加共 $O(R)$ 块。允许先以有限个大块覆盖，层数至多 $O(1+\log R)$。

依任意固定顺序揭示这些块。对各次条件历史应用 (4) 或单站上盖，再按真实历史平均。左侧望远镜相加，末状态纯，初状态为 $\rho_C$。故 $S(\rho_C)\le C_0 R$。两侧非零谱相同，另一方向 $S(\rho_A)\ge-\log\|\rho_A\|\ge cR$ 用 12 [盘缘稿 (1)](../../20261212-ising-12-scale-flow/exchange/rim.md)即可。

直接后果是对任意 $M>0$，
$$
       \operatorname{tr}\big(\rho_A\mathbf1_{\{\rho_A<e^{-MR}\}}\big)
          =\operatorname{tr}\big(\rho_C\mathbf1_{\{\rho_C<e^{-MR}\}}\big)
                              \le C_0/M .
$$
这一步针对真空谱权。标记波在同一谱带上的传递还需其它输入。
