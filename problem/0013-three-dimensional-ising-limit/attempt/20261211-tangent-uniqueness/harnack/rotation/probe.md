# 慢权历史下读取所有固定磁极点

Lacia，t16v。用[慢权初值 (1)–(4)](slow.md)、[双楔逼近的导数和尾 (1)–(4)](family.md)、07 [固定硬点 (1)–(7)][probe]、[反向推进 (1)–(7)][small]、[原历史读数 (1)–(8)][read]及其所列候选输入。与 07 相比，这里扩大容许的**过去历史**。目标仍是对实际切线读系数。下文 $C$ 只标长度初值，$M,m,\Lambda,I$ 分别为全部内部质量、磁质量、真长度和磁嵌入。

## 结论

将[慢权稿 (1)](slow.md)的共同权适当增大，仍满足该式。取
$$
   X_i=(Y_i)_{[1/r_i]}\to X,\quad R_i=r_i^2\to\infty,\qquad
   W_i(x)=J_{Y_i}(R_i)m_{Y_i}(R_i x),\quad
        J_Y(p)=K_Y(1/\sqrt p)/\sqrt p .
$$
若
$$
 \boxed{\qquad
       \sup_i\int_{3/R_i}^1 w(x)\sqrt{W_i(x)}\,\frac{dx}{\sqrt x}
                       <\infty,\qquad}                             \tag{1}
$$
则在极限 $X$ 上，每份[慢权稿 (3)](slow.md)的初值 $C$ 都满足
$$
 \boxed{\qquad
     \langle C,A_q I[(1+m^2/q^2)^{-j}]\rangle
                      = c_* c_j(X^{[|q|]}),\qquad
                  q\ne0,\quad j=1,2,\ldots ,
       \qquad}                                                      \tag{2}
$$
其中 $A_q=\mu(e^{iqx})$，$c_*=(2\sqrt{2\pi})^{-1}$，$X^{[q]}=X_{[1/q]}$。对右端采用 07 的虚度 Taylor 系数，$A_q$ 中的位置变量与 (1) 的 $x$ 无关。

若一份非空紧双向伸缩不变切线集 $\mathcal K$ 上有 $c_j=1$ 对一切 $j\ge2$，则
$$
 \boxed{\qquad
       \lim_{R\to\infty}\inf_{Y\in\mathcal K}
               \int_{3/R}^1 w(x)
                    \sqrt{J_Y(R)m_Y(R x)}\,\frac{dx}{\sqrt x}
                       =+\infty .
      \qquad}                                                       \tag{3}
$$
这一步甚至不用 $c_1=1$。特别，过去[指数历史](frequency.md)的任何固定小值门槛最终消失，精确地说，
$$
       \lim_{R\to\infty}\inf_{Y\in\mathcal K}
           \sup_{3\le p\le R}(p/R)^\kappa D_Y(p)=+\infty
               \qquad (0\le\kappa<3/2-\beta).                     \tag{4}
$$
没有从这里断言原始 $D_Y(R)=J_Y(R)m_Y(R)$ 的点态发散。

## 大推进所需的测试族

取 07 [固定硬点 (1)][probe] 中一枚固定测试
$$
   \phi=f(b)d(a)g(k)
          \left(\sum_\nu l_\nu A_{q_\nu}
                  I[(m^2+(k-q_\nu)^2)^{-j}]
                                       -\gamma\Phi\right).
$$
取 $\gamma=\sum_\nu l_\nu q_\nu^{-2j}c_j(X_i^{[|q_\nu|]})$，$\Phi=I1$，$j=1$ 时 $\sum l_\nu=0$。末项在输出能量切断后使用，系数在实际切线上一致有界。各个 $a^n b^{-m}\phi$ 以及所需的动量多项式倍都有[测试族稿](family.md#迅速逼近的两侧测试)的两侧迅速逼近，直接来自 07 固定硬点 (4) 后的有界元段。因此这些波在真面大推进下有一致二次尾，作用一次固定 Lorentz 导数也有 $O(h)$ 的二次位置型上盖。由
$H_h^{-1}\mathcal R H_h$ 为两个固定零旋转导数的 $O(h)$ 线性组合，得[端点稿 (4)](endpoint.md)的两行。小 $\ell$ 增益先把 $\phi=b^N(b^{-N}\phi)$，旋转后只损失一次幂，余下按该稿的动量展开。$N$ 可以固定得任意大。未在 $q_\nu$ 或 $j$ 上使用一致的增长率。

故[历史端点 (3)–(5)](border.md)和[慢权稿 (4)](slow.md)适用。先把所有正负有理 $q_\nu$ 的单频测试和两频差测试、整数 $j$ 纳入慢权稿的可数表，每种频率组合只选一份合规的固定 $f,d,g$。这些测试强收敛到 $X$ 上的对应测试，依据是 [07 原读数 (6) 后][read]。取更大的共同权时与已用的权取逐点最大值。

## 传递配对

令 $r=r_i$，$G=g_{X_i}(r)$，$Z_s,\epsilon,H_h$ 如[端点稿](endpoint.md)，$I_r(h)=G^{-1}\langle H_h\phi,Z_s\rangle$。取 $h$ 从 $r^{-1+\sigma}$ 至 $r^\kappa$ 的阶段完全按 [07 原读数 (4)–(5)][read]。这段只使用 $G^{-1}\lesssim r^\beta$、$\beta<3/4$、$\|Z_s\|+Q_Y[Z_s]^{1/2}\lesssim1$、共旋后真面梯度位置导数的角权上盖和[欧氏近似][small]，未用原来的历史上盖。故 $I_r(r^\kappa)=o(1)$。其后的 $r^\kappa\le h\le\rho/\epsilon$ 用上一节及慢权稿 (4) 后的求和，得
$$
                \lim_{\rho\downarrow0}\limsup_i
                           |I_r(\rho/\epsilon)|=0 .
$$
固定 $\rho$ 的光动量去截断用慢权稿中 $(v\ell)^{-5/8}$ 的上盖和任意 $\ell^N$ 小端增益。由局部入口按 07 原读数 (7) 变成
$$
    \lim_i I_r(\rho/\epsilon)
       =\int e^{-\rho x-y^2/2}
            \langle\phi_X(x,\sqrt{\rho x}\,y),
                          e^{-\rho x\Lambda^2/2}C\rangle
                                              \frac{dx}{x}\,dy .
$$
此处长度取 $d_*=3/2$。在 $k$ 支撑上 $|k-q_\nu|$ 一致离零。磁预解窗及其有限阶参数导数有共同指数长度尾，见 [10 预解分片][residue]。$A_{q_\nu}$ 与长度对易，在 $\mathcal K_{d_*}$ 上收缩。输出窗 $d((M^2+k^2)/(2x))$ 用 t16y [长度有限传播 (2)][rest]，在 $\mathcal K_{d_*}$ 上算子范数按 $x+x^{-1}$ 至多固定次幂，且关于 $k$ 连续。点项 $d((m^2+k^2)/(2x))\Phi$ 同样由磁余弦支撑分片估计。故可先用 $f(x)$ 的快降支配，再送 $\rho\downarrow0$。调和性将 $k=0$ 的输出窗在配对中换成 $d(0)=1$，磁点项用[热源标定][entry]，得到
$$
  \sum_\nu l_\nu\langle C,A_{q_\nu} I[(m^2+q_\nu^2)^{-j}]\rangle
                      = c_* \sum_\nu l_\nu q_\nu^{-2j}
                                               c_j(X^{[|q_\nu|]}) .
$$
对 $j=1$，同 [07 原读数 (8) 后][read]，两端单项之差与非零有理频率无关，取 $q\to+\infty$ 即为零。具体左端范数上盖 $C q^{-2}h_X(q)$，其中 $h_X(q)^2=K_X(1/q)/q$，由单位预解的长度指数尾和缩回旧单位后长度除以 $q$ 得到。右端用共同系数上盖。$j\ge2$ 已可单取。将有理频率扩展到全部实非零频率，左端用长度图连续性和 $A_q$ 的强连续性，右端用 [02 系数连续性][coeff]。这给 (2)。

## 全一系数

若 (3) 失败，选有界积分的子列，再抽至 $X_i\to X\in\mathcal K$。由 (2)，对每个 $q>0$ 有
$$
       \langle C,A_q I[(d+m^2/q^2)^{-2}]\rangle
                                     =c_* d^{-2}\qquad(d>0).
$$
确实 $d=1$ 附近两边的所有 Taylor 系数相同，只用 $j\ge2$。左边按 [10 预解分片][residue] 及对参数作一次导数在割平面全纯。令 $d=q^{-2}$，得到
$$
              \langle C,A_q I[(1+m^2)^{-2}]\rangle=c_* .
$$
这与 $q$ 在 $[T,2T]$ 的平均矛盾。把 $(1+\Lambda)^{-3/2}$ 放到 $C$ 槽，反向权放到磁波槽，$A_q$ 的平均强趋零，只需 $\mu(\{0\})=0$。亦可仅对这份磁波用 t16x [单样本窄窗 (4)][dual]，先去高长度尾，再在有界长度段用普通范数。故得 (3)。

最后令 $\delta_+=\beta-1/2$，假设 (4) 左侧的上确界沿一列有界。在 $3/R\le x\le1$ 由滑动幂及
$J_Y(Rx)=J_Y(R)h_{Y_{[1/\sqrt R]}}(\sqrt x)^2$ 得
$$
     J_Y(R)m_Y(Rx)\le C x^{-\kappa-\delta_+}.
$$
因 $\kappa+\delta_+<1$，与 (3) 矛盾。特别[位移差小值](history.md)及[频率稿 (1)](frequency.md)在这一输入下均可换成最终消失。该稿 (2) 所测原始密度仍只有上密度界。

**适用范围。** 只要提供局部入口、(3) 型调和初值和相应的磁标定，此处也可按 07 的相对归一使用。若在 (1) 的被积函数中除以 $N_i\ge1$，$1/N_i\to n$，在 $I_r$、弱入口中亦同除，标定为 $n c_*$，则相同证明给 (2) 右端多一因子 $n$。$n=0$ 时不能推出 (3)。各输入均为候选。已局部复核移动截断及两次频率取限，未独立复核 07 的欧氏硬点比较或全部上游。

[probe]: ../../../20261211-ising-c4-07-radial-comparison/pole/probe.md
[small]: ../../../20261211-ising-c4-07-radial-comparison/pole/small.md
[read]: ../../../20261211-ising-c4-07-radial-comparison/pole/initial.md
[residue]: ../../../20261211-ising-c4-10-replica-coupling/orbit/residue.md
[rest]: ../../../20261211-scale-rigidity/sphere/rest.md
[entry]: ../../shell/stationary/source-dini.md
[coeff]: ../../../20261211-ising-c4-02-entropy/front/coefficient.md
[dual]: ../../../20261211-ising-kac-fold/generator/dual.md
