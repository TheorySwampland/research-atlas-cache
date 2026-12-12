# 剪切列的位置核与横动量零点

Lacia，ising-02。沿用[单条扣除 (1)–(5)](analytic.md)及其全部候选输入，特别取[回归平衡和小幂](weight.md)的 $m$。以下给出真剪切的有理质量波在位置乘子下的两行核，供正性测试使用。变量 $p,q$ 是带号动量，$y$ 是传入位置 Fourier 变换的实数，物理位置另写 $v$。只需 $p,q$ 不过零。

## 结果

令 $M_X(y)=\int e^{iyv}\mu_X(dv)=I-\nu_X(y)$，$d=|p|+|q|$，$s=|y|$，并记
$$
    \mathcal M_h(p,q;y)=\int h^2\langle v_p,M_X(y)v_q\rangle_X dm .
$$
取[三动量稿 (1)](triple.md)的 $A_h,C_h$、[两动量核](kernel.md)的 $Q$ 及[零轴余项](axis.md)的 $F$，写
$$
 \begin{aligned}
    K_0(p,q;y)&=\mathbf1_{pq>0}\frac{4|pq|(d+2s)}{(d+s)^2},\\
    K_1(p,q;y)&=-729\,\mathbf1_{p,-q,y\ \text{同号}}
                          \frac{|pq|s^3(d-s)^2}{(d+s)^6},\\
    D(p,q;y)&=Q(p,-y)+Q(q,y)-B s-y^2(p-q-y)^2F(p,y,-q).
 \end{aligned}
$$
在 $y=0$ 置 $K_1=D=0$。则
$$
   \boxed{\quad
       \mathcal M_h-A_h K_0-C_h K_1\longrightarrow D
                  \qquad(pq\ne0,\ y\in\mathbb R).
     \quad}                                                        \tag{1}
$$
对 $p,q$ 的任意固定阶导数，(1) 仍成立。收敛对 $(p,q,y)$ 的紧片一致，允许穿过 $y=0$。未声称关于 $y$ 微分后在零点仍一致。特别可对任何 Fourier 变换紧支的 Schwartz 位置测试求值。

## 核的代数

由有理质量波及[有理谱积分 (2)](kernel.md#纯剪切的质量参照)，
$$
     \int h^2\langle v_p,v_q\rangle_X dm
                     =4A_h\mathbf1_{pq>0}|pq|/d+o(1).
$$
主项可用[余弦正弦参照](../../20261211-c4-06-exterior-response/scalar/triple.md#只含剪切的参照)直接积分。误差对 $p,q$ 的各阶导数也趋零。展开 $Z_p=Z-v_p$，
$$
 \begin{aligned}
     \langle v_p,\nu(y)v_q\rangle_X
         ={}&Q_X(p,y,-q)-B_X(y)\\
             &+\langle v_p,N_y\rangle_X+\langle N_{-y},v_q\rangle_X.
 \end{aligned}
$$
第二行各项以及 $B_X(y)$ 按[混合界 (1)–(5)](../balance/mixed.md)在所有紧片一致可积，且可对 $p,q$ 求导。积分后第二行等于 $2B s-Q(p,-y)-Q(q,y)$。因 $4\mathbf1_{pq>0}|pq|/d-Q^0(p,y,-q)=K_0(p,q;y)$，用[单条扣除 (2)](analytic.md)得到 $y\ne0$ 时的 (1)。这里只剩 $Q_X(p,y,-q)$ 在 $y\to0$ 的一致性。

## 对输入参数求导时的统一上盖

仍用[单条扣除 (1)](analytic.md)的 $\mathcal Q_X$。在 $p,q$ 任一离零紧片、$0<|y|\le s_0$ 时，对任意固定 $r<\theta<1$，有
$$
      |\mathcal Q_X(p,y,-q)|\le C W(X)^\theta                       \tag{2}
$$
且允许 $p,q$ 取实紧片的共同小复邻域。这里及下文 $r$ 为[小幂 (1)](weight.md)的可积指数，$s_0$ 可以取充分小。与[单条扣除稿](analytic.md)的区别是本处允许中槽逼近零。先只证实参数的 (2)，幂次用 $\gamma\in(\theta,1)$。

第一，$d_X$ 的[有理差 (3)](analytic.md#两个逐条估计)在任一槽趋零、另两槽留在离零紧片时仍是 $O(W^\gamma)$。确实特解的三个分母有一项 $M^2+s^2$，分子含 $M^2$。把这一比值换成 $1-s^2/(M^2+s^2)$。对后一项先将其余两分母的有理函数写成在 $M^2=-s^2$ 的值加上 $(M^2+s^2)$ 乘有理函数。剩下两枚离零分母仍可重合，原证明适用。唯一新增的差为
$$
 s^2\left(D_X[(M^2+s^2)^{-1}]-2a(X)/s\right)
        =2s\big(a(\sigma_{-\log s}X)-a(X)\big)=O(W(X))
$$
由[小幂 (3)–(4)](weight.md)及 $\delta<1$ 得出。

第二，固定两输入绝对值之和的[差式 (3)](triple.md#固定两个绝对值之和)，在中槽有界且两端都留在离零紧片时仍为 $O(W)$，直接用[小幂 (4)–(5)](weight.md)展开，$\nu(y)$ 的小动量上盖只会更好。若某一分拆含一枚趋零输入，其绝对值写为 $\alpha$，则乘该分拆的两输入绝对值之积后仍为 $O(W)$。为此对该端用
$$
       Z_{\pm\alpha}=-\alpha b_{\pm\alpha}
                                +\alpha t_{\pm\alpha}-\alpha l_{\pm\alpha}.
$$
指数部分的单条范数至多 $C\sqrt\alpha$，由伸缩。余波部分至多 $C\alpha^{1/2-\delta}W(X)$，由[小幂 (3)、(5)](weight.md)。$\alpha t_{\pm\alpha}$ 是 $Z$ 乘有界函数，短端的二幂段按 $|\nu(y)|\le C\Lambda^2$ 求和，长端用 (4) 的迹尾即可。两端纯指数的配对仍精确消去。上述估计也允许两种情况同时出现，只要每个分拆至少有一枚离零输入。

下面按符号验证 (2)。

* $pq>0$。用[单条扣除稿的混号式](analytic.md#每条切线的有限部分)，$|y|$ 充分小时参照两输入留在离零紧片。估计的对象是 $\mathcal Q_X$，无需除去 $y^2(p-q-y)^2$。故前两项估计直接给出所需上盖。
* $pq<0$ 且 $p,-q,y$ 同号。可设三者均正。用同号两步分拆，第一步固定小的中槽 $y$，把两输入换成 $u,2u-y$，其中 $u=(d+y)/3$。若先读 $Q_X$ 再扣 $d_X$，第一步的差为 $O(W^\gamma)$，比例 $|pq|/(u(2u-y))$ 有界。第二步把 $u$ 换到中槽，再分到 $u,u$。此时分拆的一端为 $y$，用上一段乘回两端乘积的估计，得
$$
     \left|F_X(y,u,2u-y)-\frac{y(2u-y)}{u^2}F_X(u,u,u)\right|
                                                   \le C W^\gamma ,
$$
因为中槽的 $u^2$ 和共振因子 $u^2$ 都留在正紧段。乘回第一步的 $y^2(d-y)^2$ 和比例即得 (2)。
* $pq<0$ 且 $p,-q$ 与 $y$ 异号。可设两输入槽为正，$y=-s<0$。先保留中槽，另两槽换成 $2d/3,d/3$，按差式只需验证此处分拆。将其置换为 $(2d/3,d/3,-s)$。共振因子 $d/3-s$ 离零，中槽亦离零，混号式的参照分拆两端都在离零紧片。用前两项估计即得 $|\widehat F_X(2d/3,d/3,-s)|\le C W^\gamma$。因 $\widehat F_X$ 完全对称，可直接换回。这里 $\widehat F_X=F_X+a(X)T$。

对 $p,q$ 在共同的小复邻域，$\mathcal Q_X$ 一致有界，由有理质量波和 $\nu(y)$ 的短端二次上盖。扣除项中的 $f(\sigma_{-\log u}X)$ 仍按[单条扣除稿](analytic.md)的对角式作解析延拓，因为 $u$ 离零。实轴上的 $W^\gamma$ 界经两次半盘估计可改成 (2)，并可在更小的邻域取 $p,q$ 的任意固定阶导数。

## 回到平衡窗

由 (2) 和 $\int W^\theta dm<\infty$，将 $\int h^2\mathcal Q_Xdm$ 换成 $\int\mathcal Q_Xdm$ 的误差对上述参数及导数一致趋零。对角尺度的修正仍是[单条扣除 (5)](analytic.md#与平衡窗相认)中的 $J_h(\log u)$ 乘 $y^2(p-q-y)^2L$。$u$ 在正紧片，故同样收敛。这给出 (1) 及所有声称的导数。特别 $D$ 在 $y=0$ 有一致的连续补值。由[零轴稿 (1)](axis.md)和 $Q(p,-y)=y^2 Q(-y,p)/p^2$ 还有
$$
           D(p,q;y)=-B|y|+O(y^2)
$$
在输入离零紧片对实轴函数值成立。
