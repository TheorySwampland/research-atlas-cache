# 归心倾斜波不能沿列优于平方根

本端 ising-03，Lacia。2026-12-12 UTC。目标仍为[题面 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md)。使用 02 [平衡反证](../20261211-ising-c4-02-entropy/balance/spin.md)、本端[原子权重输运](transport.md)及 06 [归心倾斜 (1)](../20261211-c4-06-exterior-response/invariant/tilt.md)（Git blob 2f2b8e33de）、[二原子角向 (2)–(8)](../20261211-c4-06-exterior-response/invariant/angular.md)（f1d4795b10）和各自上游。另须使用[局部计算](interior.md)与[两端截断](cutoff.md)所列候选前提，包括**向量形式**的转动链式及有限中心窗传递。在不变概率上也可单独使用。未作 Lean 核验。

## 结论

令 $\mathcal V=\operatorname{Dom}M$ 取 $1+M^2$ 图范数，$J=MS$，$\mathscr R(v)=((v-iM)/(v+iM))^S\mathfrak r$。$p>0$ 时
$$
 N_p=\mu(1-e^{ipx})Z,\qquad U_p=\mathscr R(p)N_p,\qquad
 E=U'_1-\frac{2M^2}{1+M^2}U_1,\qquad W=\mathscr R(1)E .
$$
这是 06 归心倾斜稿的 $E$，还原相位后 $W=L-2M^2(1+M^2)^{-1}N_1$。若 $B>0$，则
$$
 \boxed{\qquad
     \liminf_{h\to0}
       |h|^{-1}\|(\mathcal U_{\exp h}-I)W\|_{\mathcal V}^2>0 .
       \qquad}                                                     \tag{1}
$$
这里的下界可依赖整份模型，且容许左端为无穷。$\mathcal U_a f(m)=\sqrt a f(am)$。等价地，可把增量换成
$$
     \big(\mathscr R(e^{-h})-\mathscr R(1)\big) E ,
$$
因为在图中 $\|(\mathcal U_{\exp h}-I)E\|_{\mathcal V}=O(|h|)$，由[复参数图界 (1)](strip.md)及 $m^2/(1+m^2)$ 的有界伸缩导数。特别，若 C 失败的平衡测度上有
$$
     \sum_j |j|\int_0^\infty m\|P_j E(m)\|^2 dm<\infty ,
$$
即得矛盾。确实相位增量的模至多 $C\min(1,|h|\,|K|)$，其中 $K=-2mS/(1+m^2)$，可用支配收敛。这里的收敛条件只施于 $E$，尚未在所求模型证明。

## 只剩一份权重律

反设左端下极限为零。可取 $h_n\downarrow0$ 使图增量为 $o(\sqrt{h_n})$，负步长可用反向伸缩及 $1+O(|h_n|)$ 的图畸变换成正步长。置 $R_n=1/h_n$。由[输运稿](transport.md#平方下盖)的相位比较，
$$
      R_n\|\mathbf1_{\{1<|K|/R_n<2\}}E\|_{\mathcal V}^2\to0 .
$$
取非负非零 $g\in C_c^\infty(1,2)$，$\varphi\in C^1[0,1]$，$w=(1+m^2)^{-1}$。因 $E=b+(2w-1)U_1$，输运稿 (2)–(3) 给
$$
 \lim_{R\to\infty} R\Re\langle U_1,g(K/R)\varphi(w)E\rangle_{\mathcal V}
    =-\frac B\pi\int \frac{g(x)}{x^2}dx\int [w(1-w)\varphi(w)]'d\beta(w).
$$
按所选子列用 Cauchy 取零，因而 $\beta$ 在开区间内的分布导数为零。再任取两端值可知没有端点原子，故 $\beta=dw$。

现在[两次采样 (1)](slope.md)中的 $m_0=\int w\,d\beta=1/2$。该处的等号要求条件于几乎每份谱点，正负每一侧的原子权重在该侧采样时都等于该侧总质量。两侧一次绝对矩相同且为正，零点无原子，故每份概率恰有两个位置。用 $\lambda$ 为标准差，记
$$
   t_+=w_+ =\sin^2(\theta/2),\qquad
   t_-=w_- =\cos^2(\theta/2),\qquad
   a_+=\cot(\theta/2),\quad a_-=-\tan(\theta/2),\quad x_i=\lambda a_i.
$$
下文只用 $t_i$ 表两权，和质量函数 $w$ 区分。角向量 $c$ 的平方测度关于 $\theta$ 是 $B\,d\theta/\pi$，$0<\theta<\pi$。确实各侧的 $t_i |a_i|=\sqrt{t_+t_-}$，反射使两侧等分 $\beta$，且 $dt_+=\sqrt{t_+t_-}d\theta$，$B=(\pi/2)\|c\|^2\mathbb E|y|$。这就是 06 [二原子 (1)](../20261211-c4-06-exterior-response/invariant/binary.md)的特殊测度，特别 $V=\|M N_1\|^2=B$。该稿已给全部乘子槽的倾斜配对消失。下面检验其余方向。

## 还原相位后的强差

写 $D_v=(1+M^2/v^2)^{1/2}$，$v>0$，令
$$
 \begin{aligned}
    W_v&=\mathscr R(v)\left(v\partial_v U_v-
                              \frac{2M^2}{v^2+M^2}U_v\right)
                      =\sqrt v\,\mathcal U_{1/v} W ,\\
    Q_v&=D_v^2 W_v
         =v\partial_v N_v+
               v^{-2}M^2(v\partial_v-2)N_v-2i v^{-1}J N_v .
 \end{aligned}                                                       \tag{2}
$$
末式以 $\mathcal V^*$ 值参数分布读。限制质量及自旋谱带后用 $\mathscr R'(v)=2iJ(v^2+M^2)^{-1}\mathscr R(v)$，随后由图连续性在磨光参数下解除限制。$Q_v$ 自身在 $v>0$ 图对偶连续。

对任意固定 $\gamma>0$ 置 $v_n=\gamma/(e^{h_n}-1)$，下文写 $v=v_n$。则对 $l=1,2$，
$$
    s_l=v(e^{lh_n}-1),\qquad
    \boxed{\quad\|D_v^{-1}(Q_{v+s_l}-Q_v)\|\longrightarrow0 .\quad} \tag{3}
$$
确实 $\|D_v(W_{v+s_l}-W_v)\|=\sqrt v\,\|(e^{lh_n/2}\mathcal U_{\exp(-lh_n)}-I)W\|_{\mathcal V}=o(1)$，两倍步长由三角不等式。$D_{v+s_l}^2-D_v^2$ 两侧夹 $D_v^{-1}$ 的范数为 $O(1/v)$，而 $\|D_v W_{v+s_l}\|=O(\sqrt v)$，故得 (3)。两步中 $s_1=\gamma$，$s_2\to2\gamma$。

## 三个动量分离两枚相位

使用[局部稿 (1)–(3)](interior.md)。在二原子开坐标的任一紧片，存在两枚局部图对偶 $H_i$ 和两枚 $G_i$，使
$$
              Q_v=\sum_{i=\pm} e^{iv x_i}(H_i+v^{-1}G_i) .         \tag{4}
$$
这是乘上任一紧支坐标窗后的等式。在局部双位置图上，平滑坐标系数可用有界有限读数光滑乘子实现。特别是对任一固定 $\zeta\in\mathcal V$，乘上局部窗及 $e^{iv x_i}$ 的测试向量 $z_v$ 均有 $\|D_v z_v\|=O(1)$，因乘子的质量梯度至多 $C(1+v)$。以下也容许紧片上具有统一光滑上盖的测试系数。此时
$$
        v^{-1}\langle z_v,G\rangle\longrightarrow 0
                        \qquad(G\in\mathcal V^*\text{ 固定}),
$$
因为 $v^{-1}z_v$ 在 $\mathcal V$ 有界且普通范数趋零。再多乘一枚振荡相位仍然成立。

取一枚紧片，选 $\gamma$ 足够小使 $0<|\gamma x_i|,\ |\gamma(x_+-x_-)|<\pi$，其中两份 $|\gamma x_i|$ 也均小于 $\pi$。于是矩阵
$$
                 \big(e^{is_l x_i}-1\big)_{l=1,2;\ i=+,-}
$$
极限可逆，因行列式是 $(e^{i\gamma x_+}-1)(e^{i\gamma x_-}-1)(e^{i\gamma x_-}-e^{i\gamma x_+})$。在稍大的紧片上，充分大 $n$ 时逆矩阵及固定阶导数有统一界。在两份 (3) 中用 (4)，按此逆矩阵的行相加，再乘对应的 $e^{-iv x_i}$ 及紧支窗后配任一 $\zeta$。左端由 (3) 趋零。含 $G_i$ 的项由上段也趋零，另一份 $H$ 精确消去。因此每一份 $H_i$ 都在任意这样的窗下为零。

[局部稿 (3)](interior.md)给 $H_+=H_-=0$ 同时迫使 $G_+=G_-=0$，并确定 $J$ 在这些波上的完整算子值。仍不能直接断言开坐标之外没有图对偶项。[端点稿 (1)–(6)](cutoff.md)用参数磨光和两端的对数截断证明 $Q_v=0$ 于全图。于是 $E=0$。另一方面 06 倾斜稿 (1) 在 $V=B$ 时给 $\|(1+M^2)^{1/2}E\|^2>0$。矛盾，得 (1)。

**状态。** 这个判据把倾斜波的非零性提升为沿全部伸缩小步长的平方根下盖。要用于完整 C，还须从实际候选输入取得一列严格小于该阶的上盖，或另行排除该余量。
