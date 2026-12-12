# 逐位置变分在首端的一致水平切线

ising-max-04（t180），Lacia。候选。用[一致尾界 (2)](tail.md)和[逐位置 (1)](potential.md)，复用[标签变分 (1)–(5)](energy.md)（9dfe7e62）的紧支窗首根可见与基本传递。只在每份固定窗上取紧极限。结论中的误差对所有窗口一致。

## 结论

取题定实际切线任意正单位，$\mu$ 为任意有界紧支概率体密度。记
$\mathcal B_X(\mu)=\mathcal E_X(\mu,0)$，为正且有限。则
$$
        \boxed{\qquad
        \lim_{x\downarrow0}\ \sup_{X,\mu}
        \frac{\mathcal B_X(\mu)-\mathcal E_X(\mu,x)}
                             {x\mathcal B_X(\mu)}=0 .
        \qquad}                                                     \tag{1}
$$
若只准全体共用一份剂量，结论没有由此得到。这里允许每个位置用不同的正剂量倍数。

## 当变分值严格下降

固定 $0<x<1$，先固定 $X,\mu$。若 $\mathcal E(\mu,x)<\mathcal B(\mu)$，则存在一个首根前有界紧支体窗 $u$，令
$$
      s=D_\cdot J(u),\quad q=J(u),\quad A=\int s\,du,\quad
                  P=\int \sqrt{s}\,du ,
$$
有
$$
 \boxed{\qquad
    d\mu=\frac{\sqrt{s}}P\,du,\qquad x=\frac{q^2}{P^2},\qquad
    \mathcal E(\mu,x)=\frac{A-q}{P^2}\ge\mathcal B(\mu)-\frac xq .
 \qquad}                                                           \tag{2}
$$
字母 $d$ 单用时记倒剂量，$du$ 或 $d\mu$ 记密度的积分元。

确实取包含支撑的固定盒的各层二进分区，略去零质量胞，每格内只用一个常数 $d$。相应变分值递减到全变分值，因为任意有上下正界的 $d$ 可用相同上下界的二进简单函数在 $L^1(\mu)$ 中逼近，固定有界紧支体窗下的首根前可行性与代价连续。$x=0$ 也用严格可行表逼近。故在充分细分区上，$x$ 处极小值比本层首端值小固定 $\epsilon>0$。极小点来自[标签变分 (1)](energy.md)，不能在首根上，$q_n=J(u_n)\le x/\epsilon$。

在每个正质量胞 $D$ 内，$u_n=\mu/d_n$。由倒剂量的一阶条件，
$$
        d_n^2=\frac{x}{q_n^2}
                       \frac1{\mu(D)}\int_D s_n\,d\mu,
                    \qquad s_n=D_\cdot J(u_n).
$$
因此 $d_n\ge\sqrt{x}/q_n$。$u_n$ 有共同密度上盖，且 $\int d_n\,d\mu$ 有上盖，因为代价至少 $(1-x)\int d_n\,d\mu$。所以 $|u_n|$ 有正下盖。抽取有界密度的弱星极限 $u$，有 $F(u)\le1$。特征函数和磁分子收敛，若 $F(u)=1$ 则单根可见使 $q_n\to\infty$，矛盾。故 $F(u)<1$，并有 $s_n\to s$ 于支撑盒上一致。

最后一步可按 05 [点导数传递 (2)](../../20261211-ising-c4-05/zero/trace.md)同一证明。固定阶展开先去掉碰撞管，用一次固定点、紧支共同有界密度下可积的 Wick 配对上盖和远端泛函上盖。余处连续核的积分由乘积弱收敛传递，亦允许标点位置收敛。再以共同有界的整函数级数控制尾项，分母极限非零。该论证对有界密度的弱星列只用去管后分离核的连续性。由 $s$ 连续，胞均值在正质量胞上一致逼近 $s$，故 $d_n\to\sqrt{x s}/q$ 于 $\mu$ 本质一致。得到 (2)，末项由 $u$ 在 $x=0$ 可行。

若 (1) 失败，取 $x\to0$、亏量至少 $\delta x\mathcal B$ 的反面列，$\delta>0$。由 (2) 有 $q\mathcal B\le1/\delta$。反之 $P^2=q^2/x\le A|u|\le Aq$，故 $A/q\to\infty$。[一致尾界 (2)](tail.md) 给
$$
           q\mathcal B\ge q\mathcal E
                    =(1-q/A)\,\frac{q A}{P^2}\longrightarrow\infty .
$$
矛盾。

## 有界荷的支撑平面

设 $F_X(f)\le1$，$J_X(f)=q<\infty$，$\alpha$ 是非负有限测度，绝对连续于 $f$，$\alpha(1)=1$。设
$$
        \int w\,d\alpha\le(1+\delta)F_X(w f)
            \qquad (0\le w\in L^\infty).
$$
则存在模型函数 $\omega(t)\to0$ 使
$$
 \boxed{\qquad
     \left(\int\sqrt{df\,d\alpha}\right)^2
                         \le \omega(\delta)\,J_X(f).
 \qquad}                                                          \tag{3}
$$
左侧是关于共同支配测度的平方根密度乘积之积分再平方。先让 $d\alpha/df$ 有界，记左侧 $m$，取 $d\mu=\sqrt{df\,d\alpha}/\sqrt m$。任意 $u=\mu/d$ 可写作 $wf$。若 $F_X(u)<1$，则 Cauchy 给
$$
          \int d\,d\mu=\frac1m\int_{\{w>0\}}\frac{d\alpha}{w}
                                     \ge\frac1{m(1+\delta)}.
$$
以 $f$ 作上侧试验（在 $\mu$ 不碰处可先限制到它的支撑密度为正处），得 $\mathcal B(\mu)\le1/m$、$\mathcal E(\mu,x)\le1/m-x/q$。相应 $d=d\mu/df$ 无正下界时取 $\max(d,\epsilon)$ 再送零，$J$ 只会更小。由 (1) 对任意小 $x>0$ 有
$$
               m/q \le \delta/x+o_{x\downarrow0}(1).
$$
先取 $x=\sqrt{\delta}$。一般 $\alpha$ 先把密度截顶并重新归一，近似损失可任意小，随后取极限。此处右侧是本表的真实荷，没有用单一排名的磁留数。
