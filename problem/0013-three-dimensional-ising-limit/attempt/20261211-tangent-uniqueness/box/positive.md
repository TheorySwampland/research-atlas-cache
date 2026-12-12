# 厚壳确定正场对两端极端配分的屏蔽

取[后验稿](posterior.md)的几何 $A,U,B$ 和全尺度输入。记 $v_R=R^3g_R$，$f=\lambda{\bf1}_U/v_R$ 为确定非负场。两端分别收缩为 $S,T$，在此图上施加 $f$，记两自旋的四项对数交叉比为 $L_f$。存在 $C,\alpha>0$，对 $\lambda\ge1,\ R\ge C\lambda$ 有
$$
                        L_f\le C\lambda^{-\alpha}.                    \tag{1}
$$
这也上盖未收缩图在 $f$ 下两端全部记录相对独立性的对数误差，差一个固定因子。若在两端以外另有任意非负场而两端仍互隔正距，对数交叉比在 (1) 右端固定倍以内，条件是额外场与两端也隔固定宏观距离。本页只需证明 $f$ 本身。

## 分带计价

取 $N=\lfloor\lambda\rfloor$，小时用[任意场的极端上盖 (3)](posterior.md)。与[后验稿的空带构造](posterior.md)相同，$r=\lfloor R/(KN)\rfloor$，$U_j$ 为 $N$ 道连续厚 $Kr$ 的格带，$M_j=\sum_{i\in U_j}\sigma_i$。从内到外逐带施加 $f$。记第 $j$ 带加场前的背景为 $h_j$，令
$$
        c_j=\operatorname{Cov}_{h_j}(S,T),\qquad
        a_j=\operatorname{Cov}_{h_j}(S,M_j),\qquad \rho=g_R/g_r .
$$
两端正负四种组合的概率均有统一正下界，因为施场只给中间层乘一个非负函数，四份边界条件下该区的律有双向密度比较，见[后验稿 (4)](posterior.md)。全场施毕时的 $c_*=\operatorname{Cov}_{f}(S,T)$ 也因此满足 $L_f\le C c_*$。

由 GHS，$c_j\ge c_*$。第 $j$ 带尚未施场，故[空带的分歧簇估计 (8)](posterior.md)原样适用，
$$
                     c_*\le C\rho\left\{\frac{a_j}{\epsilon v_r}
                                  +N^2e^{-c\epsilon^{-a}}\right\}.   \tag{2}
$$
这里没有使用观测鞅。令 $V_j=\operatorname{Var}_0 M_j$，零场指已经收缩两端的图。由中间层对全格的密度比较，$V_j\le C V$，其中
$$
                          \sqrt V=R^2 r g_R\asymp N^2\rho v_r .
$$
事实上，一张厚 $Kr$ 的面块上每站近距行和至多 $C r^3q_r$，远距二幂环 $l\le CR$ 只花 $C r l^2 q_l$，按相对幂下界可和至 $C r R^2q_R$。全部站数至多 $C R^2r$。

## 一小段正场保留的响应

写 $a(u)=\operatorname{Cov}_{h_j+u{\bf1}_{U_j}}(S,M_j)$，它是 $S$ 磁化的导数。若 $a_j>0$，有
$$
 \log a(u)\ \ge\ \log a_j
      -2|u|\sqrt{V_j\log(\sqrt{V_j}/a_j)} -V_j u^2 .                  \tag{3}
$$
沿用[实场三阶估计的证明](../fk/reveal.md)。两独立副本中，给出分歧集合和同号部分的符号后，$(S-S')(M_j-M_j')$ 的条件均值非负，由分歧域的零场 GKS。这使 $a(u)Z(u)^2$ 为正测度的 Laplace 变换，$Z$ 为真实配分。任意实场下 $\operatorname{Var} M_j\le V_j$ 由 [Ding–Song–Sun 推论 1.3](https://arxiv.org/pdf/2107.09243#page=2) 给出。因此 $(\log a)''\ge-2V_j$，且 $a(u)\le\sqrt{V_j}$。在正负两个方向优化二次下界给 $|(\log a)'(0)|\le2\sqrt{V_j\log(\sqrt{V_j}/a_j)}$，得到 (3)。

取 $\epsilon=N^{-\delta/2}$。若 $c_*\le N^{-\delta}$ 则已够。否则由 (2) 在 $N$ 充分大时对每个 $j$ 有
$$
          \frac{a_j}{\sqrt V}
             \ge \frac{c\epsilon c_*}{N^2\rho^2}
             \ge c\epsilon c_* N^{-1+2\delta}.
$$
从而 (3) 的对数因子至多 $C\log N$。在每带实际施加的剂量 $\lambda/v_R$ 中只取前
$$
                         u_0=\frac{c'}{\sqrt{V\log N}} .
$$
它确实不超过 $\lambda/v_R$，因为 $\sqrt V/v_R=r/R\asymp1/N$，固定常数 $c'$ 取小。由 (3)，这段内 $a(u)\ge c''a_j$。所有带上 $S$ 的磁化增量之和至多一。因此
$$
       1\ge c\sum_{j=1}^N a_j u_0
          \ge c\,\epsilon c_*\,N^{2\delta}/\sqrt{\log N}.
$$
得到 $c_*\le C N^{-\delta}$，证明 (1)。若还有所述额外正场，GHS 让 $c_*$ 只减，两端四项仍有统一下界，故同一上盖成立。

## 屏蔽的用法

在原图把整个内端钉正或钉负，读取外端任意非负事件。两种条件概率之比的对数绝对值至多 $C\lambda^{-\alpha}$，由极端表的对数超模性。也可以只在外端另加一组任意实场再取两种边界的权重比，此时共同乘子对条件律只改变归一化。把确定的厚壳场改成全负时，由全图翻号得同一结论。以下[固定边界稿](fixed.md)用正场逼近硬钉，并在传极限前处理几何半径。

## 任意幂的加强

在 $U$ 内分 $k$ 道间距固定比例的表面区间，每道只在中间三分之一施加原正场。由本页的单壳估计和[振幅乘积 (10)](mismatch.md)，原两端的对数交叉比至多为 $C_k\lambda^{-k\alpha}$。若 $R$ 只满足 $R\ge C\lambda$ 而本道的几何常数要求更大的 $R$，可先将所施强度换成 $c_k\lambda$，$c_k>0$ 充分小。两端四项有统一正下界，补齐整个正场后截断相关只降，故 (1) 可取任意固定正幂，常数依赖该幂。这里没有断言极端比本身随场强单调。
