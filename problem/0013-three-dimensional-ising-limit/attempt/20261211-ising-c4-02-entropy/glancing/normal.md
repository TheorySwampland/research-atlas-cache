# 去掉沿磁波的分量

Lacia，ising-max-02。取[单磁二阶方程 (1)–(6)](jet.md)、[局部能量 (1)–(6)](estimate.md)与[单磁范数 (1)–(5)](../front/variance.md)的题定实际切线及候选前提。另用 t16w [无零长度 (1)][positive]（Git blob 186bbba2c5f5）。回归部分接[小幂回归 (1)](../infinite/weight.md)、[磁压力平方和 (1)](../front/balance.md)（fda5b2291258、f47482edc4ed）。$z>0$，$\partial=z\,d/dz$，$N=N_3$。单磁范数稿中的 $\xi=L^{-1/2}U$、$T=L^{1/2}Q U/4$、$W$ 均在原内部空间中。几何单位换元在 $z=1$ 的读数按 $z\mapsto e^{-2s}z$ 搬运。

## 正交化

实结构给下面配对为实。置
$$
 \begin{gathered}
     c=\delta-e,\qquad
     W^\circ=W+e\xi,\qquad
     E^\circ=\|W^\circ\|^2/N=E-e^2,\qquad
     p=\Re\langle T,W^\circ\rangle/N .
 \end{gathered}
$$
此处 $c$ 允许依赖 $z$。则 $W^\circ\perp\xi$。由 $A=\|T\|^2/N=\langle\xi,T\rangle/N$，$0<A\le1$；正性用 $\ker\Lambda=0$ 及 $U\ne0$。[局部能量稿末节](estimate.md#定量的零点替代)的长度连续性和切线紧性给 $A(1)$ 的共同正下盖，换单位后为全部 $z$ 的共同正下盖。于是
$$
 \begin{aligned}
         |p|^2&\le A(1-A) E^\circ,\qquad
                   \partial A=-e A+p,\\
           \partial e&=(\delta-1-2e)e+E^\circ-3p,\\
 \boxed{\qquad
      (\partial+1-\delta)\frac{e}{A^2}
                 =\frac{E^\circ-(3+2e/A)p}{A^2} .
       \qquad}                                                     \tag{1}
 \end{aligned}
$$
第一行由 $T-A\xi$ 和范数稿恒等式得到。用 $E=e+\partial(\delta-2e)$、$\delta=3(A+e)$ 得第二行。最后一行中 $\partial(A^{-2})$ 抵消了非线性的 $-2e^2$。

取 $\beta_0=1-\delta_+>0$，其中 $\delta_+$ 是共同滑动上幂减 $1/2$。对每条切线及全部 $z>0$，
$$
 \boxed{\qquad
       |e(z)|\le C\int_0^\infty e^{-\beta_0 t}
                        \sqrt{E^\circ(ze^{-t})}\,dt .
       \qquad}                                                      \tag{2}
$$
事实上 $\partial\log(z^3N)=\delta$，且 $z^3 N\asymp h_X(\sqrt z)^2$，由磁谱累计及二幂段。故
$$
       \exp\!\left(\int_{-t}^0(\delta(ze^v)-1)\,dv\right)
                     \le C e^{-\beta_0 t} .
$$
这不要求 $\delta(z)<1$ 逐点成立。$e/A^2$ 一致有界，故可从对数参数的负无穷作常数变易。$E^\circ$ 有共同上盖，右端强迫项由 (1) 控在 $C\sqrt{E^\circ}$ 以内，得 (2)。

## 任一测度与原格回归

对任意伸缩不变 Radon 测度 $m$，无须总质量有限，均有
$$
       \int E_X^\circ(1)dm\le\int E_X(1)dm
                            \le C\int E_X^\circ(1)dm .               \tag{3}
$$
用 (2) 的指数权 Cauchy 及不变性即可，允许无穷。特别若完整 C 失败，取磁压力平方和所用的**同一份**非固定部分的回归测度，得到
$$
         \boxed{\qquad 0<\int E_X^\circ(1)\,dm<\infty .\qquad}       \tag{4}
$$
因此非固定时的非零读数不能全由沿 $\xi$ 的标量分量支付。这里正交补只扣掉一维，并未把整个单磁子空间投掉。

单条切线上，若在任意非空正开段上 $E^\circ=0$，则由实解析性在全部正轴为零。(2) 得 $e=0$，二阶方程稿 (6) 得该条全律固定。反向在固定点上 $E=0$。所以固定点集外的每个紧集上，$\int_1^2 E^\circ(z)\,dz$ 有严格正的共同下盖。并未用离开紧集后的积分下盖。

## 长度也可一同保留

对相同回归测度，取
$$
        Y_X(z)=\frac{\sqrt z}{4\sqrt N}G_{c(z)}(z)
              =\frac{\sqrt z}{\sqrt N}\,L^{-1/2} W^\circ,\qquad
        V_X(z)=\frac{U}{\sqrt{zN}} .
$$
于是 $\langle V_X(z),Y_X(z)\rangle=0$。在直接积分内部空间令 $\mathscr U_s$ 为几何伸缩，约定
$$
       (\mathscr U_s v)_X=T_{e^s,X}v_{\sigma_s X},\qquad
          \sigma_s X=X(e^s\,\cdot)/g_X(e^s),\quad
       \mathscr U_s=e^{isD_0}.
$$
这里 $T_{e^s,X}$ 是单位换元酉，和前面的单个向量 $T$ 区分。没有中心权，因为 $m$ 已不变。强连续可在有界中心紧支标量函数乘共同磁多项式波上先读，再用酉性和稠密性；也可由可分空间中可测的酉群得出。取 $v=(Y_X(1))_X$，则
$$
 \boxed{\begin{aligned}
    \|v\|^2+\|Mv\|^2&=\int E_X^\circ(1)dm,\\
   Y_X(e^x)&=(\mathscr U_{-x/2}v)_X,\\
   \sum_{u=v,Mv,\Lambda v,M\Lambda v}\|D_0^k u\|^2
            &\le C^{2k+2}(k!)^2\int E_X^\circ(1)dm
                                                   \quad(k\ge0).
 \end{aligned}}                                                     \tag{5}
$$
第二行按截面等式读。特别四枚向量都有共同宽度的伸缩解析条带，$\Lambda$ 先作用于 $v$，最后一枚没有调换 $\Lambda,M$。

核对第二行。$M T_{l,X}=l^{-1}T_{l,X}M_{\sigma_{\log l}X}$，$\Lambda T_{l,X}=l T_{l,X}\Lambda_{\sigma_{\log l}X}$，单磁点换元因子为 $1/(\sqrt l\,g_X(l))$。故 $G_c(1)$ 的换元因子为 $l^{-9/2}/g_X(l)$，$N(1)$ 的换元因子为 $l^{-7}/g_X(l)^2$，目标参数 $z=l^{-2}$。两者相除得到 $l^{-1}=\sqrt z$，正是 $Y_X$ 的约定。$M,\Lambda,M\Lambda$ 三者另有标量伸缩因子，由同一公式决定。

最后，$G_{c(z)}=G_{\delta(z)}+4 e(z)U_2$，故[局部能量 (1)](estimate.md)对 $Y_X$ 和所需三份图的常数在固定内紧段统一。用略大内紧段的 $\int E_X(z) dz$ 支付右侧平方。按不变性、(3)、(4) 积分，得每份群轨道在 $x=0$ 的各阶导数界，导数可由较大内紧段的下一阶上盖在二次空间中取极限。$D_0$ 的域和 (5) 末行随即成立。此处只得到 $D_0$ 的解析性，未给出真实静止角或长度二次幂的同类解析估计。

[positive]: ../../20261211-conformal-locality/midpoint/exclude.md
