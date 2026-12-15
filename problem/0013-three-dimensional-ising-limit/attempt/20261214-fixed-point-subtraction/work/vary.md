# 在一张变动长度表上保留宏观直扫率

采用[修正项 (1)–(5)](correct.md)及[临界值 (1)–(3)](turn.md)的前件。本页先给紧支积分式，再应用于伸缩。符号 $x,y,B,\mathcal H,m,J,v$ 同修正项稿。

## 1　变动表

取光滑概率密度 $k_\alpha(s)=c_\alpha(2\cosh s)^{-\alpha}$，$0<\alpha<1/2$，另取足够小的 $\gamma>0$。写
$$
         Z(t)=1+\int k_\gamma(t-s)y(s)\,ds .
$$
由[直扫 (2)](sweep.md)有 $1\le Z(t)\le C_\gamma(1+t_+)$，且 $|Z'|\le\gamma Z$、$|Z''|\le (\gamma+\gamma^2) Z$。取 $\delta>0$ 使 $A\delta<\pi/2$，$A$ 取[修正项 (5)](correct.md)在 $|\dot u|\le u$ 时的常数。令 $\gamma(1+1/\delta)<1/2$。对 $0<\lambda<1/4$ 充分小，$z$ 在 $[0,1]$ 均匀，设
$$
    \Lambda(t)=\lambda/Z(t),\qquad a(t)=\lambda/Z(t),\qquad
    u(t,z)=\Lambda(t)(z+a(t))^{1/\delta}.
$$
上下端写作 $u_-,u_+$。$\lambda$ 可再小到 $u_+\le 2\Lambda$。这里 $a(t)$ 仅为长度参数表的下移量，与面积常数无关。有
$$
  |\partial_t\log u|\le\gamma(1+1/\delta),\qquad
  |\partial_t^2 u|\le C_{\gamma,\delta}u .
$$
故各路径符合修正项稿的条件。每个固定时刻的表密度为 $\delta u^{\delta-1}/\Lambda^\delta$。记
$$
              f_*(t,u)=v(t,u)+x(t)=rF'_{r,+}(ru),\qquad r=e^t.
$$
由 (3) 它在 $[0,y]$ 内，随 $u$ 非增。在该表上分部有
$$
       \int_0^1 u v_u\,dz
           =\delta\left[(1+a)f_*(t,u_+)-a f_*(t,u_-)
                                  -\int_0^1 f_*(t,u)\,dz\right].
$$
所以
$$
       \int_0^1(\pi v+A u v_u)\,dz
          \ge \pi[f_*(t,u_+)-x(t)]-A\delta a(t)y(t).                \tag{1}
$$
并未把 $A\delta$ 乘条带常数作为误差。正是分部的上端项把这个系数补齐。

令
$$
     H_\lambda(t)=\int_0^1 \mathcal H(e^t,e^t u(t,z))\,dz .
$$
由[修正项 (5)](correct.md)对整表积分，所有非负光滑紧支测试均满足
$$
 -\int \psi' H_\lambda
   \ge\pi\int\psi(t)[f_*(t,u_+(t))-x(t)]\,dt
       -C\lambda\int(\psi+|\psi'|+|\psi''|)\frac{1+y}{Z}\,dt.        \tag{2}
$$
所取 $\delta,\gamma,\alpha$ 都固定。此证明适用[修正项末节](correct.md)的先扰动再积分方法，因在任一固定紧段 $u_->0$。$Z$ 由原格未扰动量定义，整个扰动期间固定。

## 2　正核的导数

令
$$
                A_\lambda=k_\alpha*H_\lambda .
$$
在使用此无限卷积时只需平直半盘根的粗界
$$
       h(\{x^2+z^2<v^2,\ z<0\};0)
                        \le C(1+\log v)^2/v^2\qquad(v\ge2).        \tag{3}
$$
可用同题并行稿的半盘估计，亦见[平直粗界](half.md)。直边 $p_v$ 下方的半径 $v$ 半盘含在圆头条内，故 $0\le M(r,l)\le C(1+\log_+ r)^3$ 对 $l<r$ 成立。由此可将 (2) 的测试取为 $k_\alpha(t-\cdot)$，先乘紧支截断再取极限。$Z(s)$ 在任一单位段上的最大最小值之比一致有界，且不小于该段 $1+y$ 积分的一个固定倍数。因此
$$
 \boxed{\quad
 A_\lambda'(t)\ge
       \pi\int k_\alpha(v)\,[f_*(t+v,u_+(t+v))-x(t+v)]\,dv
                          -C\lambda .
       \quad}                                                       \tag{4}
$$
误差与考察时刻无关。注意 (4) 是一阶导数估计，仍未把它在任意长时间上积分为小量。

## 3　反向漂移的必要条件

任取 $\lambda_j\downarrow0$、$t_j\to\infty$，则
$$
 \boxed{\quad
  \liminf_j A_{\lambda_j}'(t_j)\ge0.
   \quad}                                                          \tag{5}
$$
若 $Y_{t_j}$ 与固定集保持给定正距，则下极限严格正。若 $Y_{t_j}\to Q$ 且导数趋零，则 $Q$ 固定，且
$$
 \begin{split}
   &\int k_\alpha(v)\big|f_*(t_j+v,u_+(t_j+v))-i_Q(2)\big|\,dv
                   \ \longrightarrow0,\\
   &\int k_\alpha(v)F_{\exp(t_j+v)}
           \big(e^{t_j+v}u_+(t_j+v)\big)\,dv\longrightarrow0 .
 \end{split}                                                        \tag{6}
$$
这里的 $Q$ 不要求先已共形。

证明。先在有界导数上极限的子列取 $Y_{t_j}\to X$。令 $r=e^{t_j+v}$，下文 $u=u_+(t_j+v)$。由 $F_r(ru)\le u y(t_j+v)$ 及 $Z$ 的单位段上盖知 (6) 第二行，故可再抽子列使其被积量几乎处处趋零。对任意固定 $h>0$，
$$
           f_*(t_j+v,u)\ \ge\
                     \frac{F_r(rh)-F_r(ru)}{h-u}
$$
在充分晚时成立。用[接触传递 (3)](transfer.md)先在长为 $h$ 的一翼和任一有限另一翼上取下盖，再穷尽另一翼，取有理 $h$ 的上确界。可见对几乎每个 $v$，
$$
     G(v):=\liminf_j f_*(t_j+v,u)
                            \ \ge\ e^v c_{e^v}(X).
$$
这里 $c_R(X)$ 指同一枚 $X$ 上的直扫率。$G$ 可测，(4) 和 Fatou 给 $\int k_\alpha G<\infty$。

核实此处可以在[临界值第 1 节](turn.md)用 $G$ 代替 $g(\sigma_vX)$。该节所用的输入是 $c_R(X)\le G(\log R)/R$ 在几乎每个 $R$ 成立及加权可积。所有接触费用中，原来的 $g$ 都是通过[单切口 (2)](isolated.md)和[统一费用 (6)](budget.md)给 $c_R$ 上盖。此处以同一方式选择首半径，几何级数用 $G$ 的加权可积性。核和双边指数等价，$2\alpha<1$。于是[净损失 (1)](net.md)仍给
$$
                   G(v)\ge e^v c_{e^v}(X)\ge i_{\sigma_vX}(2)
$$
在几乎每个 $v$ 成立，且两端取等仍由[两只盘](twodisk.md)推出 $X$ 固定。由[条带率 (1)](striprate.md)，$x(t_j+v)\to i_{\sigma_vX}(2)$。由 (4) 及 Fatou 即证 (5) 和严格性。导数趋零时 $G=i_Q(2)$ 几乎处处，负差的正部有常数上盖而且逐点趋零，结合 (4) 得 (6) 第一行。这套证明对任一子列可再抽列使用，故得到原列结论。

## 4　仍需的端值

由 (6) 可沿子列在几乎每个首半径同时恢复[直臂饱和 (2)](saturate.md)的全部有限步收敛。事实上任意固定 $h>0$ 有
$$
    \limsup_j F_r(rh)/h\le i_Q(2)
$$
于上述好半径，先取有理表。又 $F_r(rh)$ 有本征下盖，且各个 $d$ 有本征下盖。写 $h_k=2^k h$，对 $k=-m,\ldots,-1$ 用[直臂饱和 (3)](saturate.md)的有限望远镜和，得
$$
 \limsup_j F_r(rh)/h
       \le i_Q(2)-\sum_{k=-m}^{-1}
                d_Q(1;h_k,h_k)/(2h_k).
$$
送 $m\to\infty$ 恰为 $F_Q(h)/h$，其中 $F_Q(h)=d_Q(1;h,\infty)$。故全部有限伸长和两臂传递成立。于是[局部切断](bridge.md)最后的格上费用直接取 $d_r(3r,3r)$ 即可，无须 $rL(r)$。对[局部对偶](patch.md)所需固定场有限上盖，可保留同一条实现列，所有辅助盘取所抽的好半径。这样[接回整翼](restore.md)、[曲率换边](reverse.md)仍成立。

有下列两个前提便可得 C。

* 在每条 (6) 所述导数趋零列上，$A_{\lambda_j}(t_j)$ 有只由 $Q$ 决定的有限极限。
* 对任意小的某些固定 $\lambda$ 有 $\liminf_{t\to\infty}A_\lambda(t)<\infty$。

证明沿[有限区间第 3 节](turn.md)作一个三角表。先用 (5) 的严格性固定每次访问的上升量 $\eta>0$，对所有充分小 $\lambda$ 和充分晚期一致成立。若有任意小 $\lambda$ 在任意晚期间隙下跌 $\eta/2$，仍可取 $\lambda_j\downarrow0$ 的这样的间隙，删去两端趋无穷而足够慢的长度，取首次和末次非正导数，得到同一固定极限上 (6) 的两列，违反所述端值。故对所有充分小 $\lambda$ 和充分晚期间隙，合计至少上升 $\eta/2$。固定满足第二项的充分小 $\lambda$，各次访问处的 $A_\lambda$ 趋于正无穷。间隙内部相对起始访问点的下跌也一致有界，否则可在任意小 $\lambda$ 上取下跌至少 $\eta/2$ 的子段，先把子段两端各删去趋无穷而足够慢的长度，按同一论证矛盾。故整个晚期 $A_\lambda$ 趋于正无穷，与第二项不合。这里对固定 $\lambda$ 不需要另找导数小的点。

**断点。** (6) 没有保证 $y(t_j+\cdot)$ 的加权积分有界，且 $u_+(t_j)$ 可很小。须给正长度表的端值恢复，再处理变动长度引起的极限。仅有 (5) 不排除慢漂移。
