# 两步和三步的热壳比较

沿用[高精度一次式](response.md)的 $Q,v,\delta,K,A$。取 $L=4$，$B=e^L$，$\lambda=\lambda_1$，$q=B^{-\lambda}$。令 $\varepsilon$ 是 $Q$ 的球面中心化翻号偶、立方不变空间的最低能量单位态，符号任取。该态单纯，且为标量初级，见[热首层](../../../20261211-tangent-uniqueness/shell/spectrum.md)与[热秩一](../../../20261211-tangent-uniqueness/thermal/rank.md)。单纯性也可将任意两内端和两外端的热秩一行列式上盖传到 $Q$，再用两份正交最低态测试。记
$$
      k_Q(v)=\langle O_\varepsilon(\infty)
                         O_v(e_1) O_\varepsilon(0)\rangle_Q .
$$
内外两枚 $\varepsilon$ 均用球面单位态，无磁单位因子。以下只需 $Q$ 上的三点配对。

## 端点

在 $A$ 上用 $Q$ 定义两枚报告函数
$$
          U=E_Q[\varepsilon_1\mid Y_0],\qquad
          V=E_Q[\varepsilon_e\mid Y_0],
          \qquad Y_j=N_j+K^\beta P_{t+jL}|_A .
$$
右侧定义报告时在 $Q$ 中用 $\sigma_{jL}Q=Q$，在实际场中用 $P_{t+jL}$。$\varepsilon_r$ 是把 $\varepsilon$ 保范地移到半径 $r$。两枚函数固定留在 $Q$ 的版本，换到底层实际轨道时不重新计算预测。它们一致有界，翻号偶且立方不变。对 $n=2,3$ 记
$$
       C_n^P(t)=\operatorname{Cov}(U(Y_0),V(Y_n)),
                 \qquad C_n^Q=\operatorname{Cov}_Q(U(Y_0),V(Y_n)).
$$
则
$$
    C_n^Q=e^{-\lambda} q^n+O_N(K^{-N}),\qquad
    \log\frac{C_3^P(t)}{C_2^P(t)}
            =-\lambda L+4\pi L k_Q(v)+o(\delta).                   \tag{1}
$$
对一切满足上一稿窗口要求的中心一致。这里第一式也对 $n=1$ 成立。本式是 t13s [一阶分裂 (5)](../../../20261211-tangent-uniqueness/shell/plateau/split.md)中闭环带的实际轨道版本。没有给 $P_t$ 预设任何谱。

由[球壳报告 (3)](../../choice/spectrum/ring.md)，在 $Q$ 上把 $U(Y_0)$ 投到任何固定半径 $R>e$ 的球面，结果在二次范数中为 $R^{-\lambda}\varepsilon_R+O_N(K^{-N})$。事实上 $U$ 也等于 $e^\lambda E_Q[\varepsilon_{1/e}\mid Y_0]$，用这份内侧分离的状态及壳屏蔽即可。对 $V(Y_n)$ 向 $R<B^n$ 的球面投影，结果同样为 $(R/(eB^n))^\lambda\varepsilon_R+O_N(K^{-N})$，使用半径 $e^2 B^n$ 的外代表。多留一个固定缓冲时误差可取一致范数，由球面有界传递核。于是得 (1) 第一式。

## 将虚拟分数分在两端

令 $F_{i,j}=U(Y_i)V(Y_j)$。任取光滑径向权 $\eta$，在半径 $4B$ 内为一、半径 $8B$ 外为零。沿[虚拟分数 (1)–(3)](../../choice/drift/affine/virtual.md)将报告分数按权分开。写 $\mathcal I_\eta F$ 为该稿有限部分 $I_\eta$ 引起的报告密度变化同 $F$ 的配对，不含磁单位校正；$\eta_v$ 是该稿每腿的双窗扣除常数。若 $\eta$ 在第一端为一、第二端为零，则
$$
 \begin{aligned}
     \mathscr D_v^\# F_{i,j}
        &=L_\eta(F_{i,j})+R_\eta(F_{i,j}),\\
     L_\eta(F_{i,j})
        &=\mathcal I_\eta F_{i,j}
                     -(\eta_v+4\pi c_Q(v)iL)\mathscr G_i F_{i,j},\\
     R_\eta(F_{i,j})
        &=\mathcal I_{1-\eta}F_{i,j}
                     -(\eta_v+4\pi c_Q(v)jL)\mathscr G_j F_{i,j}.
 \end{aligned}                                                       \tag{2}
$$
两行分别只在第一端和第二端出现磁接触。在 $Q$ 下同时将物理坐标缩小 $B$ 倍，按虚拟分数 (2) 的半径换元，有
$$
                       R_\eta(F_{0,3})
                     =R_{\eta(B\,\cdot)}(F_{-1,2}).                \tag{3}
$$
具体地，挖孔半径从 $u$ 变为 $u/B$，第二端的有限部分增加 $4\pi c_Q(v)L\mathscr G_2$，恰把 $3L$ 的校正改为 $2L$。因整个第二端及其邻域上 $1-\eta$ 恒一，不留其它局部权。这个等式先在磁矩核上计算，再按白噪声展开对有界报告测试成立。第一端没有接触或振幅校正。

下面用端点球面投影。对第一式在 $\eta$ 支撑之外及两外端以内取分隔球面；对第二式在 $1-\eta(B\,\cdot)$ 支撑以内及两内端以外取分隔球面。均有固定正缓冲，得
$$
 \begin{aligned}
     L_\eta(F_{0,3})&=q L_\eta(F_{0,2})
                                    +O_N(\|v\| K^{-N}),\\
     R_{\eta(B\,\cdot)}(F_{-1,2})&=q R_{\eta(B\,\cdot)}(F_{0,2})
                                    +O_N(\|v\| K^{-N}).           \tag{4}
 \end{aligned}
$$

说明带接触时的投影和费用。若虚拟权及其可有接触的一端在分隔球同一侧，另一端只作通常有界外读数。先在每个有限阶磁矩核、挖孔半径足够小时，用球面 Markov 性将另一端磁窗积换成分隔球上的条件期望。其磁腿离权有正距，不出现挖孔接触。对保留的一侧，插入给出的有号报告密度与一份球面有界读数 $G$ 配对后，一次范数至多
$$
                   C\|G\|_\infty \|v\| K^3(1+\log K).
$$
确实在固定物理大盒中按 $K^{-1}$ 小片分割，用[局部虚拟分数 (4)–(6)](../../choice/drift/affine/virtual.md)，先在含插入的小片附近再取一枚固定缓冲的局部壳。$G$ 只读局部壳之外，可在该稿给定局部壳及外报告的积分中以其上确界支付。片内对数单位改动及纯振幅导数至多花 $1+\log K$；片外未观测也可用同一界。无穷远处的插入按[远尾](../../choice/variation/report.md)用中心化偶混合，代价可和。故可先用报告的有限柱多项式验证，再用固定 $K$ 下的密度展开或有界逼近传递。具体地，若对无接触端先以有界连续柱函数逼近，投到分隔球后的误差由固定正距核界以该端一次误差控制；有限维特征函数可先按指数矩展开磁窗积。对固定 $K$，通常虚拟报告密度有任意固定阶矩，故同一逼近也给原端的配对。于是无接触端可换成其分隔球的有界预测。用前段的任意高 $K$ 幂误差支付上述费用即有 (4)。

## 中间环带的值

由 (2)–(4) 得
$$
      q^{-1}\mathscr D_v^\# F_{0,3}-\mathscr D_v^\# F_{0,2}
             =\mathcal I_{\eta-\eta(B\,\cdot)}F_{0,2}
                         +O_N(\|v\| K^{-N}).
$$
剩余权支在 $4\le|x|\le8B$，离两端有正距，故这里无有限部分或增益校正。再用前述投影将两端换成 $\varepsilon_1,\varepsilon_{eB^2}$，并把插入球面伸缩到单位。得到
$$
   \begin{aligned}
      \mathcal I_{\eta-\eta(B\,\cdot)}F_{0,2}
        &=4\pi e^{-\lambda}q^2 k_Q(v)
               \int_0^\infty[\eta(r)-\eta(Br)]\,\frac{dr}{r}
                            +O_N(\|v\| K^{-N})\\
        &=4\pi L e^{-\lambda}q^2 k_Q(v)
                            +O_N(\|v\| K^{-N}).
   \end{aligned}
$$
用[高精度一次式 (1)](response.md)，$U,V$ 在 $Q$ 下居中，换 $P$ 后各均值为 $O(\delta^{9/10})$，故相乘为 $o(\delta)$。两份协方差也只差 $O(\delta^{9/10})$，对数展开二次误差可吸收。由 $K$ 为 $\delta^{-1/10000}$ 的固定倍及 $\|v\|\le C\delta$ 即得 (1)。
