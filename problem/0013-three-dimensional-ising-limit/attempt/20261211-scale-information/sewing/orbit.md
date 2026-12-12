# 读完每个小胞的翻号镜像轨道后，跨格距判据只剩每胞一个符号

ising-04，Lacia。采用[未加场站 (1)–(4)](site.md)、[双格距比较 (8)–(9)](comparison.md)及所列同题候选输入。模型为三维最近邻、单位耦合、精确临界、零场、无限体积自由态。这里回到三维体阵列，胞心不共一条轴。所用极稀疏几何允许单独指定每个胞的站镜。下文全是数学试验，未运行阵列。

## 固定任意局部轨道

严格沿用[站稿](site.md#指定原格表)的半径 $R\le S$、$H=\lceil e^S\rceil$、$D=S$、$N\asymp S/c_H^2$、$t=1/(2N c_H)$ 及两类共 $2N$ 个中心。将胞序与类别合成一个下标 $i$，$L_i=R$ 或 $S$，$\zeta_i=1$ 或 $-1$。每胞取中心为 $y_i$、半宽 $r_i=2 S L_i$ 的最大范数格盒，含两个被读站和本胞实势 $A_i$。写
$$
         Y_i=\sigma_{y_i^+}+\sigma_{y_i^-},\qquad
         Y=t\sum_i\zeta_i Y_i,\qquad T=\sum_i A_i .
$$
在本胞内取自旋翻号合过中心的第一坐标站镜 $J_i$。$A_i$ 对它不变，$Y_i$ 对它变号。记 $\mathcal O_i$ 为**本胞全部自旋图样**模去 $J_i$ 的轨道，$\mathcal O=(\mathcal O_i)_i$。一个轨道有两个取向，因为站镜上有自旋而 $J_i$ 必翻转它。$\mu_i$ 为该轨道的原边际，$P$ 为未倾斜原律。各个轨道表 $\omega$ 都有正概率。

令 $\ell$ 为原格远磁泛函，单位取 $\ell(\sigma_x)=1$。对任意给定轨道表，置
$$
 \begin{aligned}
   F_i^\omega&=\mathbf1_{\{\mathcal O_i=\omega_i\}}/\mu_i(\omega_i),
             \qquad q_i(\omega_i)=\ell(F_i^\omega Y_i),\\
   M_i&=|Q_{r_i}(y_i)|^{-1}\sum_{x\in Q_{r_i}(y_i)}\sigma_x,\qquad
                     Z_\omega=t\sum_i\zeta_i q_i(\omega_i) M_i .
 \end{aligned}
$$
$Z_\omega$ 的二次范数取在独立于轨道选择的原律 $P$ 上。记
$$
      V(\omega)=\operatorname{Var}_P(Y\mid\mathcal O=\omega).
$$
给定 $\omega$ 后，$Y$ 只读每个胞余下的一个取向符号。由于 $T$ 已确定，真实倾斜与未倾斜的条件律完全相同。

存在 $\kappa>0$，对所有充分大的 $S\ge R$ 及任何轨道表一致有
$$
 \boxed{\begin{aligned}
   \left|\frac{P(\mathcal O=\omega)}{\prod_i\mu_i(\omega_i)}-1\right|
            +|E_P(Y\mid\mathcal O=\omega)|&\le C e^{-\kappa S},\\
         |V(\omega)-\|Z_\omega\|_{L^2(P)}^2|&\le C/S .
 \end{aligned}}                                                     \tag{1}
$$
第一行对极稀有图样也成立。第二行用整胞的**平均自旋**作参照，避免罕见轨道的远磁荷过大而产生虚假的对角误差。

## 从独立轨道预测条件方差

任取本胞轨道上的概率 $\alpha_i$，用乘积律 $\nu=\bigotimes_i\alpha_i$，令
$$
     \bar q_i=\alpha_i(q_i),\quad
       \bar Z=t\sum_i\zeta_i\bar q_i M_i,\quad
                m=\|\bar Z\|_{L^2(P)} .
$$
则有绝对常数 $C,c>0$ 使
$$
 \boxed{\quad
        \nu\{|\sqrt V-m|> C/\sqrt S+u\}\le 2 e^{-c S u^2}
                                         \qquad(u\ge0).
       \quad}                                                       \tag{2}
$$
故对任意其它轨道联合律 $\lambda$，
$$
       E_\lambda(\sqrt V-m)^2
                  \le C[1+\operatorname{Ent}(\lambda\mid\nu)]/S .
                                                                    \tag{3}
$$
此处允许 $\alpha_i$ 与 $R,S$ 一起改变。

特取 $\alpha_i$ 为单胞原律按 $e^{A_i}$ 归一化的轨道边际。旧有的 [站稿 (4)](site.md#在每一对端点只读两个自旋)即给
$$
               \bar q_i=\ell(Y_i e^{A_i})/E_P e^{A_i},
                \qquad |\bar q_i|\le C.
$$
由 (1) 第一行，整表真倾斜的轨道律与该乘积律之比也在 $1\pm C e^{-\kappa S}$ 内。记这一整表真轨道律为 $\nu_T$。则
$$
 \boxed{\qquad
      \text{完整 C}\quad\Longleftrightarrow\quad
       \lim_{R\to\infty}\sup_{S\ge R}
                \operatorname{med}_\nu V=0 .
       \qquad}                                                      \tag{4}
$$
可换成 $\nu_T$，亦可换成任意 $\operatorname{Ent}(\lambda\mid\nu)=o(S)$ 的轨道律，后一条件取相同双极限的一致意义。中位数可取任意固定非端点分位数，或改为 $E_\lambda V$。若 C 失败，在某列 $S\ge R^2$ 及某固定 $\delta>0$ 下，$\nu(V<\delta)\le C e^{-c_\delta S}$。在这个试验中，异常方差不可能只由一小批罕见轨道支付。

## 一处外投影的估计

以下 $g_s=\sqrt{G(0,se_1)}$，$a,b$ 为滑动幂，$1/2<a\le b<3/4$。对任一出现的胞子表，按[双格距稿](comparison.md#两种局部半径使用同一个乘积展开)用 $\rho_i$ 表在宏观单位下至其它出现胞的最近距离与一的较小值，单胞取一。总有 $\rho_i\gtrsim1/n$，$n=N^{1/3}$。用 $\Pi_i$ 表条件到半宽 $c_0 H\rho_i$ 的本胞同心盒外部，$c_0$ 固定充分小，使多个盒互离且无最近邻边相接。置 $\tau_i=r_i/(H\rho_i)$。因 $n\lesssim S^{1/3}H^{2b/3}$，有 $\tau_i\le C e^{-\kappa_0 S}$。常数中可以适当减小正指数以吸收 $S$ 的任意固定次幂。

省略 $F_i^\omega$ 的上标。由[镜奇背景 (4)](paired.md#只对纯背景用镜奇幂)同一证明，因 $F_i$ 是 $J_i$ 不变且 $E F_i=1$，对某 $\eta>0$，
$$
       \|\Pi_i(F_i-1)\|_\infty
             \le C \tau_i^\eta (g_{H\rho_i}/g_{r_i})^2
             \le C e^{-\kappa S} N^{-1}\rho_i^{-2b}.                 \tag{5}
$$
末步用 $N c_H^2\asymp S$、$c_H\asymp g_H$ 和 $1/g_{r_i}\le C S^{2b}$。这里只投影一枚 $J_i$ 不变的读数，各格壁上的中心不需要同一张镜面。

另一方面 $E(F_iY_i)=0$，$E|F_iY_i|\le2$。由[有号图样 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)，
$$
          |q_i|\le C/g_{r_i},\qquad
            E M_i^2\le C g_{r_i}^2,\qquad \ell(M_i)=1 .
$$
中项用二点行和。故 $F_iY_i-q_i M_i$ 是均值和远磁荷均为零且一次范数有界的读数。再由同一有号投影，
$$
 \begin{aligned}
   t\,\|\Pi_i(F_iY_i-q_i M_i)\|_\infty
       &\le C t\tau_i^\eta g_{H\rho_i}/g_{r_i}
        \le C e^{-\kappa S}N^{-1}\rho_i^{-2b},\\
   t\,\|\Pi_i(F_iY_i)\|_\infty+
     t\,\|\Pi_i(q_i M_i)\|_\infty
       &\le C t g_{H\rho_i}/g_{r_i}
        \le C S^{2b}N^{-1}\rho_i^{-2b}.
 \end{aligned}                                                      \tag{6}
$$
在 (6) 中使用 $N t c_H=1/2$，第二行暂保留多项式损失。

## 全体积求和

对 $E_P\prod F_i$ 展开 $F_i=1+(F_i-1)$。每个出现子表用自己的互离缓冲，在给定全部缓冲外自旋后作条件独立。由 (5) 和[最近距离求和 (9)](comparison.md#不同密度的最近距离)，非空部分的绝对和为 $O(e^{-\kappa S})$。这给 (1) 的密度估计。

对 $E_P(Y\prod F_i)$ 指定一处读 $t\zeta_i F_iY_i$，其它处才按上式展开。只有这一处出现时均值为零。若另有至少一处出现，便可用 (5) 吸收 (6) 第二行的 $S^{2b}$。子表大小为 $k$ 时指定这一处至多多付 $k$，求和仍为 $O(e^{-\kappa S})$。除以原密度给 (1) 的条件均值。

二次矩的同胞项在条件下直接用 $|Y_i|\le2$，总量至多 $8 N t^2=O(1/S)$。异胞项指定两处，若还有其它出现胞，仍可用任一份 (5) 吸收两处高出的多项式。多付至多 $k(k-1)$，最近距离上盖仍可求和。因此只需算
$$
              t^2\sum_{i\ne j}\zeta_i\zeta_j E_P(F_iY_i F_jY_j).
$$
逐处换成 $q_i M_i,q_j M_j$，由 (6) 首行和第二行，合计误差 $O(e^{-\kappa S})$。在除回总密度时，这个双和即使用粗上盖也至多 $C S^{4b}$，故误差仍指数小。补回参照量的对角，因 $q_i^2 E M_i^2\le C$，费用仍为 $O(1/S)$。减去条件均值平方即得 (1)。

## 集中和判据

把 $Z_\omega$ 看成 $L^2(P)$ 中的向量。独立选轨道时，各个中心化向量交叉内积的期望为零，故
$$
        E_\nu\|Z_\omega-\bar Z\|_2^2\le C Nt^2\le C'/S.
$$
改动任一轨道至多改变该差的范数 $C t$，因为 $|q_i|\|M_i\|_2\le C$。逐胞揭示的 Doob 鞅差每步条件范围长度至多 $C t$。用有界变量的指数矩上盖再优化即有
$$
     \nu\{\|Z_\omega-\bar Z\|_2>C/\sqrt S+u\}\le e^{-c S u^2}.
$$
由反三角不等式和 (1) 的平方根得 (2)。以充分小的 $c'>0$ 有 $E_\nu e^{c'S(\sqrt V-m)^2}\le C'$，用相对熵变分式即得 (3)。

特取所列 $e^{A_i}$ 的单胞轨道律。由 (1) 与全方差公式，
$$
      |\operatorname{Var}_T Y-E_{\nu_T} V|\le C e^{-2\kappa S}.
$$
而 $\nu_T/\nu=1+O(e^{-\kappa S})$，故由 (3)
$$
       |\sqrt{\operatorname{Var}_T Y}-m|\le C/\sqrt S .
$$
因此任意给定的 $\lambda$ 如 (4) 后所述，其 $\sqrt V$ 一致在二次均方内以 $o(1)$ 逼近 $\sqrt{\operatorname{Var}_T Y}$。由[站稿 (1)](site.md#指定原格表)即得 (4) 及反向的指数小异常概率。只取 $S\ge R^2$ 仍足够。

**缺口。** 密度之比接近一只对模去各自 $J_i$ 的资料成立。给定整份轨道后，各个取向没有被证明条件独立。$q_i$ 含一道站到外部的响应，依赖整份轨道，而 (2) 的中心仍由本胞平均 $\bar q_i$ 决定。越过这项未知响应来比较两种格距，仍需新的输入。

## 复制后可保留整个条件矩母函数

还有一项比 (2) 保留更多信息的估计。此节取 $\sup_i|\bar q_i|\le C_0$，特别包含上述 $e^{A_i}$ 的单胞轨道律。对复数 $z$ 令
$$
       \psi_\omega(z)=E_P(e^{zY}\mid\mathcal O=\omega),\qquad
                   \psi_*(z)=E_P e^{z\bar Z}.
$$
则对任意固定 $U<\infty$，
$$
 \boxed{\quad
        E_\nu \sup_{|z|\le U}|\psi_\omega(z)-\psi_*(z)|^2
                                    \le C_{U,C_0}/S .
        \quad}                                                      \tag{7}
$$
当 $\nu$ 取单胞倾斜乘积时，左侧换成 $\nu_T$ 同样成立，$\psi_*$ 也可换成 $E_T e^{zY}$。因此沿[站稿 (3)](site.md#在每一对端点只读两个自旋)的任何联合子列，给定完整轨道后的条件矩母函数在任一紧复盘上按概率一致地收敛到 $E_X e^{z X(w)}$，固定阶条件矩也收敛到相应矩。不能由此断言极限与轨道选择的单胞边际无关。

取两份独立原格 $\sigma,\tau$。用局部读数
$$
   B_i(z,z')=\sum_{\omega_i}\alpha_i(\omega_i)
     F_i^\omega(\sigma) F_i^\omega(\tau)
              e^{t\zeta_i(z Y_i(\sigma)+z'Y_i(\tau))},
   \qquad
   C_i(z,z')=e^{t\zeta_i\bar q_i(z M_i(\sigma)+z'M_i(\tau))}.
$$
记 $p(\omega)=P(\mathcal O=\omega)/\prod_i\mu_i(\omega_i)$。有恒等式
$$
    E_{P\otimes P}\prod_i B_i
       = E_\nu[p(\omega)^2\psi_\omega(z)\psi_\omega(z')],\qquad
    E_{P\otimes P}\prod_i C_i=\psi_*(z)\psi_*(z').
                                                                    \tag{8}
$$
不要求两套条件取向在给定自己轨道以外还有任何独立性。独立性只用于两份原格的测度。

对展开中任意出现的子表，用 $w_i^*=N^{-1}\rho_i^{-2b}$。由 (5)–(6)、$|Y_i|\le2$、$\|\Pi_i F_i^\omega\|_\infty\le2$，有
$$
   \Pi_i(F_i^\omega e^{t\zeta_i z Y_i})
       =1+t\zeta_i z\, q_i(\omega_i)\Pi_i M_i
                     +O_U(e^{-\kappa S}w_i^*+t^2).
$$
两份原格的外投影为乘积。乘开时两枚一阶项的积至多 $C_U S^{4b}(w_i^*)^2$，而
$$
         w_i^*\le C N^{-1+2b/3}\le C e^{-\kappa' S},\qquad
                      t^2\le C w_i^*/S .
$$
先按 $\alpha_i$ 平均，两枚一次项变为用 $\bar q_i$ 的相应项。对 $C_i$ 用 $|M_i|\le1$ 展开，得到同样的一次项。以 $\Pi_i^{(2)}$ 表给定两个外部的投影，故
$$
 \begin{aligned}
   \|\Pi_i^{(2)}(B_i-C_i)\|_\infty&\le C_{U,C_0} w_i^*/S,\\
   \|\Pi_i^{(2)}(B_i-1)\|_\infty+
     \|\Pi_i^{(2)}(C_i-1)\|_\infty&\le C_{U,C_0} w_i^* .
 \end{aligned}
$$
末行用 $|\bar q_i|\le C_0$ 和 $\|\Pi_i M_i\|_\infty\le C g_{H\rho_i}$，后者由有号投影及 $E|M_i|\le C g_{r_i}$ 得。对两个乘积同时按出现子表展开，每个子表内逐项相减，仍用[最近距离求和 (9)](comparison.md#不同密度的最近距离)。因此 (8) 两边的两种乘积期望均一致有界，且相差 $O_{U,C_0}(1/S)$。

去掉 (8) 中的 $p^2$，由 (1) 和参数换成实部后的正矩上盖，误差指数小。令 $z'=0$ 及 $z'=\bar z$，即得每个 $z$ 处二次均值上盖 $C_{U,C_0}/S$。在稍大圆周上积分后用 Cauchy 即得 (7)。$\nu_T$ 的版本由密度比和条件期望得到。实参数下的极限见站稿，对任一复紧盘的局部有界性来自实部的两个端点，故实轴唯一性给相同的整函数极限。
