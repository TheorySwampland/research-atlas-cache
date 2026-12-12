# 单轴伸长得分的精确范数

采用[补偿稿 (1)–(5)](bridge.md)及[时间片变分 (1)–(4)](score.md)的候选输入。$f$ 为光滑紧支实时空窗，$[a,b]$ 严格含其时间投影，$\mathbb P_f$ 为体磁倾斜，$E_f$ 为相应期望。记
$$
 \begin{aligned}
       A(s)&=e^{-s}\log E\exp X(f(e^{-s}t,x)),\\
       h_\tau(t,x)&=-(t-\tau)\partial_t f(t,x),\\
       Y_{ab}&=\int_a^b C_t(\xi_t)\,dt
                  -\tfrac12\big(\log w_a(\xi_a)+\log w_b(\xi_b)\big) ,
 \end{aligned}
$$
其中 $C_t,w_t$ 按[补偿稿](bridge.md)。令 $\mathcal H_{ab}$ 表各个 $\tau\in[a,b]$ 上单张真面的任意有界函数在 $\mathbb P_f$ 中中心化后的闭线性张成。$\mathcal H_{\mathbb R}$ 允许所有时刻。

## 结论

令 $\pi_t^f$ 为 $\xi_t$ 在 $\mathbb P_f$ 下的边际。以下给出前稿上盖中的**等号**，
$$
 \boxed{\begin{aligned}
     R_{ab}&=2(Y_{ab}-E_fY_{ab})\in\mathcal H_{ab},\\
     E_f[R_{ab}\mid\xi_\tau]
           &=E_f[X(h_\tau)\mid\xi_\tau]-E_f X(h_\tau)
                                      \qquad(a\le\tau\le b),\\
     \|R_{ab}\|_{L^2(\mathbb P_f)}^2
           &=A''(0)+2A'(0)
              -\tfrac12\sum_{t=a,b}\operatorname{Ent}(\pi_t^f\mid\pi).
 \end{aligned}}                                                     \tag{1}
$$
在 $a\downarrow-\infty,b\uparrow\infty$ 时强收敛至同一份 $R\in\mathcal H_{\mathbb R}$，有
$$
 \boxed{\qquad
                  \|R\|_{L^2(\mathbb P_f)}^2=A''(0)+2A'(0).
         \qquad}                                                    \tag{2}
$$
不对几枚面函数的任意乘积宣称同一个导数代表。

## 直接在补偿概率下展开

令 $\lambda=q^{-1/2}$，$d=q-1$。把只用原势 $V$、伸长 $\lambda$ 后的配分写成 $Z(q)$，即
$$
              Z(q)=E\exp\left\{\lambda
                            \int_a^b V_t(\xi_{\lambda t})\,dt\right\},
                      \qquad Z(1)=Z .
$$
以 $\mathbb P_q^*$ 表[补偿概率 (1)](bridge.md)，记
$$
      J_q=\int_a^b C_t(\xi_{\lambda t})\,dt,\qquad
      L_q=\log w_a(\xi_{\lambda a})+\log w_b(\xi_{\lambda b}),\qquad
      Y_q=J_q-L_q/2 .
$$
$L_q$ 在本页只是端点随机变量。则
$$
       Z(q)/Z=E_q^* \exp\{\lambda(1-q)J_q-(1-\sqrt q)L_q\}.
$$
括号内为
$$
          -dY_q+d^2(J_q/2-L_q/8)+O(|d|^3)(|J_q|+|L_q|).
$$
单面边际不变给 $E_q^*J_q=E_f J_1$、$E_q^*L_q=E_f L_1$。

核对收敛。$L_q$ 一致有界，$J_q$ 在原概率下有一致的小强度绝对指数矩，由[补偿稿 (5)](bridge.md)及其后说明。$Z(q)$ 中的线性磁源有任意固定强度的统一指数矩。因此 $\mathbb P_q^*$ 的密度在一的某个邻域有一致二次上盖，并且在一次范数趋向 $\mathbb P_f$ 的密度。后者用原磁窗的均方连续性及 $dJ_q\to0$ 即可。$J_q\to J_1$ 在原概率下一次收敛，因截断 $C_t$ 后只需每个 $t$ 的时间平移强连续及有界收敛，而截断误差由平稳性和 $\int E|C_t|dt<\infty$ 一致控制。再用统一指数矩得到全部固定有限阶收敛。$L_q$ 同样由强连续性处理。由此可在上面的期望下取至二阶，尤其 $\operatorname{Var}_q^*Y_q\to\operatorname{Var}_fY_{ab}$。

固定任一时刻 $\tau$ 和有界 $W(\xi_\tau)$。将同一展开式的指数再乘 $W(\xi_{\lambda\tau})$，其零次项由边际不变仍为 $E_f W(\xi_\tau)$。除以 $Z(q)/Z$ 后，一阶导数即
$$
               -\operatorname{Cov}_f(Y_{ab}, W(\xi_\tau)).
$$
改成 $s=\log\lambda$ 微分给两倍正号。另一方面，把观测时刻平移回 $\tau$，按[时间片变分 (3)](score.md)同一导数为 $\operatorname{Cov}_f(X(h_\tau),W(\xi_\tau))$。得 (1) 中的条件等式。$Y_{ab}-E_fY_{ab}$ 确实在 $\mathcal H_{ab}$，对 $C_t$ 先作有界截断，时间积分由与正交补配对可知在该闭包内。去截断用前述绝对积分的统一指数矩。

## 二阶系数

将 $Z(q)/Z$ 取对数，
$$
   \log Z(q)=\log Z-d E_fY_{ab}
      +d^2\left(E_f(J_1/2-L_1/8)+\tfrac12\operatorname{Var}_fY_{ab}\right)
      +o(d^2).
$$
因 $A(s)=\sqrt q\log Z(q)$，故
$$
 \begin{aligned}
       A''(0)+2 A'(0)
       &=4\left.\partial_q^2(\sqrt q\log Z(q))\right|_{q=1}\\
       &=4\operatorname{Var}_fY_{ab}+E_f L_1-\log Z.
 \end{aligned}
$$
两端边际密度各为 $w_t^2/Z$，所以末两项为所写端点熵之和的一半，证明 (1)。

扩张区间时已有代表按正交投影相容，因为对同一时间片其条件均值完全相同。范数由 (1) 一致有界，故强趋于 $\mathcal H_{\mathbb R}$ 的代表。两端边际密度是在各自固定时刻以外再施以越来越长的无源转移，它们一致有界且趋于一，由聚簇性与谱定理有二次收敛。故两份熵都趋零，得 (2)。

## 每个外延段恰有一份条件熵

例如 $a'<a$，则
$$
      \|R_{a'b}-R_{ab}\|_2^2
          =\tfrac12\left(
                 \operatorname{Ent}(\pi_a^f\mid\pi)
                  -\operatorname{Ent}(\pi_{a'}^f\mid\pi)\right).
$$
这是 (1) 和正交投影的直接结果。时间方向可以反过来。整个等号仍在同一条切线内；它没有把不同切线的端点熵识别为相同。
