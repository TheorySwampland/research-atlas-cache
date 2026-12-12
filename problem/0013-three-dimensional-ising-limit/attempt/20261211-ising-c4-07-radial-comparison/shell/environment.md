# 统一热浴从标记站看的固定时间极限

使用[统一热浴 (1)–(6)](spin.md)、[有号预测标定](calibration.md)、[双后验 (3)](metric.md)和各自的候选输入。这里不改格距，只在梯度的远端高度上取极限。额外使用 t15j [局部幂重权 (1)–(2)](../../20261211-ising-c4-05/evolution/tilt.md)、[响应比 (2)–(3)](../../20261211-ising-c4-05/evolution/ratio.md)和[换元 (1)–(4)](../../20261211-ising-c4-05/evolution/balance.md)。

## 环境空间

$\theta_i\eta$ 把 $i$ 搬到原点，因而 $(\theta_i\eta)_j=\eta_{i+j}$。置
$$
         d\widehat\gamma=a_0\,d(\rho_{2,0})_{\ne0},
                  \qquad \mathscr G_\infty=L^2(\widehat\gamma).
$$
$\widehat\gamma$ 不要求归一，环境观测 $V$ 不读取标记站自身的值。$h_i^n=D_i T^n v_i$ 也不读自身，故在所有 $\rho_{2,i}^n$ 及其局部极限下，给定其它站后该站的概率与原面相同，取连续的条件概率版本。记作 $\eta^k$ 的操作翻转 $k$ 站。由同层比值，固定 $k\ne0$ 时
$$
       c_k(\eta)=\lim_n\frac{h_0^n(\eta^k)}{h_0^n(\eta)}
              =\frac{r_{0k}(\eta^k)}{r_{0k}(\eta)},\qquad
                    |c_k-1|\le C(1+|k|)^{-p}.                    \tag{1}
$$
极限一致，$c_k$ 连续且与倒数有固定上盖。第一个等式用 $h_k^n$ 不读站 $k$。

在 $\gamma_0$ 下，令 $p_k^\flat(\eta)$ 是给定 $\eta_{\ne0,k}$ 后把第 $k$ 站改为**相反符号**的概率。定义
$$
 \begin{split}
      (\widehat P_k V)(\eta)
          &=p_k^\flat(\eta)[V(\eta)-c_k(\eta)V(\eta^k)],\\
      \widehat A&=\sum_{k\ne0}\widehat P_k .
 \end{split}
$$
$\widehat P_k$ 是 $\mathscr G_\infty$ 上的正交投影。事实上在权 $a_0\rho_{2,0}^n$ 中以 $h_0^n$ 的比值代替 $c_k$，该投影就是以 $h_0^n$ 共轭原来的 $P_{k;0}$。对连续函数用一致极限及局部弱极限通过。给定其余站后的两符号概率比由原 $\gamma_0$ 的比乘相应的 $c_k^2$，故翻号作用有界，可再按稠密性延拓。$\widehat A$ 取有限部分和的单调型极限。柱函数属于其型域，由 (1) 的平方可和。该域上的型是
$$
    \langle V,\widehat A V\rangle_{\rm form}
       =\frac12\sum_{k\ne0}\int p_k^\flat\,
                     |V-c_k V(\eta^k)|^2\,d\widehat\gamma .        \tag{2}
$$

令 $J_{0k}^{\pm}$ 为[统一热浴稿](spin.md)中 $J_{0k}$ 的两个正系数。定义
$$
 (\widehat J V)(\eta)=
        \sum_{k\ne0}\sum_{\sigma=\pm}
          J_{0k}^\sigma(\eta)\,r_{k0}(\eta^{0,\sigma})
                              V(\theta_k\eta^{0,\sigma}) .
$$
先对固定有限距离求和，以下将证明按距离截断在算子范数中有极限且自伴。于是
$$
                  \widehat{\mathcal H}=\widehat A+I-\widehat J .
$$

## 梯度的局部乘子

取 $R\to\infty$，$F_R$ 是绝对值一致有界的格读数，水平支撑半宽至多 $C R$，高度至少 $c R$。令 $f_R$ 为给定零层的预测，$x_i^R=D_i f_R$。对连续的环境函数 $V$，记
$$
   \iota_R(V)_i=\sqrt R\,x_i^R V(\theta_i\eta),\qquad
              d_R=R\sum_i E_\pi (x_i^R)^2\le C_0 .
$$
有
$$
       \|\iota_R(V)\|_{\mathscr G}^2
                    -d_R\|V\|_{\mathscr G_\infty}^2\to0 .         \tag{3}
$$
确实按 t15j [局部乘子 (2)](../../20261211-ising-c4-05/evolution/tilt.md)，乘固定半径局部观测时，归一的两份真实条件响应可换成二次重权，单站的绝对差为 $O(d_i^{-3-\delta})$，$d_i\asymp R+\operatorname{dist}(i,B)$。从两个条件协方差换成两个半差还要乘 $\kappa_i^2$，由[换元 (1)](../../20261211-ising-c4-05/evolution/balance.md)恰得到 $\rho_{2,i}$。连续系数均可先一致逼近，因 $R\sum d_i^{-3}=O(1)$。这证明 (3)。所列上盖和收敛对任何这样的读数序列成立，不要求 $F_R$ 本身有极限。

若 $Y_R\in\mathscr G$，$V\in\mathscr G_\infty$，以下写 $Y_R\to_* V$ 表存在连续 $V_n\to V$ 于 $\mathscr G_\infty$，使
$$
            \lim_n\limsup_R\|Y_R-\iota_R(V_n)\|_{\mathscr G}=0 .
$$
按 (3)，这时任意这样的连续逼近都可用，且两份收敛给混合内积差也趋零，右边仍带 $d_R$。即使 $d_R$ 趋零，该约定仍可用来写逼近。需要判定极限算子本身时，另取 $d_R$ 有固定正下盖的序列。可用高度 $2R$ 的单磁点除以 $g_{2R}$，先在自身清洁盒的壁上作有界预测。$|i|\le R$ 时，梯度与 $\alpha_i^\eta(R)$ 逐图样可比，后者的平方均值与 $R^{-3}$ 同阶，见[两段平方 (9)–(10)](../../20261211-ising-c4-05/second.md)。

## 固定距离的梯度比例

若 $|k-i|\le K$，$\zeta$ 仅在 $i$ 旁半宽 $K$ 内和 $\eta$ 不同，均为固定 $K$，则有一致的
$$
 x_k^R(\zeta)
  = r_{ki}(\zeta)\,\frac{h_i^{n_i}(\zeta)}{h_i^{n_i}(\eta)}
                             x_i^R(\eta)
        +o_K(1)\,\alpha_i^\eta(d_i),\qquad R\to\infty .            \tag{4}
$$
这里 $n_i$ 是 $d_i$ 的小固定倍。先在 $\zeta$ 上应用[标定稿 (5)](calibration.md)的同参考有序收缩，再按该稿 (3) 前的局部改动估计，把有号比值的根附近改回 $\eta$。两个根的共同参考预测除以相应半差之比由 t15j [同层比值 (2)](../../20261211-ising-c4-05/evolution/ratio.md)给出。$h_i^{n_i}$ 的改动仅涉及固定个站，其比值和倒数有固定上界，并由 (1) 及平移有一致极限。$k=i$ 时 $r_{ii}=1$。

按 (4)，将 $J$ 限在 $|k-i|\le K$ 作用于 $\iota_R(V)$，所得与 $\iota_R(\widehat J^{[K]}V)$ 的范数差趋零。这里 $V$ 连续，$J$ 的两项只填回原标记站 $i$ 的值，$h_i^{n_i}$ 不变。有限和连续。按 (3) 取 $d_R$ 有正下盖的测试序列，得环境算子及任意两截断之差的范数至多相应原算子范数，并继承自伴性。由[统一热浴 (1)–(3)](spin.md)，原算子的截断尾至多 $C\sum_{|k|>K}H_{0k}\to0$，这就给出 $\widehat J$。同时得到
$$
            Y_R\to_* V\quad\Longrightarrow\quad
                         JY_R\to_* \widehat J V .                  \tag{5}
$$

## 环境半群在固定时长的收敛

对任意固定 $s\ge0$，
$$
 \boxed{\qquad
  Y_R\to_* V\quad\Longrightarrow\quad
   e^{-s A_\circ}Y_R\to_* e^{-s\widehat A}V,\qquad
   e^{-s\mathcal H}Y_R\to_* e^{-s\widehat{\mathcal H}}V .
      \qquad}                                                      \tag{6}
$$
先取 $Y_R=\iota_R(V)$，$V$ 为固定柱函数。在 $A_i$ 中只更新距 $i$ 至多 $K$ 的站。由 (4) 的 $k=i$ 情形，任一批这样的更新后，$x_i^R$ 可用初值乘 (1) 对应的翻号比值乘积替代，误差在 $\mathscr G$ 中趋零。事实上只需在固定有限个可能的终表上用 (4)，不依赖更新次数。条件热浴转移对前后表的外部记录连续，因此
$$
   \bigoplus_i e^{-s A_i^{[K]}}\iota_R(V)_i
            \ -\ \iota_R(e^{-s\widehat A^{[K]}}V)
                  \ \longrightarrow0 \quad\text{于 }\mathscr G .
$$
右边的有限更新算子也可直接在每份外部记录下把有限热矩阵作对角共轭；比值用 (1) 的连乘，因其为有限 $n$ 比值的极限，故路径无关。

下面说明左侧的环境截断尾在 $R$ 上一致小。由[预测两站差 (1)](../../20261211-ising-c4-05/evolution/hessian.md)及其证明，
$$
   |D_k x_i^R|\le C (1+|k-i|)^{-p}
                      [\alpha_i^\eta(d_i)+\alpha_k^\eta(d_k)] .
$$
不要求 $F_R$ 在竖直方向也有 $C R$ 的直径。确实在 $|k-i|\ll d_i$ 时，用[标定稿 (4)](calibration.md)证明中保留的一根振幅。否则若两根都离对方至少各自 $d_i,d_k$ 的固定倍，则用两枚不交半盒，得 $C\alpha_i(d_i)\alpha_k(d_k)$。当 $|k-i|\gg\max(d_i,d_k)$ 时，两根都靠近同一水平片，故 $|k-i|\le C'(d_i+d_k)$，常数只依赖水平片及最低高度的给定比例，因此以上各情形已足够。乘固定柱函数后，只在有限个位移多一项。利用[标定 (2)](calibration.md)，
$$
   \sum_{i,k}\beta_k^i(\iota_R(V)_i)^2\le C_V,\qquad
   \sum_{i,k:\,|k-i|>K}\beta_k^i(\iota_R(V)_i)^2
                      \le C_V\sum_{|z|>K} H_{0z}
$$
对 $K$ 大于柱宽成立。于是在[统一热浴 (6)](spin.md)去掉原格截断，环境侧用 (2) 的单调型极限。这证明 (6) 第一项。再以稠密性处理一般 $Y_R$。

第二项用 (5) 和第一项，对 $I-J$ 的有序积分级数逐项通过。为说明带 $\to_*$ 的积分收敛，可对一项时间积分的平方范数展开两份时间变量，对它和任意连续测试的配对展开一份时间变量。固定所有时间时，混合内积与环境内积乘 $d_R$ 的差由 (3)、(5) 和第一项趋零。所有算子在有界时间有统一上盖，故可按支配收敛取积分。再用环境侧积分向量的任意连续逼近即可。整个级数由阶乘尾控制。取 $d_R\ge c_0$ 的序列，(6) 与原格压缩性还给出 $\widehat{\mathcal H}\ge0$。

## 至多一个调和方向

$\widehat{\mathcal H}$ 的零空间至多一维。若 $V$ 为实核向量，按 (2)，$|V|$ 的每项平方上盖于 $V$ 的对应项，且 $\widehat J$ 保正，故 $|V|$ 仍在核。证明任意非零非负核向量 $V$ 几乎处处严格正即可，因为实核向量的正负部也在核，两个正交非零实核向量就不可能存在。

取 $V\ge0$ 及 $g_n(t)=(1-nt)_+$。$g_n(V)$ 属于 (2) 的型域，因 $g_n$ 为 Lipschitz，且
$$
        |g_n(ct)-c g_n(t)|\le |1-c|\quad(c>0,t\ge0).
$$
用它测试核方程。环境微分中每项的乘积
$$
    (V-c_k V')\,[g_n(V)-c_k g_n(V')],\qquad V'=V(\eta^k)
$$
的正部至多 $|V-c_k V'||1-c_k|$，因为换成 $g_n(c_k V')$ 后该项非正。这个上盖按 (1)、(2) 及 Cauchy 对全部 $k,\eta$ 可积。$g_n(V)$ 在二次空间趋于 $\mathbf1_{\{V=0\}}$。故以反向 Fatou 取上极限，(2) 的极限上盖非正，仅有一端为零时该项严格负。$I$ 的混合项极限为零，$-\widehat J$ 的混合项极限非正。因和始终为零，每一站翻号都不能以正概率跨过零集。

$\rho_{2,0}$ 及 $\widehat\gamma$ 的有限翻号都保持零测集。由上述每一站不变性，零集属于完备后的尾域。具体可对可数所有有限翻号取交，使一个版本同时不变，再取逐个方片的外部版本。t15j [局部幂重权末段](../../20261211-ising-c4-05/evolution/tilt.md)给 $\omega_2$ 的近远相对混合，因而尾域平凡；$\rho_{2,0}$ 与 $\omega_2$ 等价，$\widehat\gamma$ 只省略标记站且乘有界严格正系数。于是非零 $V$ 的零集为零测。核维数断言得证。其非零性留给[下一步](ordinary.md)。
