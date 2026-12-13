# 按首根法向取点，真正付费的尺度出现在局部响应尚有界时

Lacia，ising-max-09。候选。用 04 [逐位置变分 (1)、(3)](../../20261211-scale-information/contact/potential.md)（e99ec541）、[共同外标 (1)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）、[正次幂矩 (3)–(4)](../../20261211-scale-information/contact/moment.md)（f2248b16）、[预算 (1)](../../20261211-scale-information/contact/budget.md)（4daceb07）。此页单场不需严格差。二进半宽取任一固定起点的全体正负档，球均为最大范数。

## 法向概率

题定实际切线，非负有界紧支体窗 $v$ 恰在首根 $F(v)=1$。记
$$
     \alpha(x)=D_x F(v),\qquad d\pi=\alpha\,dv,\qquad
               d\nu=\sqrt\alpha\,dv .
$$
由齐次性 $\pi$ 为概率。令 $Q_s=Q_s(x)$，$T_s=g_s J(v|_{Q_s})$，$\tau_s=\min(1,T_s)$，$L_s(x)=h_x(v|_{Q_s})/(1+T_s^2)$，根上用共同外标 (1) 的连续延拓。置
$$
 b_s(x)=g_s v(Q_s),\qquad
 a_s(x)=\frac{g_s\nu(Q_s)}{\sqrt{\alpha(x)}},\qquad
                   A(x)^2=\sum_s a_s(x)^2 .
$$
每个 $\epsilon>0$ 有常数 $c>0,K<\infty$ 仅依赖 $\epsilon$ 与模型，使在 $\pi$ 质量至少 $1-\epsilon$ 的点上同时有
$$
 \boxed{\begin{aligned}
    & c\le A(x)\le K,\\
    & \sum_{\{s:\ L_s(x)\le K,\ b_s(x)\ge c\,\tau_s(x)\}}
                                   b_s(x)^2\ge c .
 \end{aligned}}                                                    \tag{1}
$$
第二行的和也有仅依赖 $K$ 与模型的上盖。可把 $\tau_s=1$ 而磁荷无穷的半径纳入。特别没有预设原始质量足以承担该点的法向权重。

## 两面的尾

对任一非负有界紧支密度 $y$，记
$$
         S_y(x)^2=\iint g(\operatorname{diam}(x,z,w))^2
                                                 dy(z)dy(w).
$$
按二点滑动幂 $S_\nu(x)^2\asymp \alpha(x) A(x)^2$。由 04 逐位置变分 (3) 用 $u=v$ 和 $z=\sqrt\alpha$，从根前退步传到恰根，有 $\int A^2 d\pi\lesssim1$。另对 $E=\{A\le t\}$ 和 $y=\nu|_E$，
$$
   \boxed{\quad
     \pi(E)^2\le B_X(y)
       \lesssim \int S_y\,dy
       \le \int_E S_\nu\,d\nu\lesssim t\,\pi(E) .
        \quad}                                                     \tag{2}
$$
确实对任意可行剂量 $u$，首根凸性在 $v$ 处的支撑平面给 $\int\alpha\,du\le1$，故 $(\int\sqrt\alpha\,dy)^2\le\int (dy/du)^2du$。取 04 逐位置变分 (1) 在 $e=1$ 的下确界，按二次齐次性换成 $y$ 的质量，得 (2)。这给 $A$ 下尾概率 $O(t)$。没有假定截去 $E^c$ 后的 $\nu$ 自身也是某个可行表的法向平方根。

## 按原质量取极大函数

固定 $0<\eta<1/2$ 为 04 正次幂矩指数，再取 $1/2<\theta<1$。用有限族相邻二进网，使每枚 $Q_s(x)$ 被其中某个边长至多 $C s$ 的二进盒 $D$ 覆盖，且 $D\subset Q_{C' s}(x)$。在每张网按 $v$ 取极大函数 $M_v$。对除去 $\pi$ 质量至多 $C/B$ 的点，所有这些网上同时有
$$
        \left(M_v(\alpha^\theta)(x)\right)^{1/\theta}
                                      \le B\alpha(x).
                                                                    \tag{3}
$$
因为左侧对 $v$ 的积分至多常数倍 $\int\alpha\,dv=1$，只用二进鞅的 $1/\theta>1$ 次最大不等式。$B$ 在以下按所许例外概率取足够大固定。由此，
$$
        g_s\int_{Q_s(x)}(\alpha(z)/\alpha(x))^\theta dv(z)
                       \lesssim_B b_{C's}(x).
$$
也有
$$
      g_s\int_{Q_s(x)}(\alpha(z)/\alpha(x))^\eta dv(z)
              \lesssim L_s(x)^{-\eta}\,\tau_{C's}(x).
$$
确实法向比与 $L_s(z)/L_s(x)$ 可比。对固定 $x,z$ 在根前比较含两点的大表与 $Q_{4s}(x)$ 上的比，再按[整表平均 (3)](average.md)（fa576d9b）的同倍数证明送到恰根。对 $L_s(z)^\eta$ 在 $Q_s$ 内积分，按正次幂矩 (4) 两行取小，容许把 $C'$ 增到大于四；一行给 $C J(v_{4s})$，另一行在正规化后给 $C/g_s$。故由插值，取 $\theta(1-\lambda)+\eta\lambda=1/2,\ 0<\lambda<1$，得到
$$
       a_s(x)^2\lesssim_B
          L_{C's}(x)^{-2\lambda\eta}\,
                \tau_{C's}(x)^{2\lambda}
                      b_{C's}(x)^{2(1-\lambda)}.                   \tag{4}
$$
可直接选 $C'$ 为固定二次幂。

## 求和

由球质量及 $J\ge|v|$ 得 $b_s\lesssim\tau_s$。对任意 $\gamma>0$，一阶势 (3) 证明中的层增量给
$$
 \boxed{\qquad
    \sum_s L_s(x)^{-\gamma}\tau_s(x)^2\lesssim_\gamma1,\qquad
    \sum_{s:L_s(x)>K} L_s(x)^{-\gamma}\tau_s(x)^2
                         \lesssim_\gamma K^{-\gamma}.
     \qquad}                                                       \tag{5}
$$
用修正量 $H_s=h_x(v_s)W(T_s)\asymp L_s$，$W$ 是预算稿的权。$L_0$ 为固定充分大二次幂，则 $\log(H_{L_0s}/H_s)\gtrsim\tau_s^2$。在恰根时先共同退步再传每层。故 $H_s^{-\gamma}-H_{L_0s}^{-\gamma}\gtrsim_\gamma H_s^{-\gamma}\tau_s^2$。分有限列求和，第二项从 $H_s\gtrsim K$ 处开始即可。也得 (1) 最后所述上盖。

在 $A(x)$ 有固定下盖和 (3) 的共同良集上，先由 (4)–(5) 舍掉 $L_{C's}>K$ 各档，再舍掉 $b_{C's}<c_0\tau_{C's}$ 各档。所舍量至多
$$
                C_B(K^{-2\lambda\eta}+c_0^{2(1-\lambda)}) .
$$
取 $K$ 足够大、$c_0$ 足够小，剩余 $a_s^2$ 之和仍有固定正下盖。剩余每项由 $C_{B,c_0} b_{C's}^2$ 控制，换档即得 (1)。这一步把按磁荷算的各层改成原表质量，不要求各层的原表有共同余量。
